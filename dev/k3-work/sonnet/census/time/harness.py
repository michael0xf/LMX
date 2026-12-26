# harness.py PROGRAM.lm2 MODULE OUT: the program compiled statically and, the same text translated while it runs, compiled by SLJIT; the times of each part and of
# K calls of its entry both ways (the entry is MODULE\run, a method of the module that takes nothing)
import sys, re, pathlib
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").replace("\r\n", "\n"); module = sys.argv[2]
lines = [l for l in src.split("\n") if not re.match(r"^[A-Za-z_]\w*(\\\w+)*\(.*\)\s*$", l)]
program = "\n".join(l for l in lines if not l.startswith("#")).strip("\n")
includes = [l for l in program.split("\n") if l.startswith("include:")]
body = "\n".join(l for l in program.split("\n") if not l.startswith("include:")).strip("\n")
text = body + "\n" + module + "\\run()\n"
quoted = text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
harness = '''include: "<stddef.h>"
include: "<stdio.h>"
include: "<time.h>"
%s

%s

SljitTime:
    import: @layout
    # an entry that reads the program's own data takes the graph as a hidden formal (lm0_graph); one that does not leaves the register unread
    ShapeEntry:
        own :@
        return: int
    Entry :: @ShapeEntry
    return: int
    run:
        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
        if: arena = 0
            return: 1
        source :@char "%s"
        t0 :long c.clock()
        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
        made :@KernelLmx sys.translate(graph)
        if: made = 0
            return: 3
        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)
        if: length(answer\\errors) != 0U || answer\\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\\l1)
        if: lowered = 0
            return: 5
        t1 :long c.clock()
        fault :int 0
        code :@ SljitUnit\\compile\\made(lowered, "%s\\\\%s\\\\run", @fault)
        t2 :long c.clock()
        if: code = 0 || fault != 0
            return: 6
        f :@Entry code
        first :int f((cast: (@) graph))
        if: first != %s\\run()
            return: 7
        k :int 0
        sum :int 0
        t3 :long c.clock()
        while: k < 200000
            sum := sum + f((cast: (@) graph))
            k := k + 1
        t4 :long c.clock()
        k := 0
        while: k < 200000
            sum := sum + %s\\run()
            k := k + 1
        t5 :long c.clock()
        c.printf("translate_ms %%ld sljit_build_ms %%.3f sljit_run_us %%.4f c_run_us %%.4f first %%d sum %%d\\n" (t1 - t0) / 1000L (cast: (double) (t2 - t1)) / 1000.0 (cast: (double) (t4 - t3)) / 200000.0 (cast: (double) (t5 - t4)) / 200000.0 first sum)
        return: 0
SljitTime\\run()
''' % ("\n".join(includes), body, quoted, module, module, module, module)
pathlib.Path(sys.argv[3]).write_text(harness, encoding="utf-8", newline="\n")
