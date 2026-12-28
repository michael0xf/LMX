#!/usr/bin/env python3
# For 231 (the second old layer of the draft of docs/runtime_server/sljit; found by helper, 28 December): since 26 December (80b460115) the kernel records an Array
# of instances `[N]Model` with the Model and no pointer level (arrays.lm2, structure_instances_axes_count_to_ref_lmx); its storage holds their addresses. The
# emitter's row maker still asked for `[N]@Model` and refused every such Array (status -10), and built its copies the old way.
# usage: python3 -I apply_instances.py TREE   (over 230, with any of the other scripts of 231 and 232)
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/tests/sljit_emit.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")


def once(old, new, count=1):
    global text
    assert text.count(old) == count, (text.count(old), count, old)
    text = text.replace(old, new)


once("""# TYPE [N]Model describes a value. Arrays\\structure_instances... stores
# [N]@Model behind the header. A slot carries that header, never Model bytes.
""", """# TYPE [N]Model describes a value: the record of an Array of instances names the
# Model with no pointer level, and its storage holds the addresses of the
# instances (Arrays\\structure_instances...). A slot carries the header, never
# Model bytes.
""")
once("""            physical :@KernelLmx element
            if: Walk\\arena_type_to_int\\structure(arena element) != 0
                physical := Types\\arena_item\\pointer(arena element)
                if: physical = 0
                    return: 0
""", """            instances :int Walk\\arena_type_to_int\\structure(arena element)
""")
once("""                if: meta\\family != Types\\arena_to_ref_lmx\\characters(arena) || (meta\\target)@ != physical
""", """                if: meta\\family != Types\\arena_to_ref_lmx\\characters(arena) || (meta\\target)@ != element
""")
once("""            if: physical = element
""", """            if: instances = 0
""")
once("""            made :@KernelLmx Arrays\\structure_levels_axes_count_to_ref_lmx\\array(model 1U axes count)
""", """            made :@KernelLmx Arrays\\structure_levels_axes_count_to_ref_lmx\\array(model 0U axes count)
""")
assert "physical" not in text[text.index("\nSljitArrays:\n"):text.index("\nSljitArrays:\n") + 12000]

path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied instances")
