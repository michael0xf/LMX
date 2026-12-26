#!/bin/sh
# cut.sh (cloud-sonnet-3): the replacements that prove a cause. It takes the C of a product (lmx.c) and writes a copy with a
# place cut out of the program's own methods (from `/*@ definition l_lm_program__` to the closing brace); the kernel is left
# as it is.
#
#   sh cut.sh <how> <lmx.c> <out.c>
#
# how:  budget    the per-activation counter lm_work and the call of Thread\work_to_int\again in the loops, taken out
#       storage   ((T *)(a->storage)) read once, at the head of the method (or after the Array is made), into a local T *
#       restrict  storage, and the local pointer is `restrict`: the promise that two Arrays are two places
#       fields    every call of Records\owner_index\method_input_to_ref (a field of a Structure, asked by its place at
#                 run time) replaced by the read it ends with, ((void **)(owner->storage))[N], without its checks
#       cells     fields, and where the owner is an input of the method the address of the field read once, at its head
#       Several in one run are joined with a plus: budget+storage, budget+restrict.
set -eu
how=$1
in=$2
out=$3
awk -v how="$how" '
BEGIN {
    n = split(how, parts, "+")
    for (p = 1; p <= n; p++) {
        if (parts[p] == "budget") budget = 1
        else if (parts[p] == "storage") storage = 1
        else if (parts[p] == "restrict") { storage = 1; restrict = "restrict " }
        else if (parts[p] == "fields") fields = 1
        else if (parts[p] == "cells") { fields = 1; cells = 1 }
        else { print "unknown cut: " parts[p] > "/dev/stderr"; exit 2 }
    }
}
/^\/\*@ definition l_lm_program__/ { print; inside = 1; count = 0; next }
!inside { print; next }
{ body[++count] = fields ? direct($0) : $0 }
/^}/ { flush(); inside = 0 }
# the line with every field lookup written as the read it ends with: name(owner, N, "method", "field")
function direct(line,   at, rest, i, c, depth, comma, owner, place, stop, quoted, open) {
    while (match(line, /l_Records_owner_index_method_input_to_ref_[A-Za-z0-9_]*\(/)) {
        at = RSTART; open = RSTART + RLENGTH
        depth = 0; comma = 0; stop = 0; quoted = 0
        for (i = open; i <= length(line); i++) {
            c = substr(line, i, 1)
            if (quoted) { if (c == "\\") i++; else if (c == "\"") quoted = 0; continue }
            if (c == "\"") quoted = 1
            else if (c == "(") depth++
            else if (c == ")") { if (depth == 0) { stop = i; break } depth-- }
            else if (c == "," && depth == 0 && !comma) comma = i
        }
        if (!comma || !stop) { print "cut.sh: a lookup of another shape: " line > "/dev/stderr"; exit 2 }
        owner = substr(line, open, comma - open)
        place = substr(line, comma + 2); sub(/U,.*/, "", place)
        line = substr(line, 1, at - 1) "(((void **)((" owner ")->storage))[" place "])" substr(line, stop + 1)
    }
    return line
}
function flush(   i, line, core, type, name, key, keys, nk, param, where, k, skip, type_of, name_of) {
    # the pairs (element type, Array) the method reads through the descriptor
    nk = 0
    if (storage)
        for (i = 1; i <= count; i++) {
            line = body[i]
            while (match(line, /\(\([A-Za-z0-9_]+ \*\)\([A-Za-z0-9_]+->storage\)\)/)) {
                core = substr(line, RSTART, RLENGTH)
                line = substr(line, RSTART + RLENGTH)
                type = core; sub(/^\(\(/, "", type); sub(/ \*\).*/, "", type)
                name = core; sub(/.*\*\)\(/, "", name); sub(/->storage.*/, "", name)
                key = type SUBSEP name
                if (!(key in type_of)) { type_of[key] = type; name_of[key] = name; keys[++nk] = key }
            }
        }
    # where each pointer is declared: after the head of the body for an input, else after the line that fills the made Array
    for (k = 1; k <= nk; k++) {
        name = name_of[keys[k]]
        param = 0
        for (i = 1; i <= count && body[i] !~ /^{/; i++)
            if (body[i] ~ ("KernelLmx \\* " name "[,)]")) param = 1
        where[k] = 0
        for (i = 1; i <= count; i++) {
            if (param && body[i] ~ /^{/) { where[k] = i; break }
            if (!param && index(body[i], "fill_") && index(body[i], "(" name "->storage,")) { where[k] = i; break }
        }
        if (!where[k]) { print "cut.sh: no place for the pointer of " name > "/dev/stderr"; exit 2 }
    }
    # cells: the fields of an input owner, their addresses at the head of the method
    nc = 0
    if (cells) {
        head = 0; signature = ""
        for (i = 1; i <= count; i++) { if (body[i] ~ /^{/) { head = i; break } signature = signature body[i] }
        for (i = head + 1; i <= count; i++) {
            line = body[i]
            while (match(line, /\([A-Za-z0-9_]+ \*\)\(\(\(void \*\*\)\(\([A-Za-z0-9_]+\)->storage\)\)\[[0-9]+\]\)/)) {
                core = substr(line, RSTART, RLENGTH)
                line = substr(line, RSTART + RLENGTH)
                name = core; sub(/.*\*\)\(\(/, "", name); sub(/\)->storage.*/, "", name)
                place = core; sub(/.*\[/, "", place); sub(/\].*/, "", place)
                if (signature !~ ("KernelLmx \\* " name "[,)]")) continue
                if (!((name SUBSEP place) in seen)) { seen[name SUBSEP place] = 1; cname[++nc] = name; cplace[nc] = place; ccore[nc] = core; ctype[nc] = core; sub(/^\(/, "", ctype[nc]); sub(/ \*\).*/, "", ctype[nc]) }
            }
        }
    }
    skip = 0
    for (i = 1; i <= count; i++) {
        line = body[i]
        if (skip) { skip--; continue }
        if (budget) {
            if (line ~ /^ *int lm_work = [0-9]+;$/ || line ~ /^ *lm_work = \(lm_work - [0-9]+\);$/) continue
            if (line ~ /^ *if \(lm_work < 0\) \{$/) { skip = 2; continue }
        }
        for (k = 1; k <= nk; k++) {
            core = "((" type_of[keys[k]] " *)(" name_of[keys[k]] "->storage))"
            while ((at = index(line, core)) > 0)
                line = substr(line, 1, at - 1) "st_" name_of[keys[k]] substr(line, at + length(core))
        }
        for (k = 1; k <= nc; k++)
            while ((at = index(line, ccore[k])) > 0)
                line = substr(line, 1, at - 1) "f_" cname[k] "_" cplace[k] substr(line, at + length(ccore[k]))
        print line
        if (i == head)
            for (k = 1; k <= nc; k++)
                printf "    %s * f_%s_%s = %s;\n", ctype[k], cname[k], cplace[k], ccore[k]
        for (k = 1; k <= nk; k++)
            if (where[k] == i)
                printf "    %s * %sst_%s = (%s *)(%s->storage);\n", type_of[keys[k]], restrict, name_of[keys[k]], type_of[keys[k]], name_of[keys[k]]
    }
    split("", type_of); split("", name_of); split("", seen); head = 0
}
' "$in" > "$out"
