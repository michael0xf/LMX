#!/usr/bin/env python3
"""Import parameter contracts from pinned, locally checked out Khronos sources.

This reads XML as data. It neither fetches repositories nor evaluates entities,
and accepts only commands and formals explicitly present in the reference page.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import html
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict, deque


def without_doctype(value):
    start = value.find("<!DOCTYPE")
    if start < 0:
        return value
    depth, quote = 0, None
    for pos in range(start + 9, len(value)):
        char = value[pos]
        if quote:
            if char == quote:
                quote = None
        elif char in "\"'":
            quote = char
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
        elif char == ">" and not depth:
            return value[:start] + value[pos + 1:]
    raise ValueError("Unterminated XML doctype")


def xml_document(value):
    value = without_doctype(value)
    # DocBook's external MathML DTD supplies this namespace in older pages.
    # Restore only the known binding; never fetch or evaluate an external DTD.
    if "mml:" in value and "xmlns:mml=" not in value:
        value = re.sub(r"(<refentry\b)",
                       r'\1 xmlns:mml="http://www.w3.org/1998/Math/MathML"', value, count=1)
    def entity(match):
        decoded = html.unescape(match[0])
        return html.escape(decoded, quote=False)
    value = re.sub(r"&(?!amp;|lt;|gt;|quot;|apos;|#)([A-Za-z_][\w.:-]*);", entity, value)
    root = ET.fromstring(value)
    for node in root.iter():
        node.tag = node.tag.split("}")[-1]
    return root


def prose(node):
    return re.sub(r"\s+", " ", "".join(node.itertext())).strip() if node is not None else ""


def reference_contracts(checkout, directories):
    checkout = Path(checkout).resolve()
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()
    repository = checkout.name
    contracts, errors = {}, []
    for directory in directories:
        for path in sorted((checkout / directory).glob("*.xml")):
            raw = path.read_text(encoding="utf-8")
            try:
                root = xml_document(raw)
            except (ET.ParseError, ValueError) as error:
                errors.append({"path": path.relative_to(checkout).as_posix(), "error": str(error)})
                continue
            parameters = {}
            for section in root.findall("refsect1"):
                if prose(section.find("title")).lower() != "parameters":
                    continue
                for entry in section.findall(".//varlistentry"):
                    names = [prose(node) for term in entry.findall("term")
                             for node in term.findall(".//parameter")]
                    description = prose(entry.find("listitem/para"))
                    if description:
                        for name in names:
                            parameters[name] = description
            if not parameters:
                continue
            source = {
                "repository": "KhronosGroup/" + repository,
                "path": path.relative_to(checkout).as_posix(),
                "revision": revision,
                "sha256": hashlib.sha256(raw.encode()).hexdigest(),
                "line": 1,
                "role": "khronos_argument_reference",
                "copyright": [prose(node) for node in root.findall(".//copyright")],
            }
            copyright_section = next((section for section in root.findall("refsect1")
                                      if prose(section.find("title")).lower() == "copyright"), None)
            source["license_notice"] = prose(copyright_section)
            source["url"] = "https://github.com/" + source["repository"] + "/blob/" + revision + "/" + source["path"]
            for prototype in root.findall(".//funcprototype"):
                symbol = prose(prototype.find("funcdef/function"))
                formals = []
                for parameter in prototype.findall("paramdef"):
                    name = prose(parameter.find("parameter"))
                    if name:
                        typ = re.sub(r"\b" + re.escape(name) + r"\b", "", prose(parameter)).strip()
                        formals.append({"name": name, "type": typ})
                if symbol and symbol not in contracts:
                    contracts[symbol] = {"parameters": parameters, "formals": formals, "source": source}
    return contracts, errors


def registry_commands(checkout):
    """Read explicit command aliases and complete signatures from gl.xml."""
    checkout = Path(checkout).resolve()
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=checkout, text=True).strip()
    path = checkout / "xml/gl.xml"
    raw = path.read_bytes()
    root = ET.fromstring(raw)
    source = {"repository": "KhronosGroup/OpenGL-Registry", "path": "xml/gl.xml",
              "revision": revision, "sha256": hashlib.sha256(raw).hexdigest(),
              "line": 1, "role": "khronos_command_registry",
              "license": "Apache-2.0",
              "url": f"https://github.com/KhronosGroup/OpenGL-Registry/blob/{revision}/xml/gl.xml"}
    result = {}
    for command in root.findall("commands/command"):
        symbol = prose(command.find("proto/name"))
        if not symbol:
            continue
        formals = []
        for param in command.findall("param"):
            name = prose(param.find("name"))
            typ = re.sub(r"\b" + re.escape(name) + r"\b", "", prose(param)).strip()
            formals.append({"name": name, "type": typ,
                            **{key: param.attrib[key] for key in ("group", "class", "kind", "len")
                               if key in param.attrib}})
        result[symbol] = {"formals": formals,
                          "aliases": [node.attrib["name"] for node in command.findall("alias")],
                          "source": source}
    return result


def normalized_type(value, aliases=None):
    # GLvoid is an alias of void. Array parameters decay at a C call boundary;
    # this does not turn their elements into output or change their extent.
    value = re.sub(r"\bGLvoid\b", "void", value)
    if aliases:
        # Only equivalences written in the pinned registry are accepted.
        value = re.sub(r"\b[A-Za-z_]\w*\b", lambda m: aliases.get(m[0], m[0]), value)
    value = re.sub(r"\[[^]]*\]\s*$", "*", value)
    # Qualifiers before the first indirection belong to its base type. Their
    # order is immaterial; a qualifier after '*' still qualifies that pointer.
    prefix, marker, tail = value.partition("*")
    words = prefix.split()
    qualifiers = {"const", "volatile", "restrict"}
    if words and all(re.fullmatch(r"[A-Za-z_]\w*", word) for word in words):
        prefix = " ".join([*(word for word in ("const", "volatile", "restrict") if word in words),
                           *(word for word in words if word not in qualifiers)])
        value = prefix + marker + tail
    return re.sub(r"\s+", "", value)


def same_signature(arguments, formals, aliases=None):
    return len(arguments) == len(formals) and all(
        normalized_type(argument["c_type"], aliases) == normalized_type(formal["type"], aliases)
        for argument, formal in zip(arguments, formals))


def registry_type_aliases(checkout):
    """Equate only typedefs with identical complete registry declarations.

    In particular, conditional GLhandleARB declarations are not collapsed into
    GLuint. Callback calling conventions and every nested qualifier survive.
    """
    path = Path(checkout) / "xml/gl.xml"
    root = ET.fromstring(path.read_bytes())
    groups = defaultdict(list)
    for node in root.findall("types/type"):
        names = node.findall("name")
        if len(names) != 1 or not prose(node).startswith("typedef "):
            continue
        name = prose(names[0])
        if not re.fullmatch(r"[A-Za-z_]\w*", name):
            continue
        # Preserve apientry explicitly; itertext alone would discard it.
        parts = [node.text or ""]
        for child in node:
            parts.append("__TYPE__" if child is names[0] else
                         "__APIENTRY__" if child.tag == "apientry" else prose(child))
            parts.append(child.tail or "")
        declaration = re.sub(r"\s+", "", "".join(parts))
        if "#" not in declaration:
            groups[declaration].append(name)
    return {name: sorted(names)[0] for names in groups.values() if len(names) > 1 for name in names}


def alias_targets(symbol, arguments, registry, aliases=None):
    """Walk explicit alias edges in both directions, checking every signature."""
    neighbors = defaultdict(set)
    for name, row in registry.items():
        for target in row.get("aliases", ()):
            neighbors[name].add(target)
            neighbors[target].add(name)
    visited, queue, result = {symbol}, deque([symbol]), []
    while queue:
        name = queue.popleft()
        row = registry.get(name)
        if not row or not same_signature(arguments, row["formals"], aliases):
            continue
        if name != symbol:
            result.append((name, row["source"]))
        for target in sorted(neighbors[name]):
            if target not in visited:
                visited.add(target)
                queue.append(target)
    return result


def collect_khronos_arguments(records, document):
    """Match exact prototypes and aliases explicitly listed by the registry.

    Extension suffixes are never removed heuristically. A reference page may
    use different formal names; ordered mapping is accepted only after checking
    the complete native signature. The caller's LMX types are never changed.
    """
    commands = document["commands"]
    registry = document["registry_commands"]
    aliases = document.get("type_aliases", {})
    result = {}
    rows = records.values() if isinstance(records, dict) else records
    for record in rows:
        if record["component"] != "platform_extra:sdl3":
            continue
        arguments = record["arguments"]
        symbol = record["symbol"]
        candidates = [(symbol, None)]
        registered = registry.get(symbol)
        if registered and same_signature(arguments, registered["formals"], aliases):
            candidates.extend(alias_targets(symbol, arguments, registry, aliases))
        meanings = {}
        for target, alias_evidence in candidates:
            contract = commands.get(target)
            if not contract or not same_signature(arguments, contract["formals"], aliases):
                continue
            for argument, formal in zip(arguments, contract["formals"]):
                name = argument["c_name"]
                description = contract["parameters"].get(formal["name"])
                if argument.get("description") or name in meanings or not description:
                    continue
                meanings[name] = {"description": description, "source": contract["source"],
                                  "meaning_kind": "khronos_reference",
                                  "reference_symbol": target, "reference_parameter": formal["name"]}
                if alias_evidence or (aliases and registered):
                    meanings[name]["related_sources"] = [alias_evidence or registered["source"]]
        if meanings:
            result[record["id"]] = meanings
    return result


# These describe explicit Khronos parameter annotations. They do not classify
# arbitrary variables by their spelling, guess an extension's core equivalent,
# or infer pointer direction/ownership from its C type.
ENUM_ROLES = {
    "TextureTarget": ("Texture target selecting the texture type.", "Цель текстуры, определяющая её вид."),
    "TextureUnit": ("Texture unit selected by a GL_TEXTUREi token.", "Текстурный блок, выбранный константой GL_TEXTUREi."),
    "ProgramTarget": ("Target selecting the kind of GPU program.", "Цель, определяющая вид программы GPU."),
    "VertexStreamATI": ("Vertex stream selected by the ATI vertex-stream token.", "Поток вершин, выбранный константой расширения ATI."),
    "InternalFormat": ("Internal image format: components and their storage representation.", "Внутренний формат изображения: состав компонентов и способ их хранения."),
    "SizedInternalFormat": ("Sized internal image format, including the component bit depths.", "Внутренний формат изображения с указанной разрядностью компонентов."),
    "PixelFormat": ("Pixel format specifying the set and order of components.", "Формат пикселя, задающий набор и порядок компонентов."),
    "PixelType": ("Scalar or packed representation of pixel components.", "Скалярное или упакованное представление компонентов пикселя."),
    "PrimitiveType": ("Kind of geometric primitives to process.", "Вид обрабатываемых геометрических примитивов."),
    "TexCoordPointerType": ("Numeric type of the texture-coordinate array elements.", "Числовой тип элементов массива текстурных координат."),
    "FramebufferTarget": ("Framebuffer target used by this operation.", "Цель буфера кадра, к которой относится операция."),
    "FramebufferAttachment": ("Framebuffer attachment point selected by its token.", "Точка присоединения изображения к буферу кадра."),
    "MatrixMode": ("Matrix mode selecting the affected matrix stack.", "Режим матриц, выбирающий стек матриц для операции."),
    "TriangleFace": ("Face selection: front, back, or both sides.", "Стороны граней: лицевые, обратные или обе."),
    "DrawElementsType": ("Unsigned integer representation of element indices.", "Беззнаковое целочисленное представление индексов элементов."),
    "TextureCoordName": ("Texture-coordinate component selected by its token.", "Выбранная компонента текстурных координат."),
    "TextureGenParameter": ("Texture-coordinate generation parameter to access.", "Параметр генерации текстурных координат, к которому относится вызов."),
    "VertexPointerType": ("Numeric type of the vertex-coordinate array elements.", "Числовой тип элементов массива координат вершин."),
    "ColorPointerType": ("Numeric type of the color-array elements.", "Числовой тип элементов массива цветов."),
    "NormalPointerType": ("Numeric type of the normal-array elements.", "Числовой тип элементов массива нормалей."),
    "VertexAttribPointerType": ("Numeric type of generic vertex-attribute array elements.", "Числовой тип элементов массива обобщённых атрибутов вершин."),
    "MaterialParameter": ("Material property selected by its token.", "Выбранное свойство материала."),
    "TextureParameterName": ("Texture parameter selected by its token.", "Выбранный параметр текстуры."),
    "GetTextureParameter": ("Texture property whose value is queried.", "Свойство текстуры, значение которого запрашивается."),
    "BufferTargetARB": ("Buffer binding target selected by its token.", "Цель привязки буфера, выбранная константой OpenGL."),
    "EnableCap": ("OpenGL capability selected by its token.", "Выбранная возможность OpenGL."),
    "PathElementType": ("Representation of path element indices.", "Представление индексов элементов контура."),
    "PathCoordType": ("Numeric representation of path coordinates.", "Числовое представление координат контура."),
    "PathTransformType": ("Kind of transformation applied to paths.", "Вид преобразования, применяемого к контурам."),
    "PathGenMode": ("Path coordinate-generation mode.", "Режим генерации координат контура."),
    "PathParameter": ("Path property selected by its token.", "Выбранное свойство контура."),
    "TextureEnvTarget": ("Texture-environment target.", "Цель настройки текстурного окружения."),
    "TextureEnvParameter": ("Texture-environment property selected by its token.", "Выбранное свойство текстурного окружения."),
    "MapTarget": ("Evaluator map selected by its token.", "Карта вычислителя, выбранная константой OpenGL."),
    "MapQuery": ("Evaluator-map property to query.", "Запрашиваемое свойство карты вычислителя."),
    "PixelMap": ("Pixel-transfer lookup table selected by its token.", "Выбранная таблица преобразования значений пикселей."),
    "RenderbufferTarget": ("Renderbuffer target for this operation.", "Цель буфера визуализации для этой операции."),
    "QueryTarget": ("Kind of query selected by its target token.", "Вид запроса, выбранный константой цели."),
    "ProgramInterface": ("Program interface containing the resources concerned by the operation.", "Интерфейс программы, содержащий ресурсы, к которым относится операция."),
    "ExternalHandleType": ("Type of external resource handle.", "Вид внешнего дескриптора ресурса."),
    "DebugSource": ("Source category of debug messages.", "Категория источника отладочных сообщений."),
    "DebugSeverity": ("Severity category of debug messages.", "Уровень серьёзности отладочных сообщений."),
    "DebugType": ("Type category of debug messages.", "Категория отладочных сообщений."),
    "ScalarType": ("Numeric representation of scalar values.", "Числовое представление скалярных значений."),
    "IndexPointerType": ("Numeric type of color-index array elements.", "Числовой тип элементов массива индексов цветов."),
    "ShaderType": ("Shader stage selected by its token.", "Выбранная стадия шейдера."),
    "ShaderParameterName": ("Shader property selected by its token.", "Выбранное свойство шейдера."),
    "GetPName": ("OpenGL state property selected for a query.", "Свойство состояния OpenGL, значение которого запрашивается."),
    "BlendEquationModeEXT": ("Blend equation used to combine source and destination components.", "Уравнение смешивания компонентов исходного и целевого цветов."),
    "BlendingFactor": ("Blend factor used to weight a color component.", "Коэффициент смешивания, задающий вес компоненты цвета."),
    "DepthFunction": ("Comparison function for the depth test.", "Функция сравнения для проверки глубины."),
    "StencilFunction": ("Comparison function for the stencil test.", "Функция сравнения для проверки трафарета."),
    "StencilOp": ("Operation applied to stencil values.", "Операция над значениями трафарета."),
    "FrontFaceDirection": ("Winding order identifying front-facing polygons.", "Порядок обхода вершин, определяющий лицевую сторону многоугольника."),
    "PolygonMode": ("Polygon rasterization mode.", "Режим растеризации многоугольников."),
    "PixelStoreParameter": ("Pixel pack/unpack memory-layout parameter.", "Параметр размещения пикселей в памяти при упаковке или распаковке."),
}

OBJECT_ROLES = {
    "program": ("program", "program"), "texture": ("texture", "texture"),
    "buffer": ("buffer", "buffer"), "vertex array": ("vertex array", "vertex array"),
    "framebuffer": ("framebuffer", "framebuffer"), "renderbuffer": ("renderbuffer", "renderbuffer"),
    "program pipeline": ("program pipeline", "program pipeline"), "query": ("query", "query"),
    "shader": ("shader", "shader"), "display list": ("display list", "display list"),
    "sampler": ("sampler", "sampler"), "transform feedback": ("transform feedback", "transform feedback"),
}

OBJECT_RUSSIAN = {
    "program": ("программы", "программ"), "texture": ("текстуры", "текстур"),
    "buffer": ("буфера", "буферов"), "vertex array": ("массива вершин", "массивов вершин"),
    "framebuffer": ("буфера кадра", "буферов кадра"),
    "renderbuffer": ("буфера визуализации", "буферов визуализации"),
    "program pipeline": ("программного конвейера", "программных конвейеров"),
    "query": ("запроса", "запросов"), "shader": ("шейдера", "шейдеров"),
    "display list": ("списка отображения", "списков отображения"),
    "sampler": ("семплера", "семплеров"),
    "transform feedback": ("объекта обратной связи преобразования", "объектов обратной связи преобразования"),
}


KIND_ROLES = {
    "Color": ("Color information: a color value or its components.",
              "Цвет: значение цвета или составляющие его компоненты."),
    "Coord": ("Coordinate values.", "Значения координат."),
    "WinCoord": ("Coordinates in the window coordinate system.",
                 "Координаты в системе координат окна."),
    "Clamped[0; 1]": ("A value clamped to the interval from 0 to 1.",
                       "Значение, ограничиваемое интервалом от 0 до 1."),
    "Clamped[-1; 1]": ("A value clamped to the interval from -1 to 1.",
                        "Значение, ограничиваемое интервалом от −1 до 1."),
    "StencilValue": ("Stencil value before the stencil mask is applied.",
                     "Значение трафарета до применения битовой маски."),
    "StencilMask": ("Bit mask applied to stencil values.",
                    "Битовая маска, применяемая к значениям трафарета."),
    "CompressedTextureARB": ("Compressed texture image data.",
                             "Сжатые данные изображения текстуры."),
    "BufferOffset": ("Offset within the buffer storage.",
                     "Смещение внутри хранилища буфера."),
    "BufferSize": ("Size of the buffer storage region.",
                   "Размер области хранилища буфера."),
    "String": ("Character string data.", "Данные символьной строки."),
    "DrawBufferIndex": ("Index selecting a draw buffer.",
                        "Индекс, выбирающий буфер для рисования."),
    "ColorIndexValue": ("Color index value.", "Индекс цвета."),
    "ColorIndexMask": ("Bit mask applied to a color index.",
                       "Битовая маска, применяемая к индексу цвета."),
    "SelectName": ("Name on the selection name stack used in GL_SELECT mode.",
                   "Имя в стеке имён для выбора объектов в режиме GL_SELECT."),
    "FeedbackElement": ("Marker placed in the feedback buffer.",
                        "Маркер, помещаемый в буфер обратной связи."),
}


def registry_kind_meaning(formal):
    """Describe only kinds explicitly defined by the Khronos registry.

    CheckedInt32/CheckedFloat32 do not explain the information carried by a
    value and are deliberately omitted. A kind says nothing about ownership,
    pointer direction, termination, or whether storage has been prepared.
    """
    pairs = []
    for kind in formal.get("kind", "").split(","):
        kind = kind.strip()
        pair = KIND_ROLES.get(kind)
        if match := re.fullmatch(r"Matrix([234])x([234])", kind):
            columns, rows = match.groups()
            pair = (f"Matrix elements: {columns} columns and {rows} rows.",
                    f"Элементы матрицы: {columns} столбца и {rows} строки.")
        elif match := re.fullmatch(r"Vector([1234])", kind):
            count = int(match[1])
            pair = (f"Vector data with {count} component" + ("." if count == 1 else "s."),
                    "Данные вектора: " + ("одна компонента." if count == 1 else f"{count} компоненты."))
        if pair:
            pairs.append(pair)
    if not pairs:
        return None
    pair = tuple(" ".join(part[language] for part in pairs) for language in range(2))
    extent = formal.get("len", "")
    if re.fullmatch(r"[1-9][0-9]*", extent):
        pair = (pair[0] + f" Number of elements: {extent}.",
                pair[1] + f" Число элементов: {extent}.")
    return pair


def collect_khronos_registry_roles(records, document):
    """Use registry-defined enum/object roles only where no manual matched."""
    reference = collect_khronos_arguments(records, document)
    result = {}
    rows = records.values() if isinstance(records, dict) else records
    for record in rows:
        if record["component"] != "platform_extra:sdl3":
            continue
        command = document["registry_commands"].get(record["symbol"])
        if not command or not same_signature(record["arguments"], command["formals"], document.get("type_aliases")):
            continue
        meanings = {}
        for argument, formal in zip(record["arguments"], command["formals"]):
            name = argument["c_name"]
            if argument.get("description") or name in reference.get(record["id"], {}):
                continue
            pair = ENUM_ROLES.get(formal.get("group"))
            object_kind = OBJECT_ROLES.get(formal.get("class"))
            if pair is None and object_kind:
                plural = "*" in formal["type"] or "[" in formal["type"]
                pair = (("Names of " if plural else "Name of a ") + object_kind[0] + (" objects." if plural else " object."),
                        ("Имена " if plural else "Имя ") + OBJECT_RUSSIAN[formal["class"]][int(plural)] + ".")
            if pair is None:
                pair = registry_kind_meaning(formal)
            if pair is not None:
                meanings[name] = {"description": pair[0], "description_ru": pair[1],
                                  "source": command["source"], "meaning_kind": "khronos_registry_parameter_role"}
        if meanings:
            result[record["id"]] = meanings
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--opengl-refpages", type=Path, required=True)
    parser.add_argument("--egl-registry", type=Path, required=True)
    parser.add_argument("--opengl-registry", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--help-index", type=Path,
                        help="Optionally export matched argument meanings, not the reference catalogue")
    parser.add_argument("--registry-roles", action="store_true",
                        help="With --help-index, export bilingual roles explicitly annotated in gl.xml")
    args = parser.parse_args()
    gl, gl_errors = reference_contracts(args.opengl_refpages, ("gl4", "gl2.1", "es3"))
    egl, egl_errors = reference_contracts(args.egl_registry, ("sdk/docs/man",))
    document = {"format": "lmx.khronos-argument-contracts.v1", "commands": dict(sorted({**gl, **egl}.items())),
                "registry_commands": registry_commands(args.opengl_registry),
                "type_aliases": registry_type_aliases(args.opengl_registry),
                "parse_errors": gl_errors + egl_errors}
    if args.help_index:
        records = json.loads(gzip.decompress(args.help_index.read_bytes()))["entries"]
        document = (collect_khronos_registry_roles(records, document) if args.registry_roles else
                    collect_khronos_arguments(records, document))
    elif args.registry_roles:
        parser.error("--registry-roles requires --help-index")
    payload = json.dumps(document, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    if args.output.suffix == ".gz":
        payload = gzip.compress(payload, mtime=0)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(payload)
    if args.help_index:
        descriptions = Counter(argument["description"] for row in document.values() for argument in row.values())
        print(f"Matched {sum(descriptions.values())} arguments in {len(document)} methods; "
              f"{len(descriptions)} distinct descriptions")
    else:
        print(f"Imported {len(document['commands'])} commands; {len(document['parse_errors'])} XML files rejected")


if __name__ == "__main__":
    main()
