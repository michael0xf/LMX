# LM3 trial, report 5: runner v3 on kernel 218 (commit 05ae3c39d2)

Supersedes `REPORT-4.md` as the current state; the kernel 217 results of REPORT-4 are kept. The tool `/home/mtk/k3-tool` is built from
05ae3c39d (COMMIT), and the export of the same commit was built as `/tmp/k3-helper-lm3-218-20261225-218` (the 217 folder was removed after
its logs were kept in `evidence/`; 1 730 MiB freed).

Every probe gives the same stdout, stderr size and exit code on 218 as on 217 (REPORT-4, section 3).

## 1. Builds and tests on 218 (evidence: `evidence/driver-218.log`, `evidence/extra-218.log`, `evidence/case-lm3h-218-tool.out`)

- Runner v3 as `case-lm3h`: tool exit 0, tcc exit 0, BUILT.
- `sha256_vectors.lm2` (`case-sha256`): tool 0, tcc 0, BUILT, run exit 0 (the three digests match).
- Negative control, one wrong digest for "abc" (`case-sha256-broken`): run exit 3.
- `sodium_vectors.lm2` (`case-sodium`): tool 0, tcc 0, BUILT, run exit 0 (13 checks).

## 2. Probes on 218 (probes/d, `case-lm3h`; stderr empty in every run)

| Text | stdout | exit |
|---|---|---|
| N1.lm3 (bare `return:`) | a return: of this form is not interpreted yet | 1 |
| N2.path (missing path) | lm3: the file cannot be read | 1 |
| N3.lm3 (block `Other:` returns 7) | 7 | 0 |
| P1.lm3 (`c.puts`, return 1) | probe, then 1 | 0 |
| P2.lm3 (`c.printf`, return 1) | 5, then 1 | 0 |
| P3.lm3 (`Platform\path_out_count\read`, 26 bytes) | 26 | 0 |
| P4.lm3 (`c.malloc`, `c.free`) | 1 | 0 |
| P5.lm3 (`c.crypto_hash_sha256`, literal) | 1 | 0 |
| S1.lm2 (`c.crypto_hash_sha256`, variable) | 1 | 0 |
| J1.lm2 (cast to `@c.cJSON`) | a cast to this TYPE is not interpreted yet | 1 |
| J2.lm2 (`MessageValues.raw\object`) | a method whose group describes no integer result is not interpreted yet | 1 |
| C0.lm2 (control, returns 1) | 1 | 0 |
| P1.lm2 (control, `Calc\one()`) | 7 | 0 |
| K1.lm3 (`Platform\text\line`) | k1, then 1 | 0 |
| N4.lm3 (`c.strcmp`, not in doors) | a call of a function of C that the program's own text does not call this way | 1 |

## 3. Note on the refusal names

Opus's note of this day says that the refusals with names are in kernel 218. On this probe set they are not: N4's refusal is the generic
sentence above, and it does not name `c.strcmp`. The sentence is the one that `kernel/native_rows.lm2:509` gives. Recorded as it is; the
owner of the refusal text should say whether a name is meant to appear.

## 4. Gaps still open (for mac-sonnet, from Opus: N1, J1, J2 and a C call inside a cast)

- N1: a bare `return:`; J1: a cast to a C TYPE; J2: a pointer result of a method;
- a C call inside a cast, `(cast: (@char) c.malloc(n))`: no row; the declared form `x :@char c.malloc(n)` has one (`malloc "@char uint"`).
