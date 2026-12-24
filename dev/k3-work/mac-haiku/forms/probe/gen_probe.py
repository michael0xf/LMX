import sys
# each case: (name, text). A text is an LMX program: its last structure's `run:` method is run by show.
ONE = "one:\n    return: @@\n    pick:\n        return: 0\n"
ONEINT = "one:\n    return: int\n    f:\n        return: 1\n"
FORBIDDEN_IS = ("Forbidden:\n    code :size_t\n    return: int\n    is:\n"
  "        if: code = 9U || code = 10U || code = 13U || code = 32U\n            return: 1\n"
  "        if: code > 127U\n            return: 0\n"
  "        list :@char \"\\\"#'(),;[]{}`!%&*+-/:<=>?\\\\^|~\"\n"
  "        size_t: at := 0U, total := Memory\\text\\measure(list)\n"
  "        while: at < total\n            if: (cast: (size_t) list[at]) = code\n                return: 1\n            at := at + 1U\n"
  "        return: 0\n"
  "main:\n    return: int\n    run:\n        return: Forbidden\\is(35U)\n")


def decl(lit_text):
    return "main:\n    return: int\n    run:\n        list :@char " + lit_text + "\n        return: 0\n"
def blk(head_line):
    return "main:\n    return: int\n    run:\n        " + head_line + "\n            first := 0\n        return: 0\n"
CASES = [
 ("B01_pair", decl('"[]"')),
 ("B02_open_only", decl('"[x"')),
 ("B03_close_only", decl('"x]"')),
 ("B04_braces", decl('"{}"')),
 ("B05_pair_after", decl('"x[]"')),
 ("B06_pair_before", decl('"[]x"')),
 ("H01_depth2_int_block", blk("@(2)int:")),
 ("H02_depth2_at_block", blk("@(2):")),
 ("H03_atat_value_zero", blk("@@:")),
 ("H04_atat_int_value_zero", blk("@@int:")),
 ("H05_depth1_int_value_zero", blk("@int:")),
]
def lit(t):
    return '"' + t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'
out = ['include: "<stddef.h>"', 'include: "<stdio.h>"', '',
 '# forms_probe.lm2 (mac-haiku, 24 December 2026): each text run through the interpreter the way interpreter_bare.lm2 runs it, and the outcome printed;',
 '# printed, not judged: VALUE n, REFUSED words (the rule of the refusal), READ REFUSED (the text is not read), or FLOW f.',
 'FormsProbe:', '    import: @layout', '    show:', '        text :@char', '        return: int', '        run:',
 '            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())',
 '            refused :@P0Document 0',
 '            graph :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text Memory\\text\\measure(text) @refused)',
 '            if: graph = 0',
 '                c.printf("READ REFUSED\\n")',
 '                return: 0',
 '            cells :@@ (cast: (@@) graph\\storage)',
 '            group :@KernelLmx (cast: (@KernelLmx) cells[length(graph) - 1U])',
 '            method :@KernelLmx (cast: (@KernelLmx) ((cast: (@@) group\\storage))[length(group) - 1U])',
 '            graph\\parent := Thread\\item_to_ref_lmx\\graph(Thread\\ref_lmx\\current())',
 '            value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))',
 '            if: value = 0',
 '                return: 0',
 '            rule :@char 0',
 '            flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena group method 0 value @rule 0 0)',
 '            if: flow = Interpreter\\flows\\returned && value\\state = Static\\states\\known',
 '                c.printf("VALUE %lld\\n" (cast: (longlong) value\\magnitude))',
 '            else:',
 '                if: rule != 0',
 '                    c.printf("REFUSED %s\\n" rule)',
 '                else:',
 '                    c.printf("FLOW %d\\n" flow)',
 '            Memory\\address\\free(value)',
 '            return: 0',
 '    start:', '        return: int', '        run:']
for name, text in CASES:
    out.append(f'            c.printf("CASE {name}\\n")')
    out.append(f'            FormsProbe\\show\\run({lit(text)})')
out.append('            return: 0')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print("cases", len(CASES))
