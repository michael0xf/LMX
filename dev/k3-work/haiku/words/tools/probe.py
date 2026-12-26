# probe.py (haiku, 25 December 2026): one LMX program that carries each program text of a batch as an ordinary string (C99 escapes:
# \\ for a backslash, \" for a quote, \n for a line break) and runs its main\run by the interpreter, as interpreter_check.lm2 does for
# its texts. The group lookup is the one of interpreter_check.lm2 (copied). For each case it prints the case, then one of:
#   returned N | returned negative N | refused: <the words of the refusal> | ended | flow N | reader refused | builder refused | no run
# Usage: python -I -B probe.py BATCHDIR OUTFILE
import io
import sys

HELPER = """    arena_structure_word_to_ref_lmx:
        arena :@KernelArena
        structure :@KernelLmx
        word :@char
        return: @KernelLmx
        named:
            cells :@@ (cast: (@@) structure\\storage)
            at :size_t 0U
            while: at < length(structure)
                name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                if: name != 0 && Printer\\arena_name_word\\equals(arena name word) != 0
                    return: (cast: (@KernelLmx) cells[at])
                at := at + 1U
            return: 0
"""

PROBE_GROUP = """Probe:
    import: @layout
    return: int
""" + HELPER + """    text_value:
        text :@char
        return: int
        program:
            own :@KernelArena Arena\\chunk_size\\create(4096U)
            if: own = 0 || Types\\arena_to_int\\start(own) != 0
                Platform\\text\\line("no arena")
                return: 1
            document :@P0Document Reader\\arena_source_count\\read(own text Memory\\text\\measure(text))
            if: document = 0 || document\\code != 0
                Platform\\text\\line("reader refused")
                return: 1
            if: Builder\\arena_root\\graph(own document\\root) != 0
                Platform\\text\\line("builder refused")
                return: 1
            group :@KernelLmx Probe\\arena_structure_word_to_ref_lmx\\named(own document\\root "Main")
            method :@KernelLmx 0
            if: group != 0
                method := Probe\\arena_structure_word_to_ref_lmx\\named(own group "run")
            result :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            if: method = 0 || result = 0
                Platform\\text\\line("no run")
                return: 1
            said :@char 0
            flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(own group method 0 result @said)
            if: flow = Interpreter\\flows\\returned
                if: result\\negative != 0
                    Platform\\text\\line("returned negative")
                Platform\\text_code\\line("returned" (cast: (int) result\\magnitude))
            if: flow = Interpreter\\flows\\refused && said != 0
                Platform\\text\\line("refused:")
                Platform\\text\\line(said)
            if: flow = Interpreter\\flows\\ended
                Platform\\text\\line("ended")
            if: flow != Interpreter\\flows\\returned && flow != Interpreter\\flows\\refused && flow != Interpreter\\flows\\ended
                Platform\\text_code\\line("flow" flow)
            Memory\\address\\free(result)
            Document\\document\\close(document)
            return: 0
"""


def lmx_string(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def main(argv):
    batch, out = argv[1], argv[2]
    cases = []
    with io.open(batch + "/index.tsv", encoding="utf-8") as h:
        next(h)
        for line in h:
            cases.append(line.split("\t")[0])
    body = ["ProbeMain:", "    import: @layout", "    return: int", "    run:"]
    for case in cases:
        with io.open(batch + "/programs/" + case + ".lm2", encoding="utf-8", newline="") as h:
            text = h.read()
        body.append('        Platform\\text\\line("case ' + case + '")')
        body.append("        Probe\\text_value\\program(" + lmx_string(text) + ")")
    body.append("        return: 0")
    with io.open(out, "w", encoding="utf-8", newline="\n") as h:
        h.write("\n".join(body) + "\n" + PROBE_GROUP)
    print("probe cases:", len(cases), "file:", out)


if __name__ == "__main__":
    main(sys.argv)
