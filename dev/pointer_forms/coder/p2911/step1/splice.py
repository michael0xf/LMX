"""coder, 5 Dec 2026. Scratch: splice the registry unit (step 1 of the L1-to-L2 transition) into the emit module
of the s5 line -- the new functions after lm_compiler_emit_machine_module, the two command-line gates, the header
cell and the registry branch of lm_compiler_translate_mode. Every anchor must stand exactly once; nothing is
written when one does not. The file keeps its bytes and its line ends.

    python splice.py            # writes the module from the parts beside this script
    python splice.py --revert   # restores the module from HEAD (git show HEAD:path)
"""
import io
import os
import subprocess
import sys

ROOT = r"C:\Nyasha_Planet\LMX"
MODULE_REL = "dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2"
MODULE = os.path.join(ROOT, MODULE_REL)
HERE = os.path.dirname(os.path.abspath(__file__))
NL = "\n"


def read(path):
    with io.open(path, encoding="utf-8", newline="") as handle:
        return handle.read()


def write(path, text):
    with io.open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def once(text, anchor, what):
    count = text.count(anchor)
    if count != 1:
        raise SystemExit("STOP: the anchor %s stands %d times, not once" % (what, count))


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--revert":
        original = subprocess.run(["git", "-C", ROOT, "show", "HEAD:" + MODULE_REL], capture_output=True, check=True).stdout
        with io.open(MODULE, "wb") as handle:
            handle.write(original)
        print("reverted from HEAD")
        return 0
    if "\r\n" in read(MODULE):
        raise SystemExit("STOP: the module holds CRLF; the splice keeps LF only")
    block = read(os.path.join(HERE, "blk_a.lm2")) + read(os.path.join(HERE, "blk_b.lm2"))
    text = read(MODULE)
    if "lm_compiler_registry_unit" in text:
        raise SystemExit("STOP: the module already holds the registry unit (revert first)")

    # 1. the new functions after the machine module's emitter
    anchor = "end: lm_compiler_emit_machine_module" + NL
    once(text, anchor, "of the emitter's end")
    text = text.replace(anchor, anchor + block)

    # 2. the two command-line gates yield to a registry unit
    gate1_old = "    if: library_flag_cell[0] != 0 && machine_n_cell[0] = 0 && lm_compiler_construct_name_ok(construct_name_cell[0]) = 0" + NL
    gate1_new = (
        "    # Step 1 of the L1-to-L2 transition: a registry unit -- --library --header FILE with no --machine and no" + NL
        + "    # --construct -- takes neither a construction nor a machine function; the two gates below yield to it." + NL
        + "    if: library_flag_cell[0] != 0 && machine_n_cell[0] = 0 && lm_compiler_construct_name_ok(construct_name_cell[0]) = 0 && lm_compiler_registry_unit() = 0" + NL
    )
    once(text, gate1_old, "of the first command-line gate")
    text = text.replace(gate1_old, gate1_new)
    gate2_old = "    if: header_path_cell[0] != 0 && machine_n_cell[0] = 0" + NL + "        c.fputs(\"l2trans error: --header FILE is a machine module"
    gate2_new = "    if: header_path_cell[0] != 0 && machine_n_cell[0] = 0 && lm_compiler_registry_unit() = 0" + NL + "        c.fputs(\"l2trans error: --header FILE is a machine module"
    once(text, gate2_old, "of the second command-line gate")
    text = text.replace(gate2_old, gate2_new)

    # 3. the header cell of lm_compiler_translate_mode
    cells_old = (
        "    int@: os_mask_cell (cast: (int@) (@ c.l2_os_mask))" + NL
        + "    int@: os_select_cell (cast: (int@) (@ c.l2_os_select))" + NL
        + "    c.LmP0Document@: document 0" + NL
    )
    cells_new = (
        "    int@: os_mask_cell (cast: (int@) (@ c.l2_os_mask))" + NL
        + "    int@: os_select_cell (cast: (int@) (@ c.l2_os_select))" + NL
        + "    const: (char@@: header_path_cell (cast: (const: char@@) (@ c.l2_header_path)))" + NL
        + "    int: outside 0" + NL
        + "    c.LmP0Document@: document 0" + NL
    )
    once(text, cells_old, "of the cells of lm_compiler_translate_mode")
    text = text.replace(cells_old, cells_new)

    # 4. the registry branch before the primitive-profile projection
    cleanup = (
        "        c.lm_compiler_ns_procs_free()" + NL
        + "        c.lm_compiler_ns_def_free()" + NL
        + "        c.lm_compiler_bound_free()" + NL
        + "        lm_compiler_emit_doc_destroy((cast: (c.LmP0Document@) (document)))" + NL
        + "        tok_cell[0] := 0" + NL
    )
    branch = (
        "    # Step 1 of the L1-to-L2 transition: a registry unit stops here, where its source tables stand -- its header" + NL
        + "    # twin is written from its own text and tables (lm_compiler_emit_registry_unit); no program body is analysed." + NL
        + "    # A prelude receiver at the root of any other unit is refused before anything of that unit is translated." + NL
        + "    if: lm_compiler_registry_unit() != 0" + NL
        + "        status := lm_compiler_emit_registry_unit(in_path, header_path_cell[0], root)" + NL
        + cleanup
        + "        return: (cast: (int) (status))" + NL
        + "    ---" + NL
        + "    if: lm_compiler_registry_unit() = 0 && lm_compiler_registry_root(5, 0, in_path, root, \"\", 0U, \"\", @ outside) = 0 && outside != 0" + NL
        + "        status := (cast: (int) (c.lm_compiler_error(in_path, root, \"a prelude receiver prints into a unit's header: it stands in a registry unit\")))" + NL
        + cleanup
        + "        return: (cast: (int) (status))" + NL
        + "    ---" + NL
    )
    profile_old = "    if: primitive_profile != 0" + NL + "        status := lm_compiler_emit_primitive_profile(in_path, out_path, root)" + NL
    once(text, profile_old, "of the primitive-profile branch")
    text = text.replace(profile_old, branch + profile_old)

    write(MODULE, text)
    print("spliced: the registry unit into", MODULE_REL)
    print("lines of the module:", text.count(NL))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
