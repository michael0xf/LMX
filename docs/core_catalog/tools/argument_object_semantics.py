#!/usr/bin/env python3
"""Reviewed native object meanings for arguments lacking individual prose.

Each mapping is restricted to one component and one exact native object type.
It explains the represented object, not its direction, allocation state or
source/destination role in a particular operation.  Individual parameter
documentation takes priority when merging this supplement.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
import re

from argument_documentation import _pinned_files, _verified_source, apply_argument_documentation


# component, exact C base type(s), retained source, exact evidence marker,
# independently written EN/RU object contract.
CONTRACTS = [
    ("base:mpdecimal", ("mpd_t",), "vendor/mpdecimal/libmpdec/mpdecimal.h.in", "/* mpd_t flags */",
     "Decimal arithmetic value containing sign/special-value flags, an exponent and a stored decimal coefficient.",
     "Значение для десятичной арифметики: флаги знака и специальных значений, показатель степени и хранимый десятичный коэффициент."),
    ("base:mpdecimal", ("mpd_context_t",), "vendor/mpdecimal/libmpdec/mpdecimal.h.in", "typedef struct mpd_context_t {",
     "Decimal arithmetic context: precision, exponent limits, rounding mode, traps and status flags.",
     "Контекст десятичной арифметики: точность, границы показателя степени, режим округления, перехватываемые состояния и флаги состояния."),
    ("base:mpdecimal", ("mpd_spec_t",), "vendor/mpdecimal/libmpdec/mpdecimal.h.in", "typedef struct mpd_spec_t {",
     "Decimal formatting settings: field width, precision, numeric notation, alignment, sign and digit separators.",
     "Настройки форматирования десятичного числа: ширина поля, точность, форма записи, выравнивание, знак и разделители разрядов."),
    ("numeric_extra:imath", ("mp_int", "mpz_t"), "vendor/imath/imath.h", "/* Build with words as uint64_t by default. */",
     "Arbitrary-precision signed integer represented by stored digits, their used/allocated length and a sign.",
     "Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак."),
    ("numeric_extra:imath", ("mp_rat", "mpq_t"), "vendor/imath/imrat.h", "mpz_t   num;    /* Numerator",
     "Rational number represented by arbitrary-precision integer numerator and denominator.",
     "Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности."),
    ("netsurf_extra:libdom", ("dom_string",), "vendor/libdom/src/core/string.c", "Strings are reference counted so destruction is performed correctly.",
     "Reference-counted DOM character string, stored as string data or as an interned string.",
     "Символьная строка DOM со счётчиком ссылок; хранится как собственные данные строки либо как интернированная строка."),
    ("netsurf_extra:libdom", ("dom_node", "dom_node_internal"), "vendor/libdom/src/core/node.h", "The real DOM node object",
     "DOM tree node with a name/value, owning document and parent, child and sibling relationships.",
     "Узел дерева DOM с именем и значением, документом-владельцем и связями с родителем, детьми и соседними узлами."),
    ("netsurf_extra:libdom", ("dom_document",), "vendor/libdom/src/core/document.h", " * DOM document\n",
     "DOM document object: the document node and its document-wide URI, node-list and event state.",
     "Объект документа DOM: узел документа и общие для документа URI, списки узлов и состояние событий."),
    ("netsurf_extra:libdom", ("dom_element",), "vendor/libdom/src/core/element.h", " * DOM element node\n",
     "DOM element node with its attributes, namespace-related identifiers and class list.",
     "Узел элемента DOM с атрибутами, идентификаторами пространства имён и списком классов."),
    ("databases:mongo_c_driver", ("bson_t", "_bson_t"), "vendor/mongo_c_driver/src/libbson/src/bson/bson_t.h", "This structure manages a buffer whose contents are a properly formatted",
     "BSON document object managing the encoded document buffer; its fields can be transformed or traversed with a BSON iterator.",
     "Объект документа BSON, управляющий буфером закодированного документа; поля можно изменять и обходить итератором BSON."),
    ("databases:mongo_c_driver", ("bson_iter_t",), "vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h", "This structure manages iteration over a bson_t structure.",
     "BSON field iterator recording the current key/value positions within an encoded document buffer.",
     "Итератор полей BSON, хранящий положение текущих ключа и значения в буфере закодированного документа."),
    ("databases:mongo_c_driver", ("bson_decimal128_t",), "vendor/mongo_c_driver/src/libbson/src/bson/bson-types.h", "This structure is a boxed type containing the value for the BSON decimal128",
     "BSON decimal128 value stored in two words containing the decimal sign, exponent and coefficient encoding.",
     "Значение BSON decimal128, сохранённое в двух словах с кодировкой знака, показателя степени и десятичного коэффициента."),
    ("graphics:nuklear", ("nk_context",), "vendor/nuklear/nuklear.h", "Contexts are the main entry point and the majestro of nuklear",
     "Nuklear GUI context holding window, memory, input, style, command and timing state.",
     "Контекст графического интерфейса Nuklear: состояние окон, памяти, ввода, оформления, команд и времени."),
    ("base:sqlite3", ("sqlite3",), "vendor/sqlite3/sqlite3.h", "CAPI3REF: Database Connection Handle",
     "SQLite database connection object used to access an open database and its connection-wide configuration and operations.",
     "Объект соединения SQLite для доступа к открытой базе данных, настройкам соединения и операциям с ним."),
    ("base:sqlite3", ("sqlite3_stmt",), "vendor/sqlite3/sqlite3.h", "CAPI3REF: Prepared Statement Object",
     "Prepared SQL statement object containing a compiled statement that can bind values, execute, reset and be finalized.",
     "Объект подготовленного SQL-оператора: скомпилированный оператор, которому привязывают значения, который выполняют, сбрасывают и завершают."),
    ("base:sqlite3", ("sqlite3_value",), "vendor/sqlite3/sqlite3.h", "CAPI3REF: Dynamically Typed Value Object",
     "SQLite dynamically typed value representing an integer, floating-point number, text, BLOB or SQL NULL.",
     "Значение SQLite с динамическим типом: целое, число с плавающей точкой, текст, BLOB либо SQL NULL."),
    ("base:sqlite3", ("sqlite3_context",), "vendor/sqlite3/sqlite3.h", "CAPI3REF: SQL Function Context Object",
     "Execution context of an application-defined SQL function, used for its result, aggregate state and associated user data.",
     "Контекст выполнения SQL-функции приложения, используемый для её результата, состояния агрегирования и связанных пользовательских данных."),
    ("media:miniaudio", ("ma_device",), "vendor/miniaudio/miniaudio.h", "The low level API uses the concept of a \"device\" as the abstraction for physical devices.",
     "Audio device object providing playback, capture, duplex or loopback I/O through the configured data callback.",
     "Объект аудиоустройства для воспроизведения, захвата, дуплексного ввода-вывода или loopback через настроенный обработчик данных."),
    ("media:miniaudio", ("ma_context",), "vendor/miniaudio/miniaudio.h", "Conceptually speaking the context sits above the device.",
     "Audio backend context shared by devices; it manages backend initialization, dynamic library loading and device enumeration.",
     "Контекст аудиобэкенда, общий для устройств: инициализация бэкенда, динамическая загрузка библиотек и перечисление устройств."),
    ("media:miniaudio", ("ma_allocation_callbacks",), "vendor/miniaudio/miniaudio.h", "void* (* onMalloc)(size_t sz, void* pUserData);",
     "Custom memory allocation callbacks for allocation, reallocation and release, with their associated user-data pointer.",
     "Пользовательские обработчики выделения, изменения размера и освобождения памяти вместе с указателем на связанные пользовательские данные."),
    ("media:miniaudio", ("ma_sound",), "vendor/miniaudio/miniaudio.h", "This is a \"fire and forget\" style of function.",
     "High-level sound object managed by the audio engine for loading and controlled playback of a sound.",
     "Объект звука высокого уровня, которым аудиодвижок управляет при загрузке и воспроизведении звука."),
    ("media:miniaudio", ("ma_engine",), "vendor/miniaudio/miniaudio.h", "The engine encapsulates both the resource manager and the node graph",
     "High-level audio engine combining the resource manager with the node graph for sound playback, mixing and effects.",
     "Аудиодвижок высокого уровня, объединяющий менеджер ресурсов и граф узлов для воспроизведения, микширования и эффектов."),
]


def native_object_type(value):
    """Accept only one named native type with cv qualifiers and pointers."""
    value = re.sub(r"\b(?:const|volatile|restrict|__restrict|__restrict__)\b", " ", value)
    match = re.fullmatch(r"\s*(?:struct\s+)?([A-Za-z_]\w*)\s*(?:\*\s*)*", value)
    return match[1] if match else None


def collect_argument_object_documentation(project_root, records, source_revision):
    project = Path(project_root).resolve()
    pinned = _pinned_files(project, source_revision)
    facts = {}
    for component, types, source_path, marker, description, description_ru in CONTRACTS:
        path = project / "third_party/lmx_c99_compact" / source_path
        text = path.read_text(errors="replace")
        if text.count(marker) != 1:
            raise ValueError(f"Native object evidence marker changed or ambiguous: {source_path}: {marker}")
        line = 1 + text.count("\n", 0, text.index(marker))
        source = _verified_source(project, path, pinned, source_revision, "reviewed_native_object_contract", line)
        for native_type in types:
            facts[(component, native_type)] = {"description": description, "description_ru": description_ru,
                                               "source": source, "scope": "native_object_kind",
                                               "meaning_kind": "native_object_kind"}
    result = {}
    iterable = records.values() if isinstance(records, dict) else records
    for record in iterable:
        for argument in record.get("arguments", []):
            if argument.get("description"):
                continue
            native_type = native_object_type(argument.get("c_type", ""))
            fact = facts.get((record["component"], native_type))
            if fact:
                result.setdefault(record["id"], {})[argument["c_name"]] = fact
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--preceding", type=Path, action="append", default=[])
    options = parser.parse_args()
    project = options.project_root.resolve()
    index = json.loads(gzip.decompress((project / "docs/core_catalog/bindings/help/index.json.gz").read_bytes()))
    records = index["entries"]
    for source in options.preceding:
        apply_argument_documentation(records, json.loads(source.read_text()))
    revision = json.loads((project / "docs/core_catalog/bindings/method_help_sources.json").read_text())["source_revision"]
    result = collect_argument_object_documentation(project, records, revision)
    options.output.parent.mkdir(parents=True, exist_ok=True)
    options.output.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    counts = Counter()
    for eid, arguments in result.items():
        counts[records[eid]["component"]] += len(arguments)
    print(json.dumps({"arguments": sum(counts.values()), "components": dict(sorted(counts.items()))}, sort_keys=True))


if __name__ == "__main__":
    main()
