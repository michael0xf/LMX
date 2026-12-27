#!/usr/bin/env python3
# Writes printf_forms.lm2: the printf family with any shape, run by the compiled code and by the machine code of sys.translate (the harness after
# dev/k3-work/helper/sljit-decimal). usage: python3 -I gen_printf_forms.py OUT
import sys, pathlib

check = r'''n :int 0
n := c.printf("%s %d\n" "x" 42)
if: n != 5
    return: 1
c.printf("%ld|%lld|%zu|%f|%p|%5s|%c|%%|\n" 7L 8LL 9U 1.5 (cast: (@) 0) "ab" 'z')
c.printf("%*d|%-*.*f|%x|%+05d|\n" 6 42 -8 2 3.14159 255U 42)
b :@char (cast: (@char) c.malloc(32U))
m :int c.snprintf(b 3U "hello %d" 5)
c.printf("%d %s\n" m b)
n := c.sprintf(b "%d-%d" 1 2)
c.printf("%s %d\n" b n)
if: m != 7 || n != 3
    return: 2
return: 0'''.split("\n")

group = ["PrintfForms:", "    check:", "        return: int", "        run:"] + ["            " + x for x in check]
# the root code of the translated text runs the checks, so that the machine code really runs them
source = 'include: "<stdio.h>"\ninclude: "<stdlib.h>"\n' + "\n".join(group) + "\nPrintfForms\\check\\run()\n"
quoted = source.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")

doors = '''    doors:
        return: int
        # NEVER RUN: the declarations of the printf family (an Array `[]lmx` last: the actual before it is a printf format)
        declared:
            dfmt :@char (cast: (@char) "%s")
            dargs :[]lmx
            dbuf :@char 0
            dsize :size_t 1U
            c.printf(dfmt dargs)
            c.sprintf(dbuf dfmt dargs)
            c.snprintf(dbuf dsize dfmt dargs)
            return: 0'''

text = '''include: "<stdio.h>"
include: "<stdlib.h>"
include: "<time.h>"
''' + "\n".join(group) + '''
    ---
''' + doors + '''
PrintfTime:
    import: @layout
    ShapeEntry:
        thread :@
        own :@
        return: int
    Entry :: @ShapeEntry
    kept_code :@ 0
    kept_graph :@ 0
    return: int
    judged:
        again :@Entry PrintfTime\\kept_code
        answered :int again((cast: (@) Thread\\ref_lmx\\current()), PrintfTime\\kept_graph)
        if: answered != 0
            c.printf("SLJIT-OTHER %d\\n" answered)
            return: 7
        c.printf("SLJIT-SAME\\n")
        return: 0
    run:
        if: PrintfTime\\kept_code != 0
            return: PrintfTime\\judged()
        if: @(PrintfForms\\doors\\declared) = 0
            return: 9
        c_answer :int PrintfForms\\check\\run()
        if: c_answer != 0
            c.printf("C-OTHER %d\\n" c_answer)
            return: 8
        c.fflush(c.stdout)
        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
        source :@char "''' + quoted + '''"
        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
        made :@KernelLmx sys.translate(graph)
        if: made = 0
            return: 3
        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)
        if: length(answer\\errors) != 0U
            items :@@ (cast: (@@) answer\\errors\\storage)
            refusal :@KernelLmx (cast: (@KernelLmx) items[0])
            said :@SysDiagnosticFields (cast: (@SysDiagnosticFields) refusal\\storage)
            why :@char Tool\\word\\text(said\\rule)
            c.printf("SLJIT-REFUSED %s\\n" why)
            return: 4
        if: answer\\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)
        if: lowered = 0
            return: 5
        fault :int 0
        code :@ SljitUnit\\compile\\made(lowered, "R0\\\\R0\\\\R0", @fault)
        if: code = 0 || fault != 0
            c.printf("SLJIT-NOCODE %d\\n" fault)
            return: 6
        PrintfTime\\kept_graph := (cast: (@) graph)
        PrintfTime\\kept_code := code
        outcome :int PrintfTime\\judged()
        c.fflush(c.stdout)
        return: outcome
'''
pathlib.Path(sys.argv[1]).write_text(text, encoding="utf-8", newline="\n")
print("wrote", sys.argv[1])
