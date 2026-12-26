#!/bin/sh
# arena_gaps.sh <arena.lm2>: a copy of the arena for the sanitizer build. Every piece that a chunk gives begins on a multiple of eight, at least 16 bytes past the one
# before it, and what no piece holds is poisoned, so AddressSanitizer sees a read past the edge of a piece inside a chunk. It finds each place by its text and stops where it is not there once.
set -eu
perl -0777 -i -pe '
    sub once { my ($from, $to) = @_; my $n = () = /\Q$from\E/g; die "arena_gaps: found $n times: $from\n" if $n != 1; s/\Q$from\E/$to/; }
    once("include: \"<string.h>\"\n", "include: \"<string.h>\"\ninclude: \"<sanitizer/asan_interface.h>\"\n");
    once("extra :size_t (alignment - 1U + behind)\n", "extra :size_t (alignment - 1U + behind + 64U)\n");
    once("                chunk\\sealed := (cast: (int) (arena\\run != 0))\n", "                c.__asan_poison_memory_region(bytes capacity)\n                chunk\\sealed := (cast: (int) (arena\\run != 0))\n");
    once("                    if: from > top\n                        return: 0\n", "                    if: chunk\\used != 0U\n                        from := from + 16U\n                    from := (from + 7U) / 8U * 8U\n                    if: from > top\n                        return: 0\n");
    once("                    chunk\\used := from + padding + count + behind\n", "                    chunk\\used := from + padding + count + behind\n                    c.__asan_unpoison_memory_region(start + padding, count + behind)\n");
    # the word before the storage of an Array is read as a TYPE by Writer and Printer (dev/k3-work/astra-1/machines/alignment.md): known, so left open
    once("                        entry\\start := start + padding\n", "                        c.__asan_unpoison_memory_region(entry sizeof(KernelOwned))\n                        c.__asan_unpoison_memory_region(start + padding - 8U, 8U)\n                        entry\\start := start + padding\n");
' "$1"
