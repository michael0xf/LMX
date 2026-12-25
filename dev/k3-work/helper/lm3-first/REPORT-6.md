# LM3 trial, report 6: tools/docs_spec_manifest.py as an LM3 text (kernel 218, commit 05ae3c39d2)

The trial text is `trial/docs_spec_manifest.lm3` (198 lines). The runner is `lm3-trial.lm2` (runner v3 plus the doors that the text's C calls
need; built as `case-trial3`, `/tmp/k3-helper-lm3-218-20261225-218/case-trial3/product/lmx`). The judge is `trial/judge.sh`. Evidence:
`evidence/trial-out3/` (the judge summary, every run's stdout, stderr, exit code and time, the judge log and the build log).

## 1. The judge (Opus's three criteria)

Trees: `clean` is `docs/spec` of the export of commit 05ae3c39d2; `stale` is a copy with one line appended to `ARRAY_EXPRESSIONS.en.md`.
The text is run as `printf 'text\nroot\nmode\n' | product`; the runner prints the text's value as its last line, which the judge removes
before comparing the text's own output.

| Run | Python tool (time) | LM3 text (time) | Same line | Same value |
|---|---|---|---|---|
| check, clean | `spec manifest stale: 0 []`, exit 0 (10.4 s) | same line, value 0 (93.5 s) | yes | yes |
| check, stale | `spec manifest stale: 1 ['ARRAY_EXPRESSIONS.en.md']`, exit 1 (4.9 s) | same line, value 1 (57.7 s) | yes | yes (1 = exit 1) |
| fix, stale | same line, exit 0, manifest written (2.7 s) | same line, value 0, manifest written (135.2 s) | yes | manifest: `cmp` finds no difference |

Criterion 1 (the same manifest byte for byte): met. Criterion 2 (one file changed, both tell the same): met. Criterion 3 (time): see
section 4.

The earlier run of the judge on the same product (before the fix block was written; its summary is `evidence/trial-out2/summary.txt`) gave
the same lines and values for the two checks. Its times were Python 2.1 s, 4.6 s and 4.3 s against LM3 52.4 s, 36.8 s and 72.3 s; its fix did
not write the manifest, which is why the fix block was written after it.

## 2. What the trial met, and the list

The text covers the whole tool: the arguments from standard input, the JSON of the manifest (cJSON), the path of each entry, the read of
each file (`Platform\path_out_count\read`), the sha256 and its hex, the comparison, the size as text and as a number, the list of stale
entries, the fix (the row from the last `{` before the hash to the first `}`, with the hash and `"bytes": N` replaced as `str.replace` does,
then the text joined again), the write of the file, and the printed line.

No form of the text was refused by the interpreter: no `not interpreted yet` sentence appears in any run. The text uses `while:` with `&&`,
nested `if:`/`else:`, pointer arithmetic in the actuals of `memcmp`, `memcpy` and `snprintf`, `:=` on pointers and sizes, and `return:`
inside a branch.

Gaps that were met, and how they were written round:

1. A C call with an Array as an actual: the tool refuses it (`an Array is no pointer to its element: the address of the element is written,
   @x[0]`; case-trial). Written as `@root[0]`, `@manifest[0]`, `@full[0]`, `@mode[0]`. Not a missing form: a rule of the call.
2. A C call whose result is declared `:@char` is taken as a `char *`: the cJSON functions that return `cJSON *` then fail in TinyCC
   (`assignment from incompatible pointer type`; case-trial2). Written with the declared form `:@` for `cJSON *`, and `:@char` kept for the
   `char *` results (`cJSON_GetStringValue`, `cJSON_PrintUnformatted`). The declared type of a result is the C type, so it must be the right one.
3. Not written: the `size` key. Python reads `bytes`, or `size` when `bytes` is missing; all 2 362 entries of this manifest have `bytes`, so
   the text reads `bytes` only. A second manifest with `size` would need this.
4. Not written: the AssertionError of Python when the sha256 is not unique in the text. The text prints its own sentence and returns 1.
5. Not freed: the text the fix replaces (the buffer from the read). Trial only; a production text would free it.

## 3. Build history of the trial runner (kernel 218)

- `case-trial`: tool refused (gap 1); the text and doors were fixed.
- `case-trial2`: tool passed, TinyCC refused (gap 2); the cJSON results were declared `:@`.
- `case-trial3`: built; all the judge runs above are on this product.

## 4. Time

Python: 2 to 10 s for any run. LM3: check 37 to 94 s (the clean tree and the stale tree in two runs), fix 72 to 135 s. The fix costs more
because, for each stale entry, the text scans the whole 457 KB text for the hash (`memcmp` at each position): one scan per stale entry, two
with the count. The times vary between runs, which share the machine with the other agents' room runs; the ranges above are the two full runs.

## 5. What a second script would cost (Opus asked; for Astra's share)

Measured on this script: 198 lines of text; 3 builds of the trial runner (one refused by the tool, one refused by TinyCC, one good), about
4 minutes each; 2 full judge runs, each about 5 minutes for this manifest on LM3 (about 15 seconds of Python), and the text iterations between them.

A second script of this kind costs, in order of size: the text itself (about 200 lines, the time of writing it, the largest part); one build
of its runner for each C-call shape the doors do not have yet (about 4 minutes each; none if its calls are in the doors now: the doors list is
the contract, see the rows of `lm3-trial.lm2`); one judge run per tree and per mode (about 5 minutes on this manifest). The two gaps 1 and 2
above are now known and cost nothing again. So a second script with the same kinds of calls costs about the text plus 2 to 3 judge runs,
and builds only for new call shapes.

## 6. Files

- `trial/docs_spec_manifest.lm3` (the text), `trial/judge.sh` (the judge), `lm3-trial.lm2` (the runner with the trial's doors),
  `evidence/trial-out3/` (the run outputs and logs).
- The trees `/tmp/k3-trial/{clean,stale,fixpy,fixlm3}` are regenerated by `judge.sh` from the export if they are missing.
