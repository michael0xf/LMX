#!/usr/bin/env python3
"""Render the bilingual type catalogue from its ordinary LMX settings.

The two public pages are generated completely. In the canonical model guides,
only the marked type catalogue is generated; the existing conversion and
ownership chapters remain hand-written.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

from native_type_table import read_table
from implementation_help import source_viewer_url
from type_source_links import TypeSourceResolver


ROOT = Path(__file__).resolve().parents[3]
TABLE = ROOT / 'docs/core_catalog/types/type_table.lmx'
BEGIN = '<!-- BEGIN SHARED TYPE TABLE -->'
END = '<!-- END SHARED TYPE TABLE -->'
GITHUB = 'https://github.com/michael0xf/LMX/blob/main/'
# Mirror sync rewrites GitHub blob URLs inside html/; validation must treat
# the GitLab equivalents as the same generated catalogue.
MIRROR_BLOB_BASES = (
    GITHUB,
    'https://github.com/michael0xf/lmx/blob/main/',
    'https://gitlab.com/michael0xf/lmx/-/blob/main/',
)
CATALOGUE_PAGES = tuple(Path(pattern.format(lang=lang))
                        for lang in ('en', 'ru')
                        for pattern in ('html/operators/types.{lang}.md',
                                        'docs/core_catalog/types/README.{lang}.md'))


def code(value):
    return '`' + str(value).replace('|', r'\|').replace('`', '&#96;') + '`'


def source_link(path, label=None):
    return '[' + (label or Path(path).name) + '](' + GITHUB + path + ')'


def canonicalize_repo_blob_urls(text):
    """Collapse host-specific repo blob prefixes used by LMX mirrors."""
    for base in MIRROR_BLOB_BASES:
        text = text.replace(base, '\0REPO_BLOB/')
    return text


def viewer_link(location, lang, output, label=None):
    labels = {
        'description': ('LMX description', 'Описание LMX'),
        'adapter': ('LMX adapter', 'LMX adapter'),
        'profile': ('LMX profile', 'Профиль LMX'),
        'declaration': ('C declaration', 'Объявление C'),
        'implementation': ('C implementation', 'Реализация C'),
        'use': ('C use', 'Применение C'),
        'typedef': ('C typedef', 'C typedef'),
    }
    label = label or text(lang, *labels[location.role]) + ': ' + Path(location.path).name
    document = output.relative_to(ROOT).as_posix()
    url = source_viewer_url(location.path, location.line, document, lang, revision='main')
    return '[' + label + '](' + url + ')'


def relative_link(target, output):
    import os
    return Path(os.path.relpath(ROOT / target, output.parent)).as_posix()


def text(lang, en, ru):
    return en if lang == 'en' else ru


def russian_description(value):
    """Use Russian prose for display while keeping type identifiers unchanged."""
    replacements = (
        ('адаптер передаёт C адрес storage.', 'adapter передаёт C адрес storage.'),
        ('Native-указатель callback', 'Нативный указатель на функцию обратного вызова'),
        ('Native-запись', 'Нативная запись'),
        ('Native-тип', 'Нативный тип'),
        ('Native арифметический', 'Нативный арифметический'),
        ('native-указатель', 'нативный указатель'),
        ('native-тип', 'нативный тип'),
        ('native-целый', 'нативный целый'),
        ('native-состояние', 'нативное состояние'),
        ('Native-состояние', 'Нативное состояние'),
        ('native-диапазоном', 'нативным диапазоном'),
        ('native layout', 'нативное размещение'),
        ('native long double', 'нативного long double'),
        ('native указатель', 'нативный указатель'),
        ('точный native', 'точный нативный'),
        ('Точный native', 'Точный нативный'),
        ('Точное native', 'Точное нативное'),
        ('Native C', 'Нативные C-типы'),
        ('native bool', 'нативный bool'),
        ('остаются native', 'сохраняют нативное представление'),
        ('выбранного header', 'выбранного заголовка'),
        ('socket header', 'заголовка сокетов'),
        ('из header', 'из заголовка'),
        ('C signal handler', 'обработчика сигналов C'),
        ('calling convention', 'соглашение вызова'),
        ('возможный LMX trampoline', 'возможный переходник вызова LMX'),
        ('function pointer', 'указатель на функцию'),
        ('C complex-значение', 'комплексное значение C'),
        ('floating-point исключений', 'исключений арифметики с плавающей точкой'),
        ('floating point', 'арифметики с плавающей точкой'),
        ('без padding', 'без добавочных разрядов'),
        ('квант и quantum', 'десятичный квант'),
        ('и quantum', 'и десятичным квантом'),
        ('clone и уничтожение', 'копирование и уничтожение'),
        ('указанный provider', 'указанная реализация'),
        ('Native-специализация', 'Нативная специализация'),
        ('native-специализация', 'нативная специализация'),
        ('default promotions C', 'стандартные повышения типов C'),
    )
    for before, after in replacements:
        value = value.replace(before, after)
    return re.sub(r'\bqualifiers\b', 'квалификаторы', value)


def group(row):
    binding = row['binding']
    if binding == 'numeric_provider':
        return 'numeric-types'
    if binding == 'language_type':
        return 'language-types'
    if binding == 'bootstrap_scalar':
        return 'machine-types' if row['cSpellings'] else 'bootstrap-profiles'
    family = row['family']
    if family in ('native_array_parameter', 'pointer_to_array'):
        return 'native-arrays'
    if family in ('function_pointer', 'function_parameter'):
        return 'native-callbacks'
    if family == 'qualified_native_type':
        return 'compound-types'
    return 'native-standard-types'


GROUPS = (
    ('machine-types', 'Machine types', 'Машинные типы'),
    ('bootstrap-profiles', 'Machine representations and aliases', 'Машинные представления и синонимы'),
    ('native-standard-types', 'Shared standard and platform types', 'Общие стандартные и платформенные типы'),
    ('language-types', 'Ordinary LMX values', 'Обычные значения LMX'),
    ('compound-types', 'Qualified native types', 'Нативные типы с квалификаторами'),
    ('native-arrays', 'Native arrays and pointers to arrays', 'Нативные массивы и указатели на массивы'),
    ('native-callbacks', 'Shared callback roles', 'Общие виды функций обратного вызова'),
    ('numeric-types', 'Library-backed numeric families', 'Числовые семейства с библиотечной реализацией'),
)


def binding_cell(name, row, lang, output, sources):
    parts = []
    evidence = sources.resolve(name)
    if evidence.kind == 'builtin':
        parts.append(text(lang, 'Built-in counterpart of a C type', 'Встроенный аналог типа C'))
    elif evidence.kind == 'language':
        parts.append(text(lang, 'Ordinary LMX value', 'Обычное значение LMX'))
    elif evidence.kind == 'system_header':
        parts.append(text(lang, 'System header outside the repository: ', 'Системный заголовок вне репозитория: ') + code('<' + row['header'] + '>'))
    companion = evidence.adapter or evidence.profile or evidence.description
    for location in evidence.native:
        parts.append(viewer_link(location, lang, output))
        parts.append(viewer_link(companion, lang, output))
    if evidence.adapter and not evidence.native:
        parts.append(viewer_link(evidence.adapter, lang, output))
    if evidence.profile and (not evidence.native or evidence.profile != companion):
        parts.append(viewer_link(evidence.profile, lang, output))
    if not evidence.native or evidence.description != companion:
        parts.append(viewer_link(evidence.description, lang, output))
    if evidence.kind == 'numeric':
        parts.extend((code(row['component']), code(row['target'])))
    else:
        if row['header'] and evidence.kind != 'system_header':
            parts.append(text(lang, 'Header: ', 'Заголовок: ') + ', '.join(code('<' + h + '>') for h in row['header'].split('|')))
        parts.append(code(row['availability']))
    return '; '.join(parts)


def render_catalog(table, lang, output, sources=None):
    sources = sources or TypeSourceResolver(ROOT, table)
    setting = relative_link('docs/core_catalog/types/type_table.lmx', output)
    type_refs = relative_link('docs/spec/TYPE_REFERENCES.md', output)
    l2 = relative_link(f'docs/spec/L2_spec_{lang}.md', output) + '#c-argument-types'
    numeric_guide = relative_link('docs/core_catalog/new_primitives/README.ru.md', output)
    abi = relative_link('docs/core_catalog/types/abi_types.lmx', output)
    rows = table.rows
    ssh = ' · '.join(viewer_link(location, lang, output) for location in sources.library_example(
        'LIBSSH2_SESSION', 'third_party/lmx_c99_compact/vendor/libssh2/include/libssh2.h'))
    sdl = ' · '.join(viewer_link(location, lang, output) for location in sources.library_example(
        'SDL_CompareCallback', 'third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h'))
    lines = [BEGIN, '<a id="type-registry"></a>', '',
             text(lang, '## Shared type catalogue', '## Каталог общих типов'), '',
             text(lang,
                  f'The table connects the LMX types in method declarations with their exact C declarations. An **adapter** is an LMX method that passes arguments to an external library function. Each C source link is followed by its corresponding LMX adapter where one exists. The [shared table]({setting}) supplies all {len(rows)} mappings to both the adapters and this reference.',
                  f'Таблица связывает типы LMX в объявлениях методов с их точными объявлениями C. **Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. После ссылки на исходник C приведена ссылка на соответствующий LMX adapter, когда он есть. Все {len(rows)} соответствий adapters и справочник берут из [общей таблицы]({setting}).'), '',
             text(lang,
                  'Pointers use the ordinary LMX notation: `@char`, `@@char`, `@@@char`. With `const`, the last form is `const: @@@char`; `const: @(3)char` is equivalent. These are type expressions composed from `char`, not separate named types. Several C declarations can have the same LMX form, so the adjacent C column retains their qualifiers and parameter dimensions.',
                  'Указатели записаны обычными средствами LMX: `@char`, `@@char`, `@@@char`. С `const` последняя форма выглядит как `const: @@@char`; равнозначная запись — `const: @(3)char`. Это выражения типа, составленные из `char`. Разные объявления C могут иметь одну форму LMX, поэтому соседний столбец сохраняет их квалификаторы и размеры параметров.'), '',
             text(lang,
                  'A scalar such as `int` is a built-in counterpart of a C type; it has no separate C source file. Standard and platform types such as `FILE` and `socklen_t` come from the headers of the selected C toolchain. A link to a library declaration shows how that type is used. When there is no adapter, the paired LMX link opens the type description or numeric profile. All source links open at the indicated line in the source viewer.',
                  'Скаляр вроде `int` — встроенный аналог типа C; отдельного C-файла у него нет. Стандартные и платформенные типы, например `FILE` и `socklen_t`, задаются заголовками выбранных средств сборки C. Ссылка на библиотечное объявление показывает применение такого типа. Если adapter нет, парная ссылка LMX открывает описание типа или числовой профиль. Все ссылки на исходники открывают нужную строку в просмотрщике.'), '',
             text(lang,
                  f'A [TypeRef]({type_refs}) points to the full description of a type. Two values can occupy the same number of bytes and still have different types. At the [C boundary]({l2}), check the pointer depth, qualifiers and array dimensions. The target platform determines size, alignment and calling convention.',
                  f'[TypeRef]({type_refs}) — ссылка на полное описание типа. Два значения могут занимать одинаковое число байтов и иметь разные типы. При [обращении к C]({l2}) учитываются число уровней указателя, уточнения вроде `const` и размеры массива. Размер, выравнивание и способ передачи аргументов зависят от платформы.'), '',
             text(lang, '### Where a type is declared', '### Где объявлен тип'), '',
             text(lang, '| Kind | Declaration and use |', '| Вид | Объявление и применение |'),
             '| --- | --- |',
             text(lang,
                  f'| Shared type | A row in [type_table.lmx]({setting}), such as `uint`, `native_bool` or `va_list`. The same table records composed forms such as `const: @char`. The standalone `@` denotes an untyped native address. |',
                  f'| Общий тип | Строка [type_table.lmx]({setting}), например `uint`, `native_bool` или `va_list`. В этой же таблице приведены составные формы, например `const: @char`. Отдельный `@` обозначает нетипизированный нативный адрес. |'),
             text(lang,
                  '| Library type | Look next to the methods that use it. For example, the declarations of `LIBSSH2_SESSION` and `SDL_CompareCallback` refer to their own library headers. |',
                  '| Библиотечный тип | Объявлен рядом с методами своей библиотеки. Например, у `LIBSSH2_SESSION` и `SDL_CompareCallback` указаны заголовочные файлы, в которых определены эти типы. |'),
             text(lang,
                  '| Numeric family | One common `bigint`, `decimal` or `real` description with a concrete provider, build target and operations. A library payload with a similar name requires its own admitted conversion. |',
                  '| Числовое семейство | Одно общее описание `bigint`, `decimal` или `real` с конкретной библиотекой, целью сборки и операциями. Похожее имя хранимого библиотечного значения требует собственного допущенного преобразования. |'), '',
             text(lang,
                  'For example, `@LIBSSH2_SESSION` addresses the opaque session (' + ssh +
                  '). `SDL_CompareCallback` already contains a function pointer and retains SDL\'s `SDLCALL` convention (' + sdl + ')' +
                  '; an extra `@` would address a callback-pointer cell. An annotation such as `SDL_OUT_Z_CAP(maxlen)` supplies bounds information rather than another type.',
                  'Например, `@LIBSSH2_SESSION` адресует непрозрачную сессию (' + ssh +
                  '). Тип `SDL_CompareCallback` уже содержит указатель на функцию и сохраняет SDL-соглашение `SDLCALL` (' + sdl + ')' +
                  '; дополнительный `@` адресовал бы ячейку указателя на функцию. Аннотация вроде `SDL_OUT_Z_CAP(maxlen)` задаёт сведения о границах, а не ещё один тип.'), '',
             text(lang, '**Sections:** ', '**Разделы:** ') + ' · '.join(
                 '[' + text(lang, en, ru) + '](#' + anchor + ')' for anchor, en, ru in GROUPS), '']
    for anchor, en, ru in GROUPS:
        selected = [(name, row) for name, row in rows.items() if group(row) == anchor]
        if not selected:
            continue
        lines += [f'<a id="{anchor}"></a>', '', '### ' + text(lang, en, ru) + f' ({len(selected)})', '']
        if anchor == 'bootstrap-profiles':
            lines += [text(lang,
                'Check the C spelling when names look alike. LMX `bool` maps to `_Bool`, while `native_bool` preserves C `bool`. Likewise `ssize_t` maps to `ptrdiff_t` and `native_ssize_t` keeps the POSIX definition.',
                'Для похожих имён проверьте столбец с типом C. Например, `bool` переводится в `_Bool`, а `native_bool` сохраняет тип `bool` языка C. Аналогично `ssize_t` соответствует `ptrdiff_t`, а `native_ssize_t` сохраняет определение POSIX.'), '']
        elif anchor == 'compound-types':
            lines += [text(lang,
                'Ordinary combinations of `const` and pointer levels are written directly. A separate native description remains when the C contract qualifies an inner pointer level or requires `volatile`; its exact declaration is shown in the next column.',
                'Обычные сочетания `const` и уровней указателя записаны непосредственно. Отдельное нативное описание сохраняется, если договор C уточняет внутренний уровень указателя или требует `volatile`; точное объявление приведено в соседнем столбце.'), '']
        elif anchor == 'native-arrays':
            lines += [text(lang,
                'An adapter that uses the original Array declares a pointer to it: `@[]int: intArr`. Pass the Array\'s address, `@source`, to this parameter: the original keeps its identity. A value parameter `[]int: intArr` instead copies elements into its own storage; it does not acquire the source descriptor.',
                'Adapter, которому нужен исходный массив, объявляет указатель на него: `@[]int: intArr`. Передайте этому входу адрес массива, `@source`: исходный массив сохраняет свою идентичность. Параметр `[]int: intArr` копирует элементы в собственный storage и сохраняет свой дескриптор.'), '',
                text(lang,
                'A one-dimensional C array parameter therefore has the LMX form `@[]T`. A C parameter `T[N][M]` uses `@[][M]T`: the inner dimension determines the row layout, while the written outer C bound stays in the exact C contract. Inside the adapter, `sys.storage(intArr)` supplies C with the element-storage address. A scalar pointer `@int` remains a different requirement.',
                'Поэтому одномерному параметру-массиву C соответствует форма LMX `@[]T`. Для параметра C `T[N][M]` используется `@[][M]T`: внутренний размер определяет устройство строки, а записанная внешняя граница C остаётся в точном договоре C. Внутри adapter `sys.storage(intArr)` передаёт C адрес хранилища элементов. Указатель на скаляр `@int` сохраняет своё отдельное назначение.'), '',
                text(lang, '#### Copying and borrowing an Array', '#### Копирование массива и передача указателя'), '',
                text(lang,
                'Both calls below receive `source`: `Copy\\setFirst(source)` receives a copy, so it changes the first element of its own copy to 77, leaving the original at 10. `Borrow\\setFirst(@source)` receives its address and changes the original element to 99. The recorded results are `(77 10 99)`.',
                'Оба вызова ниже получают `source`. `Copy\\setFirst(source)` получает его копию и меняет первый элемент своей копии на 77; в исходном массиве остаётся 10. `Borrow\\setFirst(@source)` получает адрес и меняет исходный элемент на 99. Записанные результаты — `(77 10 99)`.'), '',
                '```lmx', (ROOT / 'docs/core_catalog/examples/array_argument_transfer.lm3').read_text().rstrip(), '```', '',
                '[' + text(lang, 'C99 prototype', 'Прототип C99') + '](' + source_viewer_url(
                    'docs/core_catalog/examples/array_argument_transfer.c', 1, output.relative_to(ROOT).as_posix(), lang, revision='main') + ') · [' +
                text(lang, 'Separate LMX file', 'Отдельный файл LMX') + '](' + source_viewer_url(
                    'docs/core_catalog/examples/array_argument_transfer.lm3', 1, output.relative_to(ROOT).as_posix(), lang, revision='main') + ')', '']
        elif anchor == 'native-callbacks':
            lines += [text(lang,
                'The shared names below describe roles confirmed by their source uses. A library-specific callback has its own descriptor beside that library\'s adapters, named after the native operation and parameter: for example, `sqlite3_set_authorizer_xAuth_callback` or `mbedtls_ssl_conf_dbg_f_dbg_callback`. Its complete C prototype remains in `cType`. Equal prototypes alone do not establish a shared callback contract.',
                'Общие имена ниже обозначают роли, подтверждённые использованием в исходниках. У библиотечной функции обратного вызова своё описание рядом с adapters библиотеки; имя образуется из нативной операции и параметра, например `sqlite3_set_authorizer_xAuth_callback` или `mbedtls_ssl_conf_dbg_f_dbg_callback`. Полный C-прототип хранится в `cType`. Совпадения прототипов недостаточно для общего договора функции обратного вызова.'), '', text(lang,
                'A named C callback typedef retains its original name and calling convention. A native callback pointer does not imply an implemented LMX trampoline. A function parameter declared with empty `()` retains its unspecified parameter list; it is not rewritten as a `(void)` prototype.',
                'Именованный C-тип функции обратного вызова сохраняет исходное имя и соглашение вызова. Переходник к вызываемому LMX требует собственной реализации. Параметр-функция с пустыми `()` сохраняет неуточнённый список параметров; он не превращается в прототип `(void)`.'), '']
        elif anchor == 'numeric-types':
            lines += [text(lang,
                f'Choose `bigint` for large integers, `decimal` for decimal fractions or `real` for binary arithmetic with selectable precision. The [numeric guide]({numeric_guide}) explains how to choose precision and rounding and who owns the result.',
                f'Для больших целых выберите `bigint`, для десятичных дробей — `decimal`, для двоичной арифметики с заданной точностью — `real`. В [разделе о числах]({numeric_guide}) разобраны выбор точности, округление и владение результатом.'), '']
        lines += [text(lang,
            '| LMX type | Exact native representation | Meaning and contract | C and LMX declarations |',
            '| Тип LMX | Точное нативное представление | Смысл и договор | Объявления C и LMX |'),
            '| --- | --- | --- | --- |']
        for name, row in selected:
            value = code(row['cType']) if row['cType'] else text(lang, 'Ordinary LMX value', 'Обычное значение LMX')
            description = (row['descriptionEn'] if lang == 'en' else russian_description(row['descriptionRu'])).replace('|', r'\|')
            lines.append(f'| <a id="type-{name}"></a>{code(row["lmxType"])} | {value} | {description} | {binding_cell(name, row, lang, output, sources)} |')
        lines.append('')
        if anchor == 'numeric-types':
            for _, row in selected:
                operations = ', '.join(code(op) for op in row.get('operations', '').split('|') if op)
                context = row.get('context')
                lines.append('- ' + code(row['lmxType']) + ': ' + operations + '. ' +
                             (text(lang, 'Context: ', 'Контекст: ') + code(context) + '. ' if context else '') +
                             text(lang, 'Build: ', 'Сборка: ') + source_link(row['build']) + '.')
            lines += ['', text(lang,
                f'Native `va_list` is separate from a numeric provider and from the ordinary `[]lmx` argument Array. At a high-level boundary, the existing [BridgeAbi\\VaList model]({abi}) records its owner and valid activation.',
                f'Нативный `va_list` отличается от числовых семейств и обычного аргумента-массива `[]lmx`. На высокой границе существующая [модель BridgeAbi\\VaList]({abi}) хранит владельца и действительную активацию.'), '']
    lines.extend([END, ''])
    return '\n'.join(lines)


def render_varargs(lang, output):
    guide = relative_link(f'docs/core_catalog/types/README.{lang}.md', output) + '#c-varargs'
    return '\n'.join([
        '<a id="c-varargs"></a>', '',
        text(lang, '## One Array argument for C `...`', '## Один аргумент-массив для C `...`'), '',
        text(lang,
             'A C function may accept a variable number of arguments after its fixed parameters. In LMX the variable part occupies one input, `[]lmx: varargs`. Each array element refers to a typed value. The adapter reads these elements in order and applies the default C promotions for that call.',
             'У функции C после обязательных параметров может стоять `...`. В LMX этой части вызова соответствует один вход `[]lmx: varargs`. Элементы массива ссылаются на типизированные значения. Adapter читает их по порядку и передаёт функции с обычными для C повышениями типов.'), '',
        text(lang,
             f'A `va_list` records the state of an argument traversal in C. Its lifetime follows `va_start`, `va_copy` and `va_end`. See [passing arguments]({guide}) for details.',
             f'Тип `va_list` хранит состояние обхода аргументов в C. Время его жизни задают операции `va_start`, `va_copy` и `va_end`. Подробнее о [передаче аргументов]({guide}).'), '',
    ])


def public_page(table, lang, output, sources=None):
    title = text(lang, '# Types and declarations', '# Типы и объявления')
    previous_title_anchor = text(lang, 'types-and-implementations', 'типы-и-реализации')
    nav = text(lang,
        f'[Basic operators](basic.{lang}.md) · [All operator groups](../operators.{lang}.md) · [Project documents LMX](../index.html?lang={lang})',
        f'[Базовые операторы](basic.{lang}.md) · [Все группы операторов](../operators.{lang}.md) · [Документы проекта LMX](../index.html?lang={lang})')
    return '<a id="' + previous_title_anchor + '"></a>\n\n' + title + '\n\n' + nav + '\n\n' + render_catalog(table, lang, output, sources) + '\n' + render_varargs(lang, output)


def update_guide(existing, block):
    if BEGIN in existing:
        start = existing.index(BEGIN)
        end = existing.index(END, start) + len(END)
        return existing[:start] + block.rstrip() + existing[end:]
    start = existing.index('<a id="type-registry"></a>')
    end = existing.index('<a id="c-varargs"></a>', start)
    return existing[:start] + block + '\n' + existing[end:]


def expected_catalogue_sections(root=ROOT):
    """Provide checked C/LMX blocks to the site's adapter-link validation.

    An isolated method catalogue may omit the shared types subsystem. Once
    its settings or any of its pages exists, all four sections are required.
    """
    root = Path(root)
    table_path = root / 'docs/core_catalog/types/type_table.lmx'
    if not table_path.is_file():
        if any((root / page).exists() for page in CATALOGUE_PAGES):
            raise ValueError('Type catalogue pages require ' + str(table_path))
        return {}
    table = read_table(table_path)
    sources = TypeSourceResolver(root, table)
    return {page: render_catalog(table, page.name.split('.')[-2], root / page, sources).rstrip()
            for page in CATALOGUE_PAGES}


def validated_catalogue_span(content, expected, page):
    """Authorize only the exact generated block, never filename-based labels.

    Host blob URLs may differ after mirror localization (GitHub → GitLab /
    Bitbucket); everything else in the marked block must match byte-for-byte.
    """
    if content.count(BEGIN) != 1 or content.count(END) != 1:
        raise ValueError(f'{page}: shared type catalogue needs one BEGIN/END marker pair')
    start = content.index(BEGIN)
    end = content.index(END) + len(END)
    actual = content[start:end]
    if end < start or canonicalize_repo_blob_urls(actual) != canonicalize_repo_blob_urls(expected):
        raise ValueError(f'{page}: stale generated type catalogue; run '
                         'python docs/core_catalog/tools/render_type_table.py --generate')
    return start, end


def expected_files(root=ROOT):
    table = read_table(root / 'docs/core_catalog/types/type_table.lmx')
    sources = TypeSourceResolver(root, table)
    for lang in ('en', 'ru'):
        public = root / f'html/operators/types.{lang}.md'
        yield public, public_page(table, lang, public, sources)
        guide = root / f'docs/core_catalog/types/README.{lang}.md'
        yield guide, update_guide(guide.read_text(), render_catalog(table, lang, guide, sources))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--check', action='store_true', help='Check generated sections without writing files')
    modes.add_argument('--generate', action='store_true', help='Write generated sections (the default mode)')
    args = parser.parse_args(argv)
    stale = []
    for path, content in expected_files():
        if path.read_text(encoding='utf-8') == content:
            continue
        stale.append(path.relative_to(ROOT).as_posix())
        if not args.check:
            path.write_text(content, encoding='utf-8', newline='\n')
    if args.check and stale:
        print('Stale type documentation: ' + ', '.join(stale), file=sys.stderr)
        return 1
    print(('PASS: ' if args.check else 'Updated: ') + f'{len(stale)} files; shared type settings drive both languages and both documentation surfaces')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
