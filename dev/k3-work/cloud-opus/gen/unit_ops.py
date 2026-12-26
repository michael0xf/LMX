# unit_ops.py OUT : tests/sljit_unit_ops.lm2, one text run twice: built by the C compiler with the test, and translated while running, by machine code
import sys
P=r'''
Probe:
    import: @layout
    picked:
        index :int
        return: double
        valued:
            if: index = 0
                return: 0.0
            if: index = 1
                return: 1.5
            if: index = 2
                return: -2.25
            if: index = 3
                return: 10000000000.0
            if: index = 4
                return: 0.00003
            if: index = 5
                return: 123456789.0
            if: index = 6
                return: -7.0
            return: 0.1
    whole:
        index :int
        return: long
        counted:
            if: index = 0
                return: 1L
            if: index = 1
                return: -1L
            if: index = 2
                return: 3L
            if: index = 3
                return: -7L
            if: index = 4
                return: 2147483647L
            if: index = 5
                return: 100000000003L
            if: index = 6
                return: -100000000003L
            return: 255L
    bits_of:
        value :double
        return: long
        wide:
            held :double value
            place :@long (cast: (@long) @held)
            return: place[0]
    bits_of_float:
        value :float
        return: long
        narrow:
            held :float value
            place :@int (cast: (@int) @held)
            return: (cast: (long) place[0])
    fold:
        sum :long
        value :long
        return: long
        one:
            return: sum * 1000003L + value
    reals:
        a :double
        b :double
        return: long
        of:
            h :long Probe\fold\one(7L Probe\bits_of\wide(a + b))
            h := Probe\fold\one(h Probe\bits_of\wide(a - b))
            h := Probe\fold\one(h Probe\bits_of\wide(a * b))
            if: b != 0.0
                h := Probe\fold\one(h Probe\bits_of\wide(a / b))
            h := Probe\fold\one(h Probe\bits_of\wide(-a))
            h := Probe\fold\one(h (cast: (long) (a < b)) + 2L * (cast: (long) (a <= b)) + 4L * (cast: (long) (a = b)) + 8L * (cast: (long) (a != b)) + 16L * (cast: (long) (a > b)) + 32L * (cast: (long) (a >= b)))
            if: a
                h := h + 1L
            if: !b
                h := h + 2L
            if: a > 1.0 && b < 100.0 || a = b
                h := h + 4L
            c :double a
            c += 1.25
            c *= b
            c -= 0.5
            c++
            --c
            h := Probe\fold\one(h Probe\bits_of\wide(c))
            h := Probe\fold\one(h Probe\bits_of\wide(((a > b) ? (a) : (b))))
            return: h
    floats:
        a :float
        b :float
        return: long
        of:
            h :long Probe\fold\one(9L Probe\bits_of_float\narrow(a + b))
            h := Probe\fold\one(h Probe\bits_of_float\narrow(a - b))
            h := Probe\fold\one(h Probe\bits_of_float\narrow(a * b))
            if: b != 0.0f
                h := Probe\fold\one(h Probe\bits_of_float\narrow(a / b))
            h := Probe\fold\one(h Probe\bits_of\wide((cast: (double) a) * 0.1))
            h := Probe\fold\one(h Probe\bits_of_float\narrow((cast: (float) ((cast: (double) a) * 0.1))))
            h := Probe\fold\one(h (cast: (long) (a < b)) + 2L * (cast: (long) (a = b)))
            return: h
    turned:
        a :long
        r :double
        return: long
        of:
            i :int (cast: (int) a)
            u :uint (cast: (uint) a)
            w :ulong (cast: (ulong) a)
            b :uchar (cast: (uchar) a)
            s :short (cast: (short) a)
            h :long Probe\fold\one(11L Probe\bits_of\wide((cast: (double) a)))
            h := Probe\fold\one(h Probe\bits_of\wide((cast: (double) i)))
            h := Probe\fold\one(h Probe\bits_of\wide((cast: (double) u)))
            h := Probe\fold\one(h Probe\bits_of\wide((cast: (double) w)))
            h := Probe\fold\one(h Probe\bits_of\wide((cast: (double) b)))
            h := Probe\fold\one(h Probe\bits_of\wide((cast: (double) s)))
            h := Probe\fold\one(h Probe\bits_of_float\narrow((cast: (float) a)))
            h := Probe\fold\one(h Probe\bits_of_float\narrow((cast: (float) w)))
            h := Probe\fold\one(h Probe\bits_of_float\narrow((cast: (float) u)))
            h := Probe\fold\one(h (cast: (long) r))
            if: r > -2000000000.0 && r < 2000000000.0
                h := Probe\fold\one(h (cast: (long) (cast: (int) r)))
            if: r > -30000.0 && r < 30000.0
                h := Probe\fold\one(h (cast: (long) (cast: (short) r)))
            if: r >= 0.0 && r < 4000000000.0
                h := Probe\fold\one(h (cast: (long) (cast: (uint) r)))
            if: r >= 0.0 && r < 200.0
                h := Probe\fold\one(h (cast: (long) (cast: (uchar) r)))
            return: h
    divided:
        a :long
        b :long
        return: long
        of:
            i :int (cast: (int) a)
            j :int (cast: (int) b)
            u :uint (cast: (uint) a)
            v :uint (cast: (uint) b)
            w :ulong (cast: (ulong) a)
            x :ulong (cast: (ulong) b)
            c :char (cast: (char) a)
            h :long Probe\fold\one(13L a / b)
            h := Probe\fold\one(h a % b)
            h := Probe\fold\one(h (cast: (long) (w / x)))
            h := Probe\fold\one(h (cast: (long) (w % x)))
            if: j != 0
                h := Probe\fold\one(h (cast: (long) (i / j)))
                h := Probe\fold\one(h (cast: (long) (i % j)))
                h := Probe\fold\one(h (cast: (long) (u / v)))
                h := Probe\fold\one(h (cast: (long) (u % v)))
                h := Probe\fold\one(h (cast: (long) (c / j)))
                h := Probe\fold\one(h (cast: (long) (c % j)))
            h := Probe\fold\one(h a / 10L)
            h := Probe\fold\one(h (cast: (long) (u % 10U)))
            k :int i
            k /= 3
            h := Probe\fold\one(h (cast: (long) k))
            k %= 5
            h := Probe\fold\one(h (cast: (long) k))
            return: h
    shifted:
        a :long
        by :int
        return: long
        of:
            i :int (cast: (int) a)
            u :uint (cast: (uint) a)
            w :ulong (cast: (ulong) a)
            h :long Probe\fold\one(17L a << by)
            h := Probe\fold\one(h a >> by)
            h := Probe\fold\one(h (cast: (long) (w >> by)))
            h := Probe\fold\one(h (cast: (long) (i << by)))
            h := Probe\fold\one(h (cast: (long) (i >> by)))
            h := Probe\fold\one(h (cast: (long) (u >> by)))
            h := Probe\fold\one(h (cast: (long) (u >> (cast: (size_t) by))))
            i >>= by
            h := Probe\fold\one(h (cast: (long) i))
            return: h
    walked:
        n :int
        return: long
        of:
            room :@byte (cast: (@byte) Memory\count_size\allocate(32U 8U))
            if: room = 0
                return: 0L
            chars :@char (cast: (@char) room)
            shorts :@short (cast: (@short) room)
            numbers :@int (cast: (@int) room)
            doubles :@double (cast: (@double) room)
            i :int 0
            while: i < 16
                (chars + i)@ := (cast: (char) (i * n))
                i++
            h :long 19L
            at :@char chars
            at++
            at += 3
            h := Probe\fold\one(h (cast: (long) at[0]))
            h := Probe\fold\one(h (cast: (long) (at - chars)))
            pair :@short shorts + 2
            h := Probe\fold\one(h (cast: (long) pair[0]))
            pair--
            h := Probe\fold\one(h (cast: (long) (pair - shorts)))
            four :@int numbers + (cast: (size_t) 3)
            h := Probe\fold\one(h (cast: (long) four[0]))
            h := Probe\fold\one(h (cast: (long) (four - numbers)))
            eight :@double doubles
            i := 0
            while: i < 8
                (eight + i)@ := (cast: (double) (i * n)) / 4.0
                i++
            total :double 0.0
            step :@double doubles
            while: step < doubles + 8
                total += step@
                step++
            h := Probe\fold\one(h Probe\bits_of\wide(total))
            Memory\address\free((cast: (@) room))
            return: h
    lettered:
        return: long
        of:
            line :@char "first [k]\nsecond\n\tthird\n"
            h :long 23L
            at :int 0
            while: line[at] != 0
                h := Probe\fold\one(h (cast: (long) line[at]))
                at++
            return: h
    numerals:
        a :int
        return: long
        of:
            h :long Probe\fold\one(29L (cast: (long) (1099511627783 + a)))
            h := Probe\fold\one(h (cast: (long) (-4294967296 - a)))
            h := Probe\fold\one(h (cast: (long) (4294967295 / 3)))
            h := Probe\fold\one(h (cast: (long) (0xffffffff >> 4)))
            h := Probe\fold\one(h (cast: (long) (0x7fffffff - a)))
            h := Probe\fold\one(h (cast: (long) (2147483648 * 2)))
            h := Probe\fold\one(h (cast: (long) ((-2147483647 - 1) / 7)))
            h := Probe\fold\one(h (cast: (long) (9223372036854775807 % 1000)))
            h := Probe\fold\one(h (cast: (long) (11899565409207736863UL >> 3)))
            h := Probe\fold\one(h (cast: (long) (4294967296UL * (cast: (ulong) a) / 5UL)))
            if: a < 3000000000
                h := h + 1L
            return: h
    all:
        return: int
        run:
            h :long Probe\lettered\of()
            h := Probe\fold\one(h Probe\bits_of\wide(0.3))
            h := Probe\fold\one(h Probe\numerals\of(5))
            h := Probe\fold\one(h Probe\numerals\of(-77))
            h := Probe\fold\one(h Probe\bits_of_float\narrow(-0.7))
            i :int 0
            while: i < 8
                j :int 0
                while: j < 8
                    x :double Probe\picked\valued(i)
                    y :double Probe\picked\valued(j)
                    h := Probe\fold\one(h Probe\reals\of(x y))
                    h := Probe\fold\one(h Probe\floats\of((cast: (float) x) (cast: (float) y)))
                    h := Probe\fold\one(h Probe\turned\of(Probe\whole\counted(i) y))
                    h := Probe\fold\one(h Probe\divided\of(Probe\whole\counted(i) Probe\whole\counted(j)))
                    h := Probe\fold\one(h Probe\shifted\of(Probe\whole\counted(i) j * 4))
                    j++
                h := Probe\fold\one(h Probe\walked\of(i + 1))
                i++
            return: (cast: (int) ((h >> 32) ^ h))
    ---
'''.strip('\n')+'\n'
T=r'''include: "<stddef.h>"

# A unit of sys.translate means what C means: real numbers, conversions both ways, division and remainder, shifts by a value and pointer sums. One text (Probe) is
# built by the C compiler with this test and translated while running, its entry by machine code: over every pair of edges the two give one number, bit for bit.
%(P)sSljitUnitOps:
    import: @layout
    ShapeEntry:
        thread :@
        own :@
        return: int
    Entry :: @ShapeEntry
    return: int
    run:
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        source :@char "%(Q)s"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
        made :@KernelLmx sys.translate(graph)
        if: made = 0
            return: 2
        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\storage)
        if: length(answer\errors) != 0U
            items :@@ (cast: (@@) answer\errors\storage)
            row :@SysDiagnosticFields (cast: (@SysDiagnosticFields) (cast: (@KernelLmx) items[0])\storage)
            Platform\text\line(Tool\word\text(row\rule))
            return: 3
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 4
        fault :int 0
        code :@ SljitUnit\compile\made(lowered, "R0\\R0\\R0", @fault)
        if: code = 0 || fault != 0
            return: 5
        f :@Entry code
        got :int f((cast: (@) Thread\ref_lmx\current()), (cast: (@) graph))
        want :int Probe\all\run()
        if: got != want
            Platform\text_code\line("machine code answers" got)
            Platform\text_code\line("C answers" want)
            return: 6
        return: 0
'''
q=(P+"Probe\\all\\run()\n").replace("\\","\\\\").replace('"','\\"').replace("\n","\\n")
open(sys.argv[1],'w',encoding='utf-8',newline='\n').write(T%{"P":P,"Q":q})
