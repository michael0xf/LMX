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

# the walk names what it did not find in the diagnostic itself (not in the words): the tool reads it
lay("layout.lm2", """            rule :@KernelLmx, node :@KernelLmx, fault :int
""", """            rule :@KernelLmx, node :@KernelLmx, fault :int, missing :@KernelLmx
""")
lay("unit.lm2", """                noted :int Unit\\arena_refused_text_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) rule state\\method)
                LowerOut\\text_to_int\\release(rule)
                return: noted
""", """                noted :int Unit\\arena_refused_text_node_to_int\\note(state\\arena Unit\\state_to_ref_array\\list(state) rule state\\method)
                LowerOut\\text_to_int\\release(rule)
                # a call of a name that no declaration has: the name stands in the diagnostic, for the tool to connect the library that may have it
                if: noted = 0 && state\\form_name != 0 && state\\form != 0 && state\\form_group != 0 && Memory\\text\\measure(state\\form) = 11U && Memory\\left_right_count\\compare(state\\form "call_method" 11U) = 0
                    whys :@char Walk\\state_group_name_to_ref_char\\sentence(state state\\form_group state\\form_name)
                    if: Memory\\text\\measure(whys) = 39U && Memory\\left_right_count\\compare(whys "The program has no method of this name." 39U) = 0
                        held :@KernelLmx (Unit\\state_to_ref_array\\list(state))@
                        if: held != 0 && length(held) != 0U
                            rows :@@ (cast: (@@) held\\storage)
                            last :@SysDiagnosticFields (cast: (@SysDiagnosticFields) (cast: (@KernelLmx) rows[length(held) - 1U])\\storage)
                            last\\missing := state\\form_name
                return: noted
""")
lay("tool.lm2", """            made_out :@@
            return: int
            # THE PROGRAM COMPILED BY THE OPERATOR""", """            made_out :@@
            ask :int
            return: int
            # THE PROGRAM COMPILED BY THE OPERATOR""")
lay("tool.lm2", """                if: length(answer\\errors) != 0U || pending != 0
                    # 11 where a rule refuses the text""", """                if: (length(answer\\errors) != 0U || pending != 0) && ask != 0
                    # 16, told to no one: a name the walk did not find may be the library's
                    if: Tool\\arena_errors_missing\\missing(answer\\errors) != 0 || (pending != 0 && Tool\\arena_errors_missing\\missing(answer\\unwritten) != 0)
                        return: 16
                if: length(answer\\errors) != 0U || pending != 0
                    # 11 where a rule refuses the text""")
lay("tool.lm2", """        arena_errors:
            arena :@KernelArena
""", """        # 1 where one of the diagnostics names a call that found no method
        arena_errors_missing:
            errors :@KernelLmx
            return: int
            missing:
                if: errors = 0
                    return: 0
                at :size_t 0U
                while: at < length(errors)
                    slots :@@ (cast: (@@) errors\\storage)
                    diagnostic :@SysDiagnosticFields (cast: (@SysDiagnosticFields) (cast: (@KernelLmx) slots[at])\\storage)
                    if: diagnostic\\missing != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        arena_errors:
            arena :@KernelArena
""")
lay("tool.lm2", """                if: result = 0
                    result := Tool\\arena_root_made\\compile(home root unchanged @made_read)
""", """                if: result = 0
                    result := Tool\\arena_root_made\\compile(home root unchanged @made_read 1)
                # THE LIBRARY BY NAME: a call found no method, and the sources hold the library (`lmx_library`, a package of the preparation): it is read
                # into the same root and the walk runs once more; what it does not find then is refused in the same words
                if: result = 16
                    library_settled :size_t 0U
                    library_name :@KernelLmx Names\\arena_bytes_count\\intern(home "lmx_library" 11U)
                    library_at :size_t length(root)
                    result := Tool\\arena_root_folder_name_to_int\\framed(home root sources_folder library_name @library_settled)
                    # a package of the recipe lies on the system's side of the root, before the program's cells: there and counted as theirs it is found,
                    # and the C is the same as with the row written by hand
                    if: result = 0 && length(root) = library_at + 1U && home\\system_end != 0U && home\\system_end < library_at
                        root_cells :@@ (cast: (@@) root\\storage)
                        moved :@ root_cells[library_at]
                        at :size_t library_at
                        while: at > home\\system_end
                            root_cells[at] := root_cells[at - 1U]
                            at := at - 1U
                        root_cells[home\\system_end] := moved
                        home\\system_end := home\\system_end + 1U
                        before := before + 1U
                    if: result = 0
                        result := Tool\\arena_root_made\\compile(home root unchanged @made_read 0)
""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
