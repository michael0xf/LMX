# LM3 trial, report 2: what an interpreted text can call (kernel 217)

SUPERSEDED by `REPORT-3.md`: its reading of the Thread arena as the route to direct C calls does not hold (the kernel's own
test c_call_strcmp.lm2 expects the refusal); its table for v1 stands.

This report replaces the list in `REPORT.md`. That list said the doors were missing; that was wrong. The doors exist in the
compiled world. An interpreted text on kernel 217, through this runner, cannot reach them. Every number below is from a file
in this folder (`runs/`, `probes/a/`, `probes/b/`); nothing is from a summary.

## The runner

`lm3.lm2` (65 lines), built with kernel 217 by the acceptance pipeline (`1-export.sh`, `2-build.sh`, `3-run.sh`), no build
error. It reads the path of one LM3 text from standard input, builds the text's document and graph (Reader, then Builder),
sets the graph's parent to the runner's own graph, runs the last method of the last group, and prints the answer on one line.
Exit 0 when the run is returned and the value is known, exit 1 otherwise.

## Results (stdout, exit code; stderr was empty in every run)

| Text | What it does | Observed | Exit |
|---|---|---|---|
| `runs/case-return7` | main returns 7 | `7` | 0 |
| `runs/case-arith` | the Arithmetic case of `interpreter_forms.lm2:41` | `10` | 0 |
| N1 | `return:` with no expression | `a return: of this form is not interpreted yet` | 1 |
| N2 | standard input is a missing path | `lm3: the file cannot be read` | 1 |
| N3 | only a block `Other:` whose run returns 7 | `7` (no main block needed) | 0 |
| P1 | `c.puts("probe")` | `a call of what is not one method of the program is not interpreted yet` | 1 |
| P2 | `c.printf("%d\n" 5)` | same call refusal | 1 |
| P3 | `Platform\path_out_count\read` of a 26-byte file | same call refusal | 1 |
| P4 | `c.malloc` and `c.free` | same call refusal | 1 |
| P5 | `c.crypto_hash_sha256` | same call refusal | 1 |
| S1 | sha256 of `abc`, on the runner rebuilt with the crypto and json packages (`case-lm3b`) | same call refusal | 1 |
| J1 | `(cast: (@c.cJSON) 0)` | `a cast to this TYPE is not interpreted yet` | 1 |
| J2 | `MessageValues.raw\object("...")`, no cast | same call refusal | 1 |
| S3 | `c.puts("x")` on `case-lm3b` | same call refusal | 1 |
| C0 | main returns 1, on `case-lm3b` | `1` | 0 |
| P1b | group `Calc` with method `one` returning 7; main returns `Calc\one()` | `7` | 0 |

## The true list, as observed

Can, from an interpreted text:
- literal returns (C0);
- calls of methods defined in the text's own groups, and their arithmetic (P1b, case-arith);
- the entry is the last method of the last group; a `main` block is not needed (N3).

Cannot, from an interpreted text (each one refused with the call or cast message above):
- every C function: `c.puts`, `c.printf`, `c.malloc`, `c.free`, `c.crypto_hash_sha256`;
- the file read `Platform\path_out_count\read`;
- the methods of the JSON door (`MessageValues.raw\object`);
- casts to a C type (`@c.cJSON`);
- the bare `return:` form (N1).

Not tested yet: calls of C through a signature's thunk, the route Opus named for kernel 217. The probe texts declare no
signature, so this is open. The next probe needs the form of a signature declaration, from the book.

Compiled programs do reach C and the doors: the runner itself calls `c.scanf`, `c.printf`, `c.malloc`, `c.free`, `c.fflush`
and `Platform\path_out_count\read` (`lm3.lm2`). Not tested compiled: sha256 and JSON. The `case-lm3b` rebuild links the crypto
and json packages, but no compiled call to them was run.

## What this means for the trial

`docs_spec_manifest.lm3` needs a file read, sha256, JSON parsing, string search and replacement, and output. An interpreted
text reaches none of them on kernel 217 through this runner. So the trial cannot run as an interpreted text yet. Two routes:
1. the signature and thunk route for C calls (to be probed once the book gives the form);
2. if that fails, the script as a compiled L2 program built by the same pipeline as the runner, where the C calls are already
   reachable (the runner's own code shows it).

## Notes

- The `json` package of `case-lm3b` is declared by helper in `probes/b/pkg/json/` (`json.sources` = `cjson/cJSON.c`,
  `json.defines` = `default.include=cjson`). `lmx-dev` has no `.sources` or `.defines` for the JSON door. Check it before anyone
  reuses it.
- Runner gaps seen: the bare `return:` form is refused (N1); the runner takes the last method of the last group, so the text
  must end with its entry.

## Corrections to `REPORT.md`

- The rows that said file read, sha256, JSON and argument access were missing: wrong as written. The doors exist
  (`Platform\path_out_count\read`: `engine.lm2:13`; `c.crypto_hash_sha256` via `<sodium.h>`: `crypto.lm2:13`; the JSON reader:
  `door/json/values.lm2:151-200`), and they are refused in an interpreted text.
- Arguments: the launch record exists (`layout.lm2:598`, `thread.lm2:113-117`). The runner reads its path from standard input;
  the argument form was not exercised.
