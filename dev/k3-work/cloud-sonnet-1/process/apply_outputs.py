#!/usr/bin/env python3
# out, err and reason in the Result of the process package (opus, 26 December, FROM-OPUS 13:10 and 13:31). It finds every place by its text and refuses where the
# text is not there. usage: python3 -I apply_outputs.py TREE   (TREE holds lmx-dev/ and tools/lmx_dev/acceptance_cases.tsv)
import sys, pathlib
TREE = pathlib.Path(sys.argv[1]); HERE = pathlib.Path(__file__).resolve().parent
P = TREE / 'lmx-dev/libraries/process'
def load(path):
    b = path.read_bytes()
    return b.decode('utf-8').replace('\r\n', '\n'), ('\r\n' if b'\r\n' in b else '\n')
def save(path, s, nl):
    path.write_bytes(s.replace('\n', nl).encode('utf-8'))
def sub(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:70])
    return s.replace(old, new)

FIELDS = '    status :int 0\n    code :int 0\n'
MORE = '    out :@char 0\n    out_len :size_t 0U\n    err :@char 0\n    err_len :size_t 0U\n    reason :@char 0\n'

s, nl = load(P / 'process.lm2')
old_note = s[s.index('NOT YET: the texts out, err, reason'):s.index('Result:\n')]
s = sub(s, old_note, '''out and err are what the child wrote to its two streams, out_len and err_len their
# bytes; a zero stands after each, so a text without zeros is a C text. reason is the words of a status other than 1 and 2, empty for those two. Both
# streams are read while the child runs; what had come stands there also where the time limit or the limit of bytes ended the child.
# THREE LIMITS. 1. limit 0 bounds no stream, and with timeout 0 too such a command can take all the memory. 2. A grandchild that holds a pipe
# (sh -c 'sleep 1000 &') holds the call till the time limit even when the child itself has ended: the status is 3. 3. The texts are in the arena of
# the running Thread until the end of the turn; the caller frees nothing.
''')
s = sub(s, 'Result:\n' + FIELDS, 'Result:\n' + FIELDS + MORE)
s = sub(s, '        result\\code := c_code\n        c.free(c_out)\n        c.free(c_err)\n', '''        result\\code := c_code
        # the two streams, copied into the arena with a zero after each (one byte at least, so an empty stream is an empty text); the C core's blocks go
        kept_out :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(arena c_out_len + 1U 1U))
        kept_err :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(arena c_err_len + 1U 1U))
        reason_len :size_t c.strlen(c_reason)
        kept_reason :@char (cast: (@char) Arena\\arena_count_alignment\\allocate(arena reason_len + 1U 1U))
        if: kept_out != 0 && kept_err != 0 && kept_reason != 0
            c.memcpy(kept_reason c_reason reason_len + 1U)
            result\\reason := kept_reason
            if: c_out_len != 0U
                c.memcpy(kept_out c_out c_out_len)
            if: c_err_len != 0U
                c.memcpy(kept_err c_err c_err_len)
            kept_out[c_out_len] := 0
            kept_err[c_err_len] := 0
            result\\out := kept_out
            result\\out_len := c_out_len
            result\\err := kept_err
            result\\err_len := c_err_len
        else:
            result\\out := 0
            result\\out_len := 0U
            result\\err := 0
            result\\err_len := 0U
            result\\reason := 0
            rc := -1
        c.free(c_out)
        c.free(c_err)
''')
save(P / 'process.lm2', s, nl)

# the probe of the same layout takes the new fields; the probes of another layout stay as they are and stay refused
probe = P / 'check/lmx/process_probe.lm2'
s, nl = load(probe)
s = sub(s, 'Result:\n' + FIELDS, 'Result:\n' + FIELDS + MORE)
save(probe, s, nl)

(TREE / 'lmx-dev/kernel-3/programs/process_outputs.lm2').write_bytes((HERE / 'programs/process_outputs.lm2').read_bytes())
table = TREE / 'tools/lmx_dev/acceptance_cases.tsv'
s, nl = load(table)
if 'process_outputs\t' not in s:
    s += ('process_outputs\t../programs/process_outputs.lm2\t-\t0\tpackages: process; out, err and reason of a child: both at once, megabytes, '
          'what had come at the time limit, empty, a zero byte, the limit, a program that is not there, a grandchild that holds a pipe\n')
save(table, s, nl)
print('applied: process out, err and reason')
