# LM3 trial, report 4: runner v3 through moveField, and the true list (kernel 217)

Supersedes `REPORT-3.md` (and `REPORT-2.md`). REPORT-3 refused every C call from a text. That refusal came from the text not being owned by the
program (interpreter.lm2, frame_top_to_int; native_rows.lm2, c_made). Runner v3 makes the text part of the program with moveField, and the C calls
and kernel calls of the probes now run. Scope: scripts of one's own. Runner v3 is not for texts from the network or from another agent (its head
comment says so). Every number below is from a file in this folder or in /tmp/k3-helper-lm3-217-20261225-190030.

## 1. The runner (lm3.lm2, version 3)

- The graph that L1Graph reads into the Thread's arena is moved with moveField (LMX_semantics 13.6, compiled as Records\move_field_to_int) into the
  one cell of the runner's own Structure `script`, declared in group `lm3`. moveField sets the graph's parent to `script`; the former line
  `graph\parent := ...` is gone.
- The record of `script` is found by name in the program's graph: `Thread\item_to_ref_lmx\graph(current)`, then `lm3`, then `script`, through the
  group `named` (method `find`, which reads the slot labels as kernel/records.lm2 does). The compiled address of a Structure is its body function
  (`l_lm3_lm3_script` in the generated C), not its record: moveField on that address crashed (case-lm3e, exit 139).
- `doors` makes each C call once, never run, so that the compiled program holds its row. `digest :@char c.malloc(32U)` is written without a cast:
  a cast-wrapped C call gets no row (section 6).

## 2. Builds (kernel 217, commit 9685b27632, export 20261225-190030; crypto package from the repository, with group D)

- case-lm3g (version 3, current): tool exit 0, tcc exit 0, `BUILT: /tmp/k3-helper-lm3-217-20261225-190030/case-lm3g/product/lmx`.
- Earlier attempts, kept for the record:
  - case-lm3d: tcc `assignment from incompatible pointer type` at the moveField line (lmx.c:100292; the body function passed as a record).
  - case-lm3e: built; every text that reached moveField exited 139 (a crash).
  - case-lm3f: tool exit 11, `the call gives more actuals than the method has inputs 0U` and `return: value in a method whose group describes no result
    return`, both for Records\owner_name_index_to_ref.
- The C-call table of case-lm3g holds 19 rows: scanf, free, fflush, memcmp, malloc `@char uint`, strstr, puts, printf (three forms), fopen, fread,
  fwrite, fclose, strlen, snprintf, crypto_hash_sha256 `void @ @ uint`, fprintf, exit.

## 3. Probes (probes/d, case-lm3g; the outputs are beside each text as NAME.case-lm3g.out, .err, .code; stderr was empty in every run)

| Text | What it is | stdout | exit |
|---|---|---|---|
| N1.lm3 | bare `return:` | a return: of this form is not interpreted yet | 1 |
| N2.path | a missing path | lm3: the file cannot be read | 1 |
| N3.lm3 | only block `Other:`, its run returns 7 | 7 | 0 |
| P1.lm3 | `c.puts("probe")`, return 1 | probe, then 1 | 0 |
| P2.lm3 | `c.printf("%d\n" 5)`, return 1 | 5, then 1 | 0 |
| P3.lm3 | `Platform\path_out_count\read` of the 26-byte file | 26 | 0 |
| P4.lm3 | `c.malloc(8U)`, null check, `c.free`, return 1 | 1 | 0 |
| P5.lm3 | `c.crypto_hash_sha256(digest "abc" 3U)`, return 1 | 1 | 0 |
| S1.lm2 | the same call with a text variable, return 1 | 1 | 0 |
| J1.lm2 | `(cast: (@c.cJSON) 0)` | a cast to this TYPE is not interpreted yet | 1 |
| J2.lm2 | `MessageValues.raw\object("...")` | a method whose group describes no integer result is not interpreted yet | 1 |
| C0.lm2 | control: main returns 1 | 1 | 0 |
| P1.lm2 | control: group Calc, `Calc\one()` returns 7 | 7 | 0 |
| K1.lm3 | `Platform\text\line("k1")`, return 1 | k1, then 1 | 0 |

P5 and S1 show that the call runs and returns. They do not print the digest; the digest values are checked by the compiled test in section 4.

## 4. Tests of the crypto package (lmx-dev/libraries/crypto/tests)

- `sha256_vectors.lm2` (new): run exit 0 (case-sha256: tool 0, tcc 0, BUILT, run 0). It checks the digests of the empty text, of "abc", and of the
  56-byte text of FIPS 180-2. It returns 2, 3 or 4 at its first failing check, so exit 0 means that all three match.
- Negative control: the same test with one wrong expected digest for "abc" (its last digit changed; `controls/sha256_abc_broken.lm2`): run exit 3
  (case-sha256-broken). The check runs and fails on a wrong value, so exit 0 above is not a silent pass.
- `sodium_vectors.lm2` (regression, 13 checks, the package before group D): run exit 0 (case-sodium).

## 5. The true list (kernel 217, through runner v3)

Can, from an interpreted text:
- literal returns; methods of the text's own groups; arithmetic (C0, P1.lm2, N3);
- C calls whose rows the doors method holds: puts, printf, malloc with free (the declared form), crypto_hash_sha256 in statement form
  (P1, P2, P4, P5, S1);
- kernel methods by name with text or integer results: Platform\path_out_count\read (P3: 26), Platform\text\line (K1).

Cannot, from an interpreted text:
- a bare `return:` (N1);
- a cast to a C TYPE (J1);
- a method whose result is a pointer (J2);
- a C call inside a cast, `(cast: (@char) c.malloc(n))`: no row (case-lm3c3, which had the cast form in doors; not probed in v3);
- C functions that doors does not call: refused by design (native_rows.lm2:509; the kernel test c_call_strcmp.lm2 expects that refusal). Not probed in v3.

## 6. Findings for others

- `Records\owner_name_index_to_ref` (kernel/records.lm2:411): the tool refuses a call of it from a program, because it sees no inputs for the call and
  its `return: @` has no TYPE. The runner does its own lookup in group `named`. Owner: the kernel (records.lm2).
- A compiled Structure's address is its body function. A cast of `@Name` to a record crashes moveField (exit 139). The runner does not use it.
- A C call inside a cast gets no row, while the declared form `x :@char c.malloc(n)` gets `malloc "@char uint"`. Owner: the translator's row
  recording (walk and native_rows). For mac-sonnet, or for Opus to decide.

## 7. Open items

- N1, J1, J2 and the cast-wrapped C call are gaps. Opus gives N1, J1, J2 to mac-sonnet.
- A text probe that prints the digest is not built yet; the digest is checked by the compiled test only.
- The acceptance row for sha256_vectors is proposed to Opus (tools/lmx_dev/acceptance_cases.tsv); helper did not add it, since tools/ is not helper's.
- The owned check is seen through its effects: the C and kernel calls of the probes are answered only for an owned text (c_made refuses otherwise).
  owned itself was not instrumented.

## 8. Files

- In this folder: `lm3.lm2` (version 3), `lm3-v2.lm2` (version 2), `lm3-v1.lm2` (version 1); `build-c.sh` (the crypto package from the repository);
  `build-test.sh` (a test program as a case); `tests-sha-sodium.sh`; `run-c.sh` (the probe folder as PROBES); `controls/`; `probes/d/`.
- In lmx-dev/libraries/crypto: `crypto.sources` (group D, five lines added) and `tests/sha256_vectors.lm2` (new).
