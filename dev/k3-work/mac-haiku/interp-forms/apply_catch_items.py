#!/usr/bin/env python3
"""Items 6 and 7 of opus's findings (dev/k3-work/opus/FINDS-RULES-20261226.md; cloud-fable-3 TO-OPUS.md, 26 December 2026),
on kernel 222 (80b4601155). Independent of the form 1 patch (different hunks).

7. The implicit failure `interpreter` (LMX_semantics :1849, :1852): one place raises it, `state_failure_to_int\\raised(state rule)`,
   called from the twenty refusals `a dereference of a null pointer` (reads and writes alike) and from the integer division or
   remainder by the integer zero (`an operation with no value` before). The words of the rule travel with the failure
   (state\\failure_rule). A failure that no catch takes ends the method that was started with those words, as before; the
   index failures keep their own (0 words). A catch of `interpreter:` takes the failure as before.
6. The places of a catch (LMX_semantics :1834, :1859): a group declared in the catch's DATA (`int: code extra`) counts its
   members in their order, as an ordinary call counts a group's inputs. Both roads: the interpreter's catch filling and the
   translator's place of a catch (Walk state_container_number_to_ref_ref).

Usage (from the repository root):  python3 -B dev/k3-work/mac-haiku/interp-forms/apply_catch_items.py KERNEL_KERNEL_DIR
KERNEL_KERNEL_DIR is the kernel/ folder of a scratch copy (never the shared tree). Each anchor must match the stated count.
"""
import pathlib
import sys

kernel = pathlib.Path(sys.argv[1])
layout_path = kernel / "layout.lm2"
interp_path = kernel / "interpreter.lm2"
walk_path = kernel / "walk.lm2"
layout = layout_path.read_text(encoding="utf-8")
interp = interp_path.read_text(encoding="utf-8")
walk = walk_path.read_text(encoding="utf-8")


def expect(text, anchor, count, label):
    found = text.count(anchor)
    if found != count:
        sys.exit(f"{label}: anchor found {found} times; expected {count}")


# ---- the state field (layout.lm2): the words of the rule that raised the implicit failure
expect(layout, "            thrown :@KernelLmx\n", 1, "thrown field")
layout = layout.replace(
    "            thrown :@KernelLmx\n",
    "            thrown :@KernelLmx\n"
    "            # the words of the rule that raised the implicit failure `interpreter`, 0 where none did: a failure that no catch takes ends with them (LMX_semantics :1852)\n"
    "            failure_rule :@char\n")

# ---- the one place that raises it: state_failure_to_int\raised takes the rule's words
expect(interp, "        state_failure_to_int:\n            state :@InterpreterState\n            return: int\n", 1, "raiser signature")
interp = interp.replace(
    "        state_failure_to_int:\n            state :@InterpreterState\n            return: int\n",
    "        state_failure_to_int:\n            state :@InterpreterState\n            rule :@char\n            return: int\n")
expect(interp, "                state\\thrown := named\n                return: Interpreter\\flows\\thrown\n", 1, "raiser body")
interp = interp.replace(
    "                state\\thrown := named\n                return: Interpreter\\flows\\thrown\n",
    "                state\\thrown := named\n                state\\failure_rule := rule\n                return: Interpreter\\flows\\thrown\n")

# the existing calls (the index and length failures) keep their own words: none
OLD_CALL = "Interpreter\\state_failure_to_int\\raised(state)"
expect(interp, OLD_CALL, 7, "existing raised calls")
interp = interp.replace(OLD_CALL, "Interpreter\\state_failure_to_int\\raised(state (cast: (@char) 0))")

# the twenty null refusals of the path walks become the raise, with their words
NULL_OLD = 'Interpreter\\state_rule_to_int\\refuse(state "a dereference of a null pointer")'
expect(interp, NULL_OLD, 20, "null dereference refusals")
interp = interp.replace(NULL_OLD, 'Interpreter\\state_failure_to_int\\raised(state "a dereference of a null pointer")')

# an integer division or remainder by the integer zero: the raise (before the refusal without a value)
DIV_OLD = ("                        if: kept = 0\n"
           "                            return: Interpreter\\state_rule_to_int\\refuse(state \"an operation with no value\")\n")
DIV_NEW = ("                        # an integer division or remainder by the integer zero is an operation error in a correct graph: the implicit failure `interpreter` (LMX_semantics :1852)\n"
           "                        if: (Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\divide || Static\\arena_name_to_int\\operator(arena sign\\name) = Static\\operators\\remainder) && right != 0 && right\\floating = 0 && right\\magnitude = 0ULL\n"
           "                            return: Interpreter\\state_failure_to_int\\raised(state \"an operation with no value\")\n"
           + DIV_OLD)
expect(interp, DIV_OLD, 1, "division refusal")
interp = interp.replace(DIV_OLD, DIV_NEW)

# the root: a failure that no catch takes ends the started method with the words of its rule (the implicit failure only)
ROOT_OLD = ('                            flow := Interpreter\\state_rule_to_int\\refuse(state "a failure that no caller handles left the method that was started")\n')
ROOT_NEW = ("                            # the implicit failure keeps the words of the rule that raised it, as a run without a catch had them (LMX_semantics :1852)\n"
            "                            named_failure :@KernelLmx Names\\arena_bytes_count\\intern(state\\arena \"interpreter\" 11U)\n"
            "                            if: state\\thrown = named_failure && state\\failure_rule != 0\n"
            "                                flow := Interpreter\\state_rule_to_int\\refuse(state state\\failure_rule)\n"
            "                            else:\n"
            "                                flow := Interpreter\\state_rule_to_int\\refuse(state \"a failure that no caller handles left the method that was started\")\n")
expect(interp, ROOT_OLD, 1, "root refusal")
interp = interp.replace(ROOT_OLD, ROOT_NEW)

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

layout_path.write_text(layout, encoding="utf-8")
interp_path.write_text(interp, encoding="utf-8")
walk_path.write_text(walk, encoding="utf-8")
print("applied items 6 and 7 to", kernel)
