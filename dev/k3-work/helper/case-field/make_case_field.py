#!/usr/bin/env python3
"""make_case_field.py (helper, 26 December 2026): the closure of a case counts a field the file declares as the file's own name (opus, 26 December).

usage: python3 make_case_field.py BASE.lm2 OUT.lm2

BASE.lm2 is tools/lm3/case/case.lm2 as it stands on origin main. A name that the program declares as a FIELD (a line `Name :type`, at any
depth; an upper-case first letter, as a module's name) was not recorded as a name of its file: the closure then took the first file by name
that defines the same name as a module (a neighbour's), although the program declares the name itself. An inner group (`Name:`) was
already recorded as an inner name of its file. This adds the field lines to the file's records as inner names (rown = 0), so the same check
(innerst) holds for them. Nothing else changes. Every anchor must be found exactly once, or nothing is written.
"""
import sys

BASE, OUT = sys.argv[1], sys.argv[2]
text = open(BASE, encoding="utf-8").read()

ANCHOR = "                if: le2 >= fe\n                    more2 := zero\n                else:\n                    ls := le2 + one\n"
assert text.count(ANCHOR) == 1, ("anchor found %d times" % text.count(ANCHOR), ANCHOR[:60])

FIELD = '''                # a FIELD this file declares (`Name :type`, at any depth, an upper-case name: the name a module would have) is a name of the file
                # as an inner group is (opus, 26 December): a reference to it takes no neighbour's file. It is recorded as an inner name (rown 0)
                if: ok2 != one && ws < le2 && bytes_all[ws] >= 'A' && bytes_all[ws] <= 'Z' && we < le2
                    fcp :size_t we
                    while: fcp < le2 && (bytes_all[fcp] = ' ' || bytes_all[fcp] = '\\t')
                        fcp := fcp + one
                    ftp :size_t fcp + one
                    while: ftp < le2 && (bytes_all[ftp] = ' ' || bytes_all[ftp] = '\\t')
                        ftp := ftp + one
                    if: fcp < le2 && bytes_all[fcp] = ':' && ftp < le2
                        if: nwords >= wcap || nrec >= reccap
                            c.puts("case: too many heads")
                            return: 2
                        fwl :size_t we - ws
                        fhsh :size_t zero
                        fhi :size_t zero
                        while: fhi < fwl
                            fhsh := fhsh * 31U + (cast: (size_t) bytes_all[ws + fhi])
                            fhi := fhi + one
                        fslot :size_t fhsh & (htcap - one)
                        ffound :size_t zero
                        fprobe :size_t one
                        while: fprobe = one
                            if: htab[fslot] = zero
                                fprobe := zero
                            else:
                                fcand :size_t htab[fslot] - one
                                if: wlen[fcand] = fwl && c.memcmp(bytes_all + wpos[fcand] bytes_all + ws fwl) = 0
                                    ffound := fcand + one
                                    fprobe := zero
                                else:
                                    fslot := (fslot + one) & (htcap - one)
                        if: ffound = zero
                            wpos[nwords] := ws
                            wlen[nwords] := fwl
                            htab[fslot] := nwords + one
                            nwords := nwords + one
                            ffound := nwords
                        rword[nrec] := ffound - one
                        rown[nrec] := zero
                        nrec := nrec + one
'''

text = text.replace(ANCHOR, FIELD + ANCHOR)
open(OUT, "w", encoding="utf-8", newline="\n").write(text)
print("written", OUT, len(text.splitlines()), "lines")
