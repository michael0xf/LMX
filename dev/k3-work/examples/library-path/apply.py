#!/usr/bin/env python3
# The first name of a path that no level declares stands for the public name of the connected library, as the head of a bare call does (WALK-NOTES-20261222, section 71):
# `throws: copy(@(slice\throws))`. One method, asked by the call and by the reader of a `throws:` list; a name that nobody has is refused as an undeclared call, so the tool reads
# the library and walks once more. Base: 7098bae00. Usage: apply.py KERNELFOLDER
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / "walk.lm2"
t = open(p, newline="").read()
crlf = "\r\n" in t
if crlf:
    t = t.replace("\r\n", "\n")


def lay(old, new):
    global t
    assert t.count(old) == 1, (old[:90], t.count(old))
    t = t.replace(old, new)


# 1. the one method
lay("""        state_method_slot_whole_to_ref_lmx:
""", """        state_library_face_to_ref_lmx:
            state :@WalkState
            place :@KernelLmx
            name :@KernelLmx
            return: @KernelLmx
            # THE LIBRARY'S FACE: the level of the constants of the connected library where it declares `name`, else 0; the package is found as the dot finds it, by the Builder, from the place that asks
            faced:
                arena :@KernelArena state\\arena
                kept_named :int state\\named
                face :@KernelLmx Builder\\arena_package_to_ref_lmx\\reached(arena place Names\\arena_bytes_count\\intern(arena "lmx_library" 11U))
                if: face != 0
                    face := Walk\\state_holder_name_to_ref_lmx\\level(state face Names\\arena_bytes_count\\intern(arena "fun" 3U))
                if: face != 0
                    face := Walk\\state_holder_name_to_ref_lmx\\level(state face Names\\arena_bytes_count\\intern(arena "const" 5U))
                if: face != 0
                    face_cell :@@ 0
                    if: Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state face name @face_cell) = 0
                        face := 0
                state\\named := kept_named
                return: face
        ---
        state_method_slot_whole_to_ref_lmx:
""")

# 2. the call asks it
lay("""                    face_named :int state\\named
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
""", """                    face_from :@KernelLmx state\\method
                    if: state\\origin != 0
                        face_from := state\\origin
                    if: face_from = 0
                        face_from := group
                    face :@KernelLmx Walk\\state_library_face_to_ref_lmx\\faced(state face_from name)
                    if: face != 0
                        group := face
""")

# 3. the reader of a list asks it for the first name of a path
lay("""                target :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_slot\\lookup(arena steps))
                state\\method := kept_method
                state\\origin := kept_origin
                at :size_t 1U
""", """                target :@KernelLmx Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_slot\\lookup(arena steps))
                state\\method := kept_method
                state\\origin := kept_origin
                # a first name that no level declares stands for the public name of the connected library, as the head of a bare call does
                if: target = 0 && count > 1U
                    public_name :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                    face :@KernelLmx Walk\\state_library_face_to_ref_lmx\\faced(state method public_name)
                    if: face != 0
                        face_cell :@@ 0
                        kept_named :int state\\named
                        target := Walk\\state_holder_name_cell_to_ref_lmx\\aimed(state face public_name @face_cell)
                        state\\named := kept_named
                    if: face = 0
                        # no level and no library has the name: the words of an undeclared call, so that the tool reads the library and walks once more
                        state\\wanted := public_name
                        if: state\\form = 0
                            state\\form_group := method
                            state\\form_slot := 0
                            Walk\\state_form_to_int\\note(state "call_method" "A call of a method reached through a path is not written yet.")
                        return: 0
                at :size_t 1U
""")
# 4. the words of such a name are "no method of this name" (slot 0: it was looked for already), so that the tool reads the library
lay("""                top_level :@KernelLmx group
                while: top_level\\parent != 0
                    top_level := top_level\\parent
                if: Walk\\arena_level_name_slot_to_int\\declared_else(arena top_level name state\\form_slot) != 0
""", """                if: state\\form_slot = 0
                    return: "The program has no method of this name."
                top_level :@KernelLmx group
                while: top_level\\parent != 0
                    top_level := top_level\\parent
                if: Walk\\arena_level_name_slot_to_int\\declared_else(arena top_level name state\\form_slot) != 0
""")

if crlf:
    t = t.replace("\n", "\r\n")
open(p, "w", newline="").write(t)
