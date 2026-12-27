#!/usr/bin/env python3
# The interpreter road of programs: each program's top unit named becomes `main:`, the text goes to Interpreter\...\run, and one program's outcome is printed
#   probe.py OUT.lm2 TOP PROGRAM [TOP PROGRAM ...]
import sys


def escape(text):
    return text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')


def program(path, top):
    out = []
    for line in open(path, encoding='utf-8').read().split('\n'):
        if line.strip().startswith('include:'):
            continue
        out.append('main:' if line == top + ':' else line)
    return '\n'.join(out)


cases = list(zip(sys.argv[2::2], sys.argv[3::2]))
body = ''.join('        sys.platform\\text_code\\line("case" %d)\n        ProbeInterp\\text_to_int\\said("%s")\n' % (i, escape(program(path, top))) for i, (top, path) in enumerate(cases))
text = '''include: "<stddef.h>"

ProbeInterp:
    import: @layout
    return: int
    run:
''' + body + '''        return: 0
    text_to_int:
        text :@char
        return: int
        said:
            own :@KernelArena Arena\\chunk_size\\create(4096U)
            if: own = 0 || Types\\arena_to_int\\start(own) != 0
                return: 1
            document :@P0Document Reader\\arena_source_count\\read(own text Memory\\text\\measure(text))
            if: document = 0 || document\\code != 0
                Platform\\text\\line("the reader refuses it")
                if: document != 0 && document\\message != 0
                    Platform\\text\\line(document\\message)
                return: 1
            if: Builder\\arena_root\\graph(own document\\root) != 0
                Platform\\text\\line("the builder refuses it")
                return: 1
            group :@KernelLmx ProbeInterp\\arena_structure_word_to_ref_lmx\\named(own document\\root "main")
            method :@KernelLmx 0
            if: group != 0
                method := ProbeInterp\\arena_structure_word_to_ref_lmx\\named(own group "run")
            result :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            if: method = 0 || result = 0
                Platform\\text\\line("no main\\\\run")
                return: 1
            said :@char 0
            flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(own group method 0 result @said)
            Platform\\text_code\\line("flow" flow)
            if: flow = Interpreter\\flows\\returned
                Platform\\text_code\\line("value" (cast: (int) result\\magnitude))
            if: said != 0
                Platform\\text\\line(said)
            return: 0
    ---
    arena_structure_word_to_ref_lmx:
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
                    return: (cast: (@KernelLmx) (cells + at)@)
                at := at + 1U
            return: 0
end: ProbeInterp
'''
open(sys.argv[1], 'w', encoding='utf-8', newline='').write(text)
