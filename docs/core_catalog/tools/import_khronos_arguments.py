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
from collections import Counter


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


def normalized_type(value):
    # GLvoid is an alias of void. Array parameters decay at a C call boundary;
    # this does not turn their elements into output or change their extent.
    value = re.sub(r"\bGLvoid\b", "void", value)
    value = re.sub(r"\[[^]]*\]\s*$", "*", value)
    return re.sub(r"\s+", "", value)


def same_signature(arguments, formals):
    return len(arguments) == len(formals) and all(
        normalized_type(argument["c_type"]) == normalized_type(formal["type"])
        for argument, formal in zip(arguments, formals))


def collect_khronos_arguments(records, document):
    """Match exact prototypes and aliases explicitly listed by the registry.

    Extension suffixes are never removed heuristically. A reference page may
    use different formal names; ordered mapping is accepted only after checking
    the complete native signature. The caller's LMX types are never changed.
    """
    commands = document["commands"]
    registry = document["registry_commands"]
    result = {}
    rows = records.values() if isinstance(records, dict) else records
    for record in rows:
        if record["component"] != "platform_extra:sdl3":
            continue
        arguments = record["arguments"]
        symbol = record["symbol"]
        candidates = [(symbol, None)]
        registered = registry.get(symbol)
        if registered and same_signature(arguments, registered["formals"]):
            candidates.extend((alias, registered["source"]) for alias in registered["aliases"])
        meanings = {}
        for target, alias_evidence in candidates:
            contract = commands.get(target)
            if not contract or not same_signature(arguments, contract["formals"]):
                continue
            for argument, formal in zip(arguments, contract["formals"]):
                name = argument["c_name"]
                description = contract["parameters"].get(formal["name"])
                if argument.get("description") or name in meanings or not description:
                    continue
                meanings[name] = {"description": description, "source": contract["source"],
                                  "meaning_kind": "khronos_reference",
                                  "reference_symbol": target, "reference_parameter": formal["name"]}
                if alias_evidence:
                    meanings[name]["related_sources"] = [alias_evidence]
        if meanings:
            result[record["id"]] = meanings
    return result


# These describe explicit Khronos parameter annotations. They do not classify
# arbitrary variables by their spelling, guess an extension's core equivalent,
# or infer pointer direction/ownership from its C type.
ENUM_ROLES = {
    "TextureTarget": ("Texture target selecting the texture type.", "Texture target, выбирающий тип texture."),
    "TextureUnit": ("Texture unit selected by a GL_TEXTUREi token.", "Texture unit, выбранный token GL_TEXTUREi."),
    "ProgramTarget": ("Target selecting the kind of GPU program.", "Target, выбирающий вид GPU program."),
    "VertexStreamATI": ("Vertex stream selected by the ATI vertex-stream token.", "Vertex stream, выбранный token ATI vertex stream."),
    "InternalFormat": ("Internal image format: components and their storage representation.", "Internal image format: components и их storage representation."),
    "SizedInternalFormat": ("Sized internal image format, including the component bit depths.", "Sized internal image format с bit depths components."),
    "PixelFormat": ("Pixel format specifying the set and order of components.", "Pixel format, задающий набор и порядок components."),
    "PixelType": ("Scalar or packed representation of pixel components.", "Scalar либо packed representation pixel components."),
    "PrimitiveType": ("Kind of geometric primitives to process.", "Тип обрабатываемых geometric primitives."),
    "TexCoordPointerType": ("Numeric type of the texture-coordinate array elements.", "Numeric type элементов texture-coordinate array."),
    "FramebufferTarget": ("Framebuffer target used by this operation.", "Framebuffer target этой операции."),
    "FramebufferAttachment": ("Framebuffer attachment point selected by its token.", "Framebuffer attachment point, выбранный token."),
    "MatrixMode": ("Matrix mode selecting the affected matrix stack.", "Matrix mode, выбирающий matrix stack."),
    "TriangleFace": ("Face selection: front, back, or both sides.", "Выбор сторон: front, back либо обе стороны."),
    "DrawElementsType": ("Unsigned integer representation of element indices.", "Unsigned integer representation element indices."),
    "TextureCoordName": ("Texture-coordinate component selected by its token.", "Texture-coordinate component, выбранная token."),
    "TextureGenParameter": ("Texture-coordinate generation parameter to access.", "Параметр texture-coordinate generation, к которому относится вызов."),
    "VertexPointerType": ("Numeric type of the vertex-coordinate array elements.", "Numeric type элементов vertex-coordinate array."),
    "ColorPointerType": ("Numeric type of the color-array elements.", "Numeric type элементов color array."),
    "NormalPointerType": ("Numeric type of the normal-array elements.", "Numeric type элементов normal array."),
    "VertexAttribPointerType": ("Numeric type of generic vertex-attribute array elements.", "Numeric type элементов generic vertex-attribute array."),
    "MaterialParameter": ("Material property selected by its token.", "Material property, выбранное token."),
    "TextureParameterName": ("Texture parameter selected by its token.", "Texture parameter, выбранный token."),
    "GetTextureParameter": ("Texture property whose value is queried.", "Texture property, значение которого запрашивается."),
    "BufferTargetARB": ("Buffer binding target selected by its token.", "Buffer binding target, выбранный token."),
    "EnableCap": ("OpenGL capability selected by its token.", "OpenGL capability, выбранная token."),
    "PathElementType": ("Representation of path element indices.", "Representation path element indices."),
    "PathCoordType": ("Numeric representation of path coordinates.", "Numeric representation path coordinates."),
    "PathTransformType": ("Kind of transformation applied to paths.", "Тип transformation, применяемой к paths."),
    "PathGenMode": ("Path coordinate-generation mode.", "Режим path coordinate generation."),
    "PathParameter": ("Path property selected by its token.", "Path property, выбранное token."),
    "TextureEnvTarget": ("Texture-environment target.", "Texture-environment target."),
    "TextureEnvParameter": ("Texture-environment property selected by its token.", "Texture-environment property, выбранное token."),
    "MapTarget": ("Evaluator map selected by its token.", "Evaluator map, выбранная token."),
    "MapQuery": ("Evaluator-map property to query.", "Запрашиваемое свойство evaluator map."),
    "PixelMap": ("Pixel-transfer lookup table selected by its token.", "Pixel-transfer lookup table, выбранная token."),
    "RenderbufferTarget": ("Renderbuffer target for this operation.", "Renderbuffer target этой операции."),
    "QueryTarget": ("Kind of query selected by its target token.", "Вид query, выбранный target token."),
    "ProgramInterface": ("Program interface containing the resources concerned by the operation.", "Program interface, содержащий resources этой операции."),
    "ExternalHandleType": ("Type of external resource handle.", "Тип external resource handle."),
    "DebugSource": ("Source category of debug messages.", "Source category debug messages."),
    "DebugSeverity": ("Severity category of debug messages.", "Severity category debug messages."),
    "DebugType": ("Type category of debug messages.", "Type category debug messages."),
    "ScalarType": ("Numeric representation of scalar values.", "Numeric representation scalar values."),
    "IndexPointerType": ("Numeric type of color-index array elements.", "Numeric type элементов color-index array."),
    "ShaderType": ("Shader stage selected by its token.", "Shader stage, выбранная token."),
    "ShaderParameterName": ("Shader property selected by its token.", "Shader property, выбранное token."),
    "GetPName": ("OpenGL state property selected for a query.", "OpenGL state property, выбранное для query."),
    "BlendEquationModeEXT": ("Blend equation used to combine source and destination components.", "Blend equation для объединения source и destination components."),
    "BlendingFactor": ("Blend factor used to weight a color component.", "Blend factor, задающий вес color component."),
    "DepthFunction": ("Comparison function for the depth test.", "Функция сравнения depth test."),
    "StencilFunction": ("Comparison function for the stencil test.", "Функция сравнения stencil test."),
    "StencilOp": ("Operation applied to stencil values.", "Операция над stencil values."),
    "FrontFaceDirection": ("Winding order identifying front-facing polygons.", "Winding order, определяющий front-facing polygons."),
    "PolygonMode": ("Polygon rasterization mode.", "Режим polygon rasterization."),
    "PixelStoreParameter": ("Pixel pack/unpack memory-layout parameter.", "Параметр memory layout для pixel pack/unpack."),
}

OBJECT_ROLES = {
    "program": ("program", "program"), "texture": ("texture", "texture"),
    "buffer": ("buffer", "buffer"), "vertex array": ("vertex array", "vertex array"),
    "framebuffer": ("framebuffer", "framebuffer"), "renderbuffer": ("renderbuffer", "renderbuffer"),
    "program pipeline": ("program pipeline", "program pipeline"), "query": ("query", "query"),
    "shader": ("shader", "shader"), "display list": ("display list", "display list"),
    "sampler": ("sampler", "sampler"), "transform feedback": ("transform feedback", "transform feedback"),
}


def collect_khronos_registry_roles(records, document):
    """Use registry-defined enum/object roles only where no manual matched."""
    reference = collect_khronos_arguments(records, document)
    result = {}
    rows = records.values() if isinstance(records, dict) else records
    for record in rows:
        if record["component"] != "platform_extra:sdl3":
            continue
        command = document["registry_commands"].get(record["symbol"])
        if not command or not same_signature(record["arguments"], command["formals"]):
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
                        ("Имена " if plural else "Имя ") + object_kind[1] + (" objects." if plural else " object."))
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
