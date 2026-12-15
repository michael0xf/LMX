# battery-win-s515r2, item 3-d96-hosted — the D-96 fixture on the hosted route (native and forced), Windows + Linux

helper, 5 Dec 2026. Request ID: CODER-HELPER-CORPUS-MIGRATION-20261204-13.
FACTS ONLY. Raw logs: `build2\coder-probes\win-battery-logs\d96\`
(untracked; `win-*` = Windows legs, `lin-logs\*` = Linux legs, `probes\` =
the (iii) sources, `crlf-win\`, `crlf-linux\` belong to item 4).

## The stage and its l1trans (the record checked FIRST, as asked)

Stage `build2\opus-lw\stage-win-s5-15-r2\`, built 5 Dec 2026 ~11:10–11:30.

- `opus-win-s5-15-r2-feh01\l2trans.exe` sha256
  `d31494fdd94de59ac75c4dcfb80e88a11b28919ddc74847ddddfbfdd9fdf39c4`
  (= the stated `d31494fd`).
- `opus-win-s5-15-r2-feh01\l1trans.exe` sha256
  `f0a0f90523d0aae11eaecd9b86cf484ab6d1c80fbebb8e9629e4109897afa443`
  (= the stated `f0a0f905`). WHICH BUILD STEP PRODUCED IT (feh01
  `record.txt` lines 387–401): the SEED l1trans
  (`build2\seed-build\seed-b929b387027f\opus-seed-feh01\l1trans.exe`)
  translated the stage source `feh01\backend-source.lm1` → `feh01\backend.c`
  (line 387, 11:21), then the pinned mingw gcc
  `C:\Qt\Tools\mingw1310_64\bin\gcc.exe -pipe -std=c99 -O0 -Wall -Wextra …
  -I <stage>\headers backend.c -o l1trans.exe` (line 393), `out f0a0f905…`
  (line 397). **VERDICT: coder is right — this l1trans IS A BUILD PRODUCT
  of stage-win-s5-15-r2 (5 Dec, 11:21), translated by the seed backend and
  compiled by the pinned gcc; it is NOT the 2-Dec generation** (the pinned
  `bin\l1trans.exe` of item 3 is `601d350e…`). Its source
  `backend-source.lm1` predefs `l1src/parser.lm1` and imports the
  os-selected platform backend (`l1_backend_platform_win` on win).
- Runtime `opus-win-s5-15-r2-rt02\driver.o` sha256
  `4516e0821e958737dd78307a0613c7aa7bbfeb429f0eec6c8ebc9ec0d657e382`.
- libc: `opus-win-s5-15-r2-rt01/rt02` carry NO `l2_libc.o`; only feh01 has
  it — `feh01\l2_libc.o` sha256
  `af9fdae33655f8e6235310720787102921450f0f88f9b7bb2f365d372f553d37`,
  byte-equal to the seed's `l2_libc.o` the tool01 record links against
  (`in af9fdae3… seed-b929b387027f/opus-seed-feh01/l2_libc.o`). Used here.
- The stage's own product-link form (graph02 `record.txt` line 156), which
  the legs below copy: `gcc <prog>.o rt02\driver.o feh01\l2_libc.o
  -Wl,--strip-debug -o <prog>.exe` — no `-pthread`, no `-lshell32 -lbcrypt`
  on this route (the tool01 link adds `-lshell32 -lbcrypt`; the product
  route does not; no undefined references appeared).
- The frontend: `opus-win-s5-15-r2-graph02\graph_trans-prod.exe` sha256
  `a198b95ed688bcae7ac87eafa52a0d346cd4862eafcf6187d14d61e580c66059`
  (= the `a198b95e` of battery item 1).
- gcc: `C:\Qt\Tools\mingw1310_64\bin\gcc.exe` (mingw 13.1.0). Linux side:
  stage `/opt/apps/LMX/build2/opus-lw/stage-linux-s5-17`, feh01 l1trans
  `8e0f1ffc…`, graph02 `graph_trans-prod.exe` `ef79a15c…`, rt02 driver.o
  `cd5e38e4…`, feh01 l2_libc.o `6d3ac83b…`, `/usr/bin/gcc` (Ubuntu
  11.4.0), the run_one.sh flags of battery-str10/item6 (`-pthread` kept on
  Linux; the product link with `-pthread -Wl,--strip-debug`).

Recipe per leg = battery-str10/item6 `run_one.sh`, cwd of emit-check and
l1trans = the stage's `src\`:

```
graph_trans-prod.exe 0 entry 0 -- emit-check <SRC> <OUT>\p.lm1 native|forced 1
feh01\l1trans.exe <OUT>\p.lm1 <OUT>\p.c
gcc -pipe -std=c99 -H -O0 -DLMX_OBSERVE_WALK=0 -Wall -Wextra
  -Werror=implicit-function-declaration -Werror=implicit-int
  -Werror=incompatible-pointer-types -Werror=discarded-qualifiers
  -I <stage>\headers --param ggc-min-heapsize=16384 --param ggc-min-expand=20
  -Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch
  -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped
  -Dlmx_merge_owned=l2_driver_merge_owned
  -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned
  -Dlmx_merge_used_owned=l2_driver_merge_used_owned
  -Dlmx_service_post=l2_driver_service_post -c p.c -o p.o
gcc p.o rt02\driver.o feh01\l2_libc.o -Wl,--strip-debug -o p-prod.exe
p-prod.exe 0 entry 0
```

## (i) `dev\l2src_sandbox\tests\entry_puts_triple_fence4.lm2` as-is

Source (verbatim, without the two leading `#` comment lines):

```
c.puts(""""hello"""")
sendMessage: exit(exit_code: 7; stdout: ""; stderr: "")
return
```

Windows native leg (`win-i-fence4\`): emit-check exit 0 (`emit.log`:
`l2_eternal_driver: 42 checks, 0 roots`) · l1trans exit 0 · gcc -c exit 0 ·
gcc link exit 0 · **run exit 1**.

run.log (FULL verbatim):

```
GRAPH-BEFORE-BEGIN
L2:
    c.puts: """"hello""""
    sendMessage:
        exit:
            exit_code: 7
            stdout: ""
            stderr: ""
        end: exit
    end: sendMessage
    return
end: L2
GRAPH-BEFORE-END
GRAPH-AFTER-BEGIN
L2:
    c.puts: """"hello""""
    sendMessage:
        exit:
            exit_code: 7
            stdout: ""
            stderr: ""
        end: exit
    end: sendMessage
    return
end: L2
GRAPH-AFTER-END
FAIL [exit] the launch's exit code is the expected one: R0's exit letter, or its success
l2_eternal_driver: exit 1, expected 0
l2_eternal_driver: 1 failed of 42
```

run.err (FULL verbatim): `lmx: R0 was stopped: its turn failed`

The graph is UNCHANGED before→after: nothing executed, no `hello` printed.
A root-door stop — recorded as a fact, per the task NOT a failure of the
point.

Windows FORCED leg (`win-i-fence4-forced\`): emit-check 0 · l1trans 0 ·
gcc -c 0 · link 0 · **run exit 1**, same stdout shape (graph unchanged),
stderr `lmx: R0 was stopped: its turn failed`.

Linux s5-17: native leg (`lin-logs\lin-i-fence4-NATIVE\`) and forced leg
(`lin-logs\lin-i-fence4-FORCED\`): every step exit 0, **run exit 1**,
stderr `lmx: R0 was stopped: its turn failed`, graph unchanged. IDENTICAL
to Windows.

## (ii) `dev\l2src_sandbox\tests\entry_puts_hello.lm2` as-is

Source: `c.puts: "Hello"` + the same sendMessage/return.

Windows native (`win-ii-hello\`): emit-check 0 · l1trans 0 · gcc -c 0 ·
link 0 · **run exit 1**; run.log = the same GRAPH-BEFORE/AFTER shape with
`c.puts: "Hello"`, the same FAIL [exit] lines; run.err
`lmx: R0 was stopped: its turn failed`. Windows forced
(`win-ii-hello-forced\`): all steps 0, **run exit 1**, same R0 stop.
Linux (`lin-logs\lin-ii-hello-NATIVE`, `lin-ii-hello-FORCED`): all steps
0, **run exit 1**, same R0 stop. IDENTICAL to Windows. No `Hello` printed
on any leg of either host.

## (iii) the fence4 VALUE in the compiled-image shape that executed in battery-str10/item6

item6's executing shape (its `logs\str3c_fence4\forced\run.log`) is the
Observed/main shape of `strings2-cases\str3c_fence4.lm3`; its `n=5` print
is the driver's GRAPH-AFTER dump of the Observed record (`int: n 5`), exit
0. Attempts to hold the fence4 VALUE `hello` (not its length) in that
shape — sources kept in `d96\probes\`, refusals verbatim:

- **a1 — a `[5]char` field in the Observed record**
  (`probes\d96_observed_array.lm2`: `(
    Observed:
        [5]char: s 0 0 0 0 0
)` … `shared\Observed\s := """"hello""""`): REFUSED at the graph build on
  BOTH hosts. Windows `win-iii-observed\check1.err`: `graph: build
  answered 2`, check exit 1. The declaration ALONE is refused too
  (`probes\d96_observed_array_decl_only.lm2`: same `graph: build answered
  2`) — so the `[5]char` field cannot sit in the Observed record at all.
  Linux `lin-logs\lin-iii-a1`: emit-check exit 1, `graph: build answered
  2`. Identical.
- **a2 — a `[]char` field in the Observed record, the admission form**
  (`probes\d96_observed_slice.lm2`: `(
    Observed:
        []char: s
)` … `shared\Observed\s := """"hello""""`): the graph build PASSES (`check`
  exit 0 on Windows). Windows NATIVE emit REFUSES it:
  `win-iii-a2-native\emit.err`: `graph: emit answered 2`, emit-check exit
  1 (the partial `p.lm1` it leaves links to undefined `l2_program_build`
  — the LD.err is kept; it is an artifact of the refused emit, not a leg).
  Windows FORCED emits and runs (`win-iii-a2-forced\`): all steps 0, **run
  exit 1**, stderr `lmx: R0 was stopped: its turn failed`, and the
  GRAPH-AFTER Observed record is UNCHANGED — `Observed: ([]char: s [])`.
  Linux forced (`lin-logs\lin-iii-a2-forced\`): identical — run exit 1,
  R0 stopped, `([]char: s [])`.
- **a3 — int places holding the decoded bytes**
  (`probes\d96_observed_ints.lm2`: five `int: c0..c4` fields; body
  `s: [5]char 0 0 0 0 0` · `s := """"hello""""` · five element reads into
  the Observed ints): emits in BOTH modes on BOTH hosts; every leg stops
  at the root door. Windows native (`win-iii-a3-native\`) run exit 1,
  forced (`win-iii-a3-forced\`) run exit 1; Linux forced
  (`lin-logs\lin-iii-a3-forced\`) run exit 1; stderr everywhere
  `lmx: R0 was stopped: its turn failed`; the AFTER dump keeps all
  `c0..c4 0`.
- **a3b — isolation of the series→array assignment**
  (`probes\d96_observed_ints_assign_only.lm2`: `s: [5]char …`, `s :=
  """"hello""""`, `shared\Observed\n := length(s)`): Windows forced run
  exit 1, R0 stopped (`win-iii-a3b-forced\`) — the assignment alone stops
  the forced interpreter.
- **a3c — isolation of the element read, ordinary quoted**
  (`probes\d96_observed_ints_elem_only.lm2`: `chars: [3]char …`,
  `chars := "abc"`, `n := length(chars)`, `a0 := chars[0]`): Windows forced
  run exit 1, R0 stopped (`win-iii-a3c-forced\`).
- **control — the exact item6 source** (`strings2-cases\str3c_fence4.lm3`,
  `probes\` copy): Windows FORCED (`win-iii0-probe-forced\`): all steps 0,
  **run exit 0**, and the AFTER dump carries the decoded length:

```
    Observed:
        int: n 5
    end: Observed
    :=: ((shared \ Observed) \ n) (length """"hello"""")
end: main
main:
```

  Linux forced (`lin-logs\lin-iii0-probe-FORCED\`): identical — run exit
  0, `int: n 5`. The Windows hosted route REPRODUCES item6's forced
  observation of the D-96 fence4 length.

### Summary of punkt 1

- (i) and (ii) stop at the root door on BOTH hosts, in BOTH emit modes —
  8 of 8 legs `run exit 1`, stderr `lmx: R0 was stopped: its turn failed`,
  the graph dumps unchanged, no print.
- The fence4 VALUE `hello` (not its length) was observed NOWHERE: strings
  cannot sit in the Observed record as `[5]char` (build answer 2), a
  `[]char` field builds but the native emit refuses it (emit answer 2) and
  the forced run stops at the R0 door with the field still empty; copying
  the series into a char array, and the element reads, all stop the forced
  interpreter as well.
- What IS observed on the hosted route (both hosts, forced): the item6
  control `str3c_fence4.lm3` — exit 0, `int: n 5`.
- Decision rule applied: (i)+(ii) stopped at the root door on BOTH hosts →
  the observation gives (iii), and the FIXTURE FILE gets the (iii) form
  (the Observed/main shape). The fixture edit is NOT mine — recorded, and
  stopped.
