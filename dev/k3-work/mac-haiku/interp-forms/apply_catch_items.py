#!/usr/bin/env python3
"""Items 6 and 7 of opus's findings (dev/k3-work/opus/FINDS-RULES-20261226.md; cloud-fable-3 TO-OPUS.md, 26 December 2026),
on kernel 222 (80b4601155). Independent of the form 1 patch (different hunks).

7. The implicit failure `interpreter` (LMX_semantics :1849, :1852): the eight refusals `a dereference of a null pointer` of the
   path walks become the failure that an index past the end already raises; an integer division or remainder by the integer
   zero, which the folder has no value for, raises it too (the refusal `an operation with no value` is kept for the rest).
6. The places of a catch (LMX_semantics :1834, :1859): a group declared in the catch's DATA (`int: code extra`) counts its
   members in their order, as an ordinary call counts a group's inputs. Both roads: the interpreter's catch filling and the
   translator's place of a catch (Walk state_container_number_to_ref_ref).

Usage (from the repository root):  python3 -B dev/k3-work/mac-haiku/interp-forms/apply_catch_items.py KERNEL_KERNEL_DIR
KERNEL_KERNEL_DIR is the kernel/ folder of a scratch copy (never the shared tree). Each anchor must match the stated count.
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])
interp_path = kernel / "interpreter.lm2"
walk_path = kernel / "walk.lm2"
interp = interp_path.read_text(encoding="utf-8")
walk = walk_path.read_text(encoding="utf-8")


def expect(text, anchor, count, label):
    found = text.count(anchor)
    if found != count:
        sys.exit(f"{label}: anchor found {found} times; expected {count}")


# ---- 7a: the path walks' null refusals become the implicit failure (the eight sites)
NULL_OLD = 'Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")'
NULL_NEW = "Interpreter\\state_failure_to_int\\raised(state)"
expect(interp, NULL_OLD, 8, "null dereference refusals")
interp = interp.replace(NULL_OLD, NULL_NEW)

# ---- 7b: an integer division or remainder by the integer zero: the implicit failure (before the refusal without a value)
DIV_OLD = ("                        if: kept = 0\n"
           "                            return: Interpreter\\state_rule_to_int\\refuse(state \"an operation with no value\")\n")
DIV_NEW = ("                        # an integer division or remainder by the integer zero is an operation error in a correct graph: the implicit failure `interpreter` (LMX_semantics :1852)\n"
           "                        if: (Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\divide || Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\remainder) && right != 0 && right\\floating = 0 && right\\magnitude = 0ULL\n"
           "                            return: Interpreter\\state_failure_to_int\\raised(state)\n"
           + DIV_OLD)
expect(interp, DIV_OLD, 1, "division refusal")
interp = interp.replace(DIV_OLD, DIV_NEW)

# ---- 6a: the interpreter's catch filling walks the places in order, a group's members among them
SEG_START_MARK = "            # the values of the failure in the places that the DATA of its catch declares, in their order"
SEG_END_MARK = "        state_structure_name_to_int:\n"
expect(interp, SEG_START_MARK, 1, "filled comment")
expect(interp, SEG_END_MARK, 1, "state_structure_name_to_int")
HEAD_OLD = ("                number :size_t 0U\n"
            "                at :size_t 0U\n"
            "                while: at < length(container)\n"
            "                    field :int Printer\\arena_place\\field(arena cells + at)\n"
            "                    if: field = Printer\\field\\declaration || field = Printer\\field\\record\n"
            "                        name :@KernelLmx 0\n")
HEAD_NEW = ("                number :size_t 0U\n"
            "                # the places of the container in their order, a group's members among them (LMX_semantics :1834, :1859); the helper gives the cell of place `at`, 0 after the last\n"
            "                at :size_t 0U\n"
            "                cell :@@ Interpreter\\state_container_place_to_ref_cell\\of(state container at)\n"
            "                while: cell != 0\n"
            "                    field :int Printer\\arena_place\\field(arena cell)\n"
            "                    if: field = Printer\\field\\declaration || field = Printer\\field\\record\n"
            "                        name :@KernelLmx 0\n")
LOOP_END_OLD = ("                        number := number + 1U\n"
                "                    at := at + 1U\n"
                "                if: number < state\\payload_count\n")
LOOP_END_NEW = ("                        number := number + 1U\n"
                "                    at := at + 1U\n"
                "                    cell := Interpreter\\state_container_place_to_ref_cell\\of(state container at)\n"
                "                if: number < state\\payload_count\n")
seg_start = interp.index(SEG_START_MARK)
seg_end = interp.index(SEG_END_MARK, seg_start)
segment = interp[seg_start:seg_end]
expect(segment, HEAD_OLD, 1, "filled head")
segment = segment.replace(HEAD_OLD, HEAD_NEW)
expect(segment, LOOP_END_OLD, 1, "filled loop end")
segment = segment.replace(LOOP_END_OLD, LOOP_END_NEW)
segment = segment.replace("cells + at", "cell")
interp = interp[:seg_start] + segment + interp[seg_end:]

# the helper: the cell of the place number `at` (from 0) in a catch container, a group's members in its place
HELPER = ("        # the cell of the place number `at` (from 0) in the DATA of a catch container: its declarations and records, a group's members in the group's place (LMX_semantics :1834, :1859); 0 after the last\n"
          "        state_container_place_to_ref_cell:\n"
          "            state :@InterpreterState\n"
          "            container :@KernelLmx\n"
          "            at :size_t\n"
          "            return: @@\n"
          "            of:\n"
          "                arena :@KernelArena state\\arena\n"
          "                cells :@@ (cast: (@@) container\\storage)\n"
          "                met :size_t 0U\n"
          "                index :size_t 0U\n"
          "                while: index < length(container)\n"
          "                    field :int Printer\\arena_place\\field(arena cells + index)\n"
          "                    if: field = Printer\\field\\group\n"
          "                        members :@KernelLmx (cast: (@KernelLmx) (cells + index)@)\n"
          "                        inside :@@ (cast: (@@) members\\storage)\n"
          "                        within :size_t 0U\n"
          "                        while: within < length(members)\n"
          "                            inner_field :int Printer\\arena_place\\field(arena inside + within)\n"
          "                            if: inner_field = Printer\\field\\declaration || inner_field = Printer\\field\\record\n"
          "                                if: met = at\n"
          "                                    return: inside + within\n"
          "                                met := met + 1U\n"
          "                            within := within + 1U\n"
          "                    if: field = Printer\\field\\declaration || field = Printer\\field\\record\n"
          "                        if: met = at\n"
          "                            return: cells + index\n"
          "                        met := met + 1U\n"
          "                    index := index + 1U\n"
          "                return: 0\n"
          "        ---\n")
interp = interp.replace(SEG_END_MARK, HELPER + SEG_END_MARK, 1)

# ---- 6b: the translator's place of a catch counts a group's members too
WALK_OLD = ("                while: at < length(container)\n"
            "                    field :int Printer\\arena_place\\field(arena cells + at)\n"
            "                    if: field = Printer\\field\\declaration || field = Printer\\field\\record\n"
            "                        if: met = number\n")
WALK_NEW = ("                while: at < length(container)\n"
            "                    field :int Printer\\arena_place\\field(arena cells + at)\n"
            "                    if: field = Printer\\field\\group\n"
            "                        # a group's members are places of the catch, in their order, as an ordinary call counts a group's inputs (LMX_semantics :1834, :1859)\n"
            "                        members :@KernelLmx (cast: (@KernelLmx) (cells + at)@)\n"
            "                        inside :@@ (cast: (@@) members\\storage)\n"
            "                        within :size_t 0U\n"
            "                        while: within < length(members)\n"
            "                            inner_field :int Printer\\arena_place\\field(arena inside + within)\n"
            "                            if: inner_field = Printer\\field\\declaration || inner_field = Printer\\field\\record\n"
            "                                if: met = number\n"
            "                                    named :@KernelLmx Names\\arena_slot\\lookup(arena inside + within)\n"
            "                                    if: inner_field = Printer\\field\\declaration\n"
            "                                        Builder\\arena_place_declared_to_ref_lmx\\head(arena inside + within @named)\n"
            "                                    name@ := named\n"
            "                                    kept_found :@KernelLmx state\\found\n"
            "                                    if: Walk\\state_slot_to_int\\kept(state inside + within) = 1\n"
            "                                        type@ := state\\found\n"
            "                                    state\\found := kept_found\n"
            "                                    return: inside + within\n"
            "                                met := met + 1U\n"
            "                            within := within + 1U\n"
            "                    if: field = Printer\\field\\declaration || field = Printer\\field\\record\n"
            "                        if: met = number\n")
expect(walk, WALK_OLD, 1, "translator catch place loop")
walk = walk.replace(WALK_OLD, WALK_NEW)

interp_path.write_text(interp, encoding="utf-8")
walk_path.write_text(walk, encoding="utf-8")
print("applied items 6 and 7 to", kernel)
