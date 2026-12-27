#!/usr/bin/env python3
# a bare call of a name that no level declares, looked for in the face of the connected library (examples, 26 December 2026; opus; LANGUAGE-METHODS-BY-NAME section 6): the package is connected by
# the tool under the reserved name `lmx_library`; its `fun\const` holds the fields `name :@ @(Module\method)`; the call goes as the path to that field does. Over 224. Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (name, old[:90], text.count(old))
    texts[name] = text.replace(old, new)


lay("walk.lm2", """                if: state\\named != 1 && state\\flat != 0 && group != state\\group && out\\view = 0
""", """                # THE LIBRARY'S FACE: a call of a name that no level declares is looked for among the constants of the connected library, `lmx_library\\fun\\const`,
                # and goes on as the path to that field does; a name of the program's own, found above, is the program's
                if: state\\named = 0 && state\\flat != 0 && group = state\\group && out\\view = 0 && group != 0
                    face_named :int state\\named
                    # a package is found as the dot finds it: by the Builder, from the place that asks
                    face_from :@KernelLmx state\\method
                    if: state\\origin != 0
                        face_from := state\\origin
                    if: face_from = 0
                        face_from := group
                    face :@KernelLmx Builder\\arena_package_to_ref_lmx\\reached(arena face_from Names\\arena_bytes_count\\intern(arena "lmx_library" 11U))
                    if: face != 0
                        face := Walk\\state_holder_name_to_ref_lmx\\level(state face Names\\arena_bytes_count\\intern(arena "fun" 3U))
                    if: face != 0
                        face := Walk\\state_holder_name_to_ref_lmx\\level(state face Names\\arena_bytes_count\\intern(arena "const" 5U))
                    if: face != 0
                        face_cell :@@ 0
                        if: Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state face name @face_cell) != 0
                            group := face
                    state\\named := face_named
                if: state\\named != 1 && state\\flat != 0 && group != state\\group && out\\view = 0
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
