# LM3 trial, report 3: runner v2 and the true list (kernel 217)

SUPERSEDED by `REPORT-4.md`: its refusal of direct C calls came from the text not being owned by the program; runner v3 (moveField into its own
Structure) makes those calls run. The table of v2 stands for v2 only.

Supersedes `REPORT-2.md`. Its table of the direct calls holds for v1. Its reading of the Thread arena as the way to unlock
direct C calls does not hold (section 2). Every number below is from a file in `probes/c/`, `probes/a/`, `probes/b/`, or from
a line of the kernel that is named.

## 1. The runner v2

`lm3.lm2` (v2): the graph is built as the kernel tests build it (`Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())`,
then `L1Graph\arena_bytes_count_refusal\read`), the graph's parent is set as before, and a method `doors` (never run from
`start\run`) calls once each C function the scripts need.

- `case-lm3c3` (v2 without the crypto line): built, tool exit 0, TinyCC exit 0. Its rows: scanf, free, fflush, memcmp, strstr,
  puts, printf, fopen, fread, fwrite, fclose, strlen, snprintf (15 rows).
- `case-lm3c2` (v2 with the crypto line): TinyCC fails with `undefined symbol 'crypto_hash_sha256'`. `lmx-dev/libraries/crypto/
  crypto.sources` lists no hash source, and no file in that package mentions `crypto_hash`. The vendor tree does have them
  (`crypto_hash/sha256/hash_sha256.c`, `crypto_hash/sha256/cp/hash_sha256_cp.c`). That is a fix for the owner of the crypto package.

## 2. The probes (case-lm3c3; stderr was empty in every run)

| Text | Observed | Exit |
|---|---|---|
| N1 `return:` with no expression | `a return: of this form is not interpreted yet` | 1 |
| N2 a missing path | `lm3: the file cannot be read` | 1 |
| N3 only a block `Other:` whose run returns 7 | `7` | 0 |
| P1 `c.puts("probe")` | `a call of what is not one method of the program is not interpreted yet` | 1 |
| P2 `c.printf("%d\n" 5)` | same call sentence | 1 |
| P3 `Platform\path_out_count\read` of the 26-byte file | `26` (under v1 it was refused) | 0 |
| P4 `c.malloc`, `c.free` | same call sentence | 1 |
| P5 `c.crypto_hash_sha256` (no crypto in c3) | same call sentence | 1 |
| S1 sha256 of `abc` | same call sentence (c2 did not link) | 1 |
| J1 `(cast: (@c.cJSON) 0)` | `a cast to this TYPE is not interpreted yet` | 1 |
| J2 `MessageValues.raw\object("...")` | `a method whose group describes no integer result is not interpreted yet` | 1 |
| C0 main returns 1 | `1` | 0 |
| P1b group `Calc` method `one` returns 7; main returns `Calc\one()` | `7` | 0 |
| K1 `Platform\text\line("k1")` then return 1 | `k1` then `1` | 0 |

## 3. Why direct C calls are refused

- The sentence is raised at `lmx-dev/kernel-3/kernel/native_rows.lm2:325-326` (the `c_made` branch) when
  `Interpreter\frame_top_to_int\owned(...) = 0`. A text given from outside is given its parent and is no cell of it
  (`interpreter.lm2:3541`), so its frame is not owned.
- The kernel's own test `lmx-dev/kernel-3/tests/c_call_strcmp.lm2` passes that exact sentence as the expected words of its
  `c.strcmp` call (its line 39, read in full). The test asserts the refusal.
- So the premise that the Thread-arena graph unlocks direct C calls from a text is not borne out by the probes or by that test.
  Whether that is the intended state of kernel 217 is for Opus to decide.
- Compiled programs do reach C. The runner prints its answer with `c.printf` in compiled code (every run above printed its
  answer that way), and the `doors` method compiles and links.

## 4. The true list (kernel 217, from an interpreted text, through runner v2)

Can:
- literal returns (C0);
- calls of methods of the text's own groups, and their arithmetic (P1b, case-arith);
- kernel methods by name whose results are text or integers: `Platform\path_out_count\read` (P3: 26), `Platform\text\line` (K1);
- the entry is the last method of the last group; no `main` block is needed (N3).

Cannot:
- direct `c.*` calls from a text (the `c_made` refusal above; the kernel's test expects it);
- casts to a C TYPE (J1);
- methods whose result is a pointer (J2);
- a bare `return:` (N1);
- sha256 (a C call, and no hash source in the crypto package).

## 5. What this means for the trial

File read and output are reachable from an interpreted text. Not reachable: sha256 (C only), string search (C only), integer
text (C only), and the JSON parse (its result is a pointer). So as an interpreted text the trial stays blocked on sha256, string
search and JSON. The compiled route reaches all of them once the crypto package has its hash source.

## 6. Gaps to pass on

- N1 (`return:` with no expression), J1 (cast to a C type), J2 (pointer results): mac-sonnet.
- The missing hash source in the crypto package: its owner.
- Direct C calls from texts: the kernel's design, which its own test expects to refuse. For Opus.
