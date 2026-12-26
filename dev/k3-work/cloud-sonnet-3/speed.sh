#!/bin/sh
# speed.sh (cloud-sonnet-3): SPEED.tsv from the figures of run.sh.
#
#   sh speed.sh <figures.tsv …> > SPEED.tsv
#
# One line for a program and a compiler: seconds and instructions of the C and of the L2 as it is translated, their ratios,
# and the cause (the table below, which CAUSES.md argues). Where the same pair stands in two files, the later one is taken.
awk -F'\t' '
BEGIN {
    OFS = "\t"
    cause["quicksort"]   = "в пределах десятой"
    cause["mergesort"]   = "счётчик бюджета; у clang ещё ->storage на каждом обращении"
    cause["binsearch"]   = "на пороге (clang: счётчик бюджета)"
    cause["matmul"]      = "счётчик бюджета в трёх циклах; у gcc остаток векторизации"
    cause["sieve"]       = "счётчик бюджета и ->storage на каждом обращении"
    cause["nbody"]       = "поле Structure вызовом на каждом обращении"
    cause["empty"]       = "запуск: около +1 мс и +2,1 млн инструкций"
    n_order = split("quicksort mergesort binsearch matmul sieve nbody spectral fib levenshtein strsearch wordcount hashtab list bintree heap bfs crc32 sha256 numtext mandel empty copyin ptrin localarr", order, " ")
}
FNR == 1 { next }
{
    k = $1 SUBSEP $2
    if ($3 == "c") { cs[k] = $4; ci[k] = $8 }
    if ($3 == "l2") { ls[k] = $4; li[k] = $8; tr[k] = $7; ir[k] = $9 }
}
END {
    print "program", "compiler", "c_seconds", "l2_seconds", "time_ratio", "c_instructions", "l2_instructions", "instr_ratio", "cause"
    n_cc = split("gcc clang", ccs, " ")
    for (i = 1; i <= n_order; i++)
        for (j = 1; j <= n_cc; j++) {
            k = order[i] SUBSEP ccs[j]
            if (!(k in cs)) continue
            print order[i], ccs[j], cs[k], ls[k], tr[k], ci[k], li[k], ir[k], cause[order[i]]
        }
}' "$@"
