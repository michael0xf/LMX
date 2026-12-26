#!/bin/sh
# THE DOORS TO C of the runner, as a file of LMX: the interpreter calls a function of C through a row that the program's own text made by calling it so (kernel/native_rows.lm2 c_made), and
# the runner is that program. `Doors\kept` is never run: it stands for its rows. A form that is not here is refused by the interpreter in words that name it: that is the line to add.
cat <<'L'
include: "<stdio.h>"
include: "<stdlib.h>"
include: "<string.h>"
include: "<math.h>"
Doors:
    return: int
    kept:
        int: i := 1
        t :@char "a"
        d :double 1.0
        f :float 1.0f
        z :size_t 1U
        l :longlong 1LL
        u :ulonglong 1ULL
        c.printf("a")
        i := c.printf("a")
L
# a statement that drops the value has a row of its own, and one that takes it another: a root leaves with the value of its last statement
say() { printf '        c.printf("a" %s)\n        i := c.printf("a" %s)\n' "$1" "$1"; }
for a in i t d z l u; do say "$a"; for b in i t d z l u; do say "$a $b"; done; done
for a in i t d; do for b in i t d; do for e in i t d; do say "$a $b $e"; done; done; done
for a in i d; do say "$a $a $a $a"; say "$a $a $a $a $a"; say "$a $a $a $a $a $a"; say "t $a $a $a"; done
cat <<'L'
        c.puts(t)
        i := c.puts(t)
        c.putchar(i)
        i := c.putchar(i)
        c.fflush(c.stdout)
        i := c.fflush(c.stdout)
        if: c.strcmp(t t) = 0
            i := 2
        i := c.strcmp(t t)
        i := c.abs(i)
        z := c.strlen(t)
L
for name in sqrt sin cos tan asin acos atan exp log log10 floor ceil fabs; do printf '        d := c.%s(d)\n' $name; done
for name in pow fmod atan2 hypot; do printf '        d := c.%s(d d)\n' $name; done
cat <<'L'
        f := c.sqrtf(f)
        c.exit(i)
        return: i
L
