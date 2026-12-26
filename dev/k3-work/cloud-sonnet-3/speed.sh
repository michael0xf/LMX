#!/bin/sh
# speed.sh (cloud-sonnet-3): the two tables made of the figures of run.sh.
#
#   sh speed.sh speed <figures.tsv …> > SPEED.tsv      the C against the L2 as it is translated, with the cause
#   sh speed.sh cuts  <figures.tsv …> > CUTS.tsv       the time ratio to the C of every variant (cut.sh), a column a cut
#
# One line for a program and a compiler. Where the same program stands in two files, the later one is taken. A cut that
# left the C as it was is not built by run.sh and has `-` here.
set -u
what=${1:?speed or cuts}
shift
awk -F'\t' -v what="$what" '
BEGIN {
    OFS = "\t"
    cause["quicksort"]   = "в пределах десятой"
    cause["mergesort"]   = "счётчик бюджета; у clang ещё ->storage на каждом обращении"
    cause["binsearch"]   = "на пороге (clang: счётчик бюджета)"
    cause["matmul"]      = "счётчик бюджета в трёх циклах; у gcc остаток векторизации"
    cause["sieve"]       = "счётчик бюджета и ->storage на каждом обращении"
    cause["nbody"]       = "поле Structure вызовом на каждом обращении"
    cause["spectral"]    = "в пределах десятой"
    cause["fib"]         = "в пределах десятой"
    cause["levenshtein"] = "счётчик бюджета; у clang ещё переход на месте cmov"
    cause["strsearch"]   = "счётчик бюджета"
    cause["wordcount"]   = "счётчик бюджета"
    cause["hashtab"]     = "счётчик бюджета"
    cause["list"]        = "поле Structure вызовом и раскладка экземпляра в памяти"
    cause["bintree"]     = "поле Structure вызовом и раскладка экземпляра в памяти"
    cause["heap"]        = "счётчик бюджета"
    cause["bfs"]         = "счётчик бюджета"
    cause["crc32"]       = "в пределах десятой"
    cause["sha256"]      = "локальный массив в арене на каждый вызов"
    cause["numtext"]     = "локальный массив в арене на каждый вызов"
    cause["mandel"]      = "в пределах десятой"
    cause["empty"]       = "запуск: около +1 мс и +2,1 млн инструкций"
    cause["copyin"]      = "проба: копия входа :[]int в арене на каждый вызов"
    cause["ptrin"]       = "проба: общий вход :@[]int"
    cause["localarr"]    = "проба: локальный массив в арене на каждый вызов"
    n_order = split("quicksort mergesort binsearch matmul sieve nbody spectral fib levenshtein strsearch wordcount hashtab list bintree heap bfs crc32 sha256 numtext mandel empty copyin ptrin localarr", order, " ")
    n_cut = split("l2 budget storage budget+storage budget+restrict fields budget+cells stack budget+storage+stack", cut, " ")
}
FNR == 1 { next }
{
    k = $1 SUBSEP $2
    if (FILENAME != seen_in[$1]) {
        # a later file replaces every line of the program
        seen_in[$1] = FILENAME
        for (x in row) { split(x, p, SUBSEP); if (p[1] == $1) delete row[x] }
    }
    row[$1, $2, $3] = 1
    sec[k, $3] = $4; ratio[k, $3] = $7; ins[k, $3] = $8; iratio[k, $3] = $9; peak[k, $3] = (NF >= 10 ? $10 : "-")
}
END {
    n_cc = split("gcc clang", ccs, " ")
    if (what == "speed")
        print "program", "compiler", "c_seconds", "l2_seconds", "time_ratio", "c_instructions", "l2_instructions", "instr_ratio", "c_peak_kb", "l2_peak_kb", "cause"
    else {
        line = "program" OFS "compiler"
        for (c = 1; c <= n_cut; c++) line = line OFS (cut[c] == "l2" ? "as_translated" : cut[c])
        print line
    }
    for (i = 1; i <= n_order; i++)
        for (j = 1; j <= n_cc; j++) {
            name = order[i]; cc = ccs[j]; k = name SUBSEP cc
            if (!((name, cc, "l2") in row)) continue
            if (what == "speed") {
                print name, cc, sec[k, "c"], sec[k, "l2"], ratio[k, "l2"], ins[k, "c"], ins[k, "l2"], iratio[k, "l2"], peak[k, "c"], peak[k, "l2"], cause[name]
            } else {
                line = name OFS cc
                for (c = 1; c <= n_cut; c++) line = line OFS ((name, cc, cut[c]) in row ? ratio[k, cut[c]] : "-")
                print line
            }
        }
}' "$@"
