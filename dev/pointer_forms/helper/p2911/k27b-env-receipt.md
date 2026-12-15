# K27b — the environment-variable channel: lmxtool (the tool) → l2trans.exe (the frontend)

Read-only census, 5 December 2026. Every claim as `file:line` + one-line quote. Paths relative to the repo root
`C:\Nyasha_Planet\LMX`; all files read in the working tree. ACTIVE generations per the task: frontend
`dev/pointer_forms/sonnet/s5/src/l2src/` (+ its base-stage modules in `dev/pointer_forms/sonnet/src/l2src/`, the
s5 tree is an overlay over that base), tool `dev/linux_bootstrap/sonnet/astra_port/`.

---

## 2(a) — every environment variable the FRONTEND reads

The frontend's complete env surface is 8 variables (grep `getenv("[A-Z0-9_]*")` over
`dev/pointer_forms/sonnet/s5/src/l2src/` — 14 call sites, all listed below). No other env read exists in the s5
tree (`grep -rno 'getenv(' dev/pointer_forms/sonnet/s5/src/l2src/` — only l2_frontend_emit.lm2 and
l2_frontend_core.lm2 hit; no `lmx_*` runtime module reads env there).

### L2_OS_TARGET — the target of `os:` blocks (`win` | `default`)

- Read + validated (CLI): `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:19461`
  `const: (char@: os_asked c.getenv("L2_OS_TARGET"))`; :19462-19463 refuses any word but `win`/`default`:
  `"l2trans error: L2_OS_TARGET names the target of os blocks: win or default, not %s\n"`.
- Read again at every branch selection (base-stage helper of the composed frontend):
  `dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:4105-4113`
  `fn: lm_compiler_os_target () int` … `const: (char@: asked c.getenv("L2_OS_TARGET"))` → 1 for `win`, 2 for
  `default`. Its contract comment :4101-4104: "It is the translator's own (lm_compiler_os_target_own) unless the
  environment names another in L2_OS_TARGET".
- Fallback when unset: `lm_compiler_os_target_own()` — `l2_frontend_helpers.lm2:4090-4098`: the `win:` branch
  `return: (cast: (int) (1))`, the `default:` (POSIX) branch `return: (cast: (int) (2))`. So unset = the host the
  translator was built for (win on Windows).
- Effect: `os:` branch pick — `s5/.../l2_frontend_emit.lm2:1908`
  `os_select_cell[0] := c.lm_compiler_os_branch_for(os_mask_cell[0], c.lm_compiler_os_target())`; the emitted L1
  gets an os-target guard (`:4044-4053` of the helpers, `lm_compiler_emit_os_target_guard`).
- Spec anchor: `docs/spec/implementation-notes.en.md:1562` "The target the branches of `os` blocks are selected
  for is named by the environment variable `L2_OS_TARGET` -- `win` or `default`; without it the target is the
  translator's own"; ru counterpart `docs/spec/implementation-notes.ru.md:1440`.

### L2_RUNTIME_ROOT — the prefix of the runtime headers the emitted L1 predefs

- Read: `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:19465-19467`
  `rt := c.getenv("L2_RUNTIME_ROOT")` / `if: rt != 0 && rt[0] != 0` / `rt_root_cell[0] := rt` (over `c.l2_rt_root`,
  bound at :19320 `const: (char@@: rt_root_cell (cast: (const: char@@) (@ c.l2_rt_root)))`).
- Fallback when unset (or empty): the generated root text of the frontend carries
  `const: @: char l2_rt_root "l2src/"` — emitted by the build program:
  `dev/pointer_forms/sonnet/s5/tools/build.lm2:4699` (`...\nconst: @: char l2_rt_root \"l2src/\"\n...`), same
  emission in `selfbuild/tools/build.lm2:4563`. Generated-root route: `astra_port/tools/build.lm2:4835-4843`
  (`fn: decl_l2_frontend_root` … `fn: main … return: lm_compiler_cli_main(argc, argv)`).
- Effect: every runtime predef in the emitted L1 is printed as `<rt_root><name>` —
  `s5/.../l2_frontend_emit.lm2:18269` (`predef: "%slmx_array_owned.h.lm1"`), :18272, :18304, :18307, :18310,
  :18315, :18318, :18323, :18335, :18346 (the big predef list ending `include: "<stdio.h>" "<stdlib.h>"`).
- Design record: `dev/l2src_sandbox/FABLE_GRAPH_ABI.txt:1508-1511` "l2_rt_root, read once in main from
  L2_RUNTIME_ROOT, default \"l2src/\". The ten emission sites now print it. Unset, the output is byte-identical
  to before."; :1526 "L2_RUNTIME_ROOT=stg/l1_baseline/l2src/ produces an L1 unit that the L1 …".

### L2_FAIL_MALLOC — inject the Nth allocation failure (test instrumentation)

- Read: `s5/.../l2_frontend_emit.lm2:19468-19469` `if: c.getenv("L2_FAIL_MALLOC") != 0`
  `fail_left_cell[0] := c.atoi(c.getenv("L2_FAIL_MALLOC"))` (cell bound :19321 to `c.l2_fail_left`).
- Fallback when unset: `fail_left` stays 0 — no allocation is made to fail.
- Guard: refused together with the other output/injection vars under `--check-only` (:19410-19411).

### L2_ALLOC_TRACE — write the allocation trace file

- Read: `s5/.../l2_frontend_emit.lm2:19470-19471` `if: c.getenv("L2_ALLOC_TRACE") != 0`
  `alloc_trace_cell[0] := c.fopen(c.getenv("L2_ALLOC_TRACE"), "wb")`; closed after the translation at :19497
  `c.fclose(alloc_trace_cell[0])`.
- Fallback when unset: no trace file is opened or written.
- Guard: :19410-19411.

### L2_ALLOC_LOG — write the one-line allocation summary (`n= free= live= fail_at= fail_kind= err=`)

- Read: `s5/.../l2_frontend_emit.lm2:19499-19506` `lg := c.getenv("L2_ALLOC_LOG")` … `af := c.fopen(lg, "wb")` …
  `c.fprintf(af, "n=%d free=%d live=%d fail_at=%d fail_kind=%d err=%d\n", ...)`.
- Fallback when unset: `lg = 0`, no summary file.
- Guard: :19410-19411.

### L2_COLON_WRITES — append one census row per structural Frame lowered as a write

- Read + consumed (base-stage module of the composed frontend; the s5 overlay has no own copy):
  `dev/pointer_forms/sonnet/src/l2src/l2_frontend_types.lm2:89`
  `const: (char@: out c.getenv("L2_COLON_WRITES"))` inside `lm_compiler_colon_write`; rows appended at
  :115-118 (`f := c.fopen(out, "ab")` … `c.fprintf(f, "%d\t%d\t%s\t%zu\t%zu\t%zu\t%zu\t%u\t%.*s\n", ...)`); the
  unreadable-file refusal at :120. Contract comment :61-84: "A Frame of any structural form … is one row of the
  file the environment names in L2_COLON_WRITES … Without the variable no row is written." (:84).
- Fallback when unset: `out = 0` → no row (:115 `if: out != 0 && out[0] != 0`).
- Guard: :19410-19411 of the emit file.

### L2_EXPR_PLACES_OUT — dump the expression-place sites (test-only)

- Read: `s5/.../l2_frontend_emit.lm2:18248`
  `if: c.lm_compiler_expr_sites_dump((cast: (const: char@) (c.getenv("L2_EXPR_PLACES_OUT")))) != 0` (a dump
  failure refuses the translation).
- Fallback when unset: the dump is a no-op success — `s5/.../l2_frontend_core.lm2:6450-6455`
  `fn: lm_compiler_expr_sites_dump (const: (char@: path)) int` … `if: path = 0 || path[0] = 0 return: 0`.
- Guard: :19410-19411.

### L2_PATH_FACTS — dump the receiving-path facts (test-only)

- Read: `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2:2706`
  `c.lm_compiler_path_facts_dump((cast: (const: char@) (c.getenv("L2_PATH_FACTS"))))` (dumped before the facts
  are released, :2703 comment "Dump before releasing either; never keep an ancestor cache.").
- Fallback when unset: no-op — `dev/pointer_forms/sonnet/src/l2src/l2_frontend_views.lm2:752`
  `fn: lm_compiler_path_facts_dump (const: (char@: path)) int` (null path writes nothing).
- Guard: :19410-19411.

### The combined `--check-only` refusal (all six output/injection vars)

- `s5/.../l2_frontend_emit.lm2:19410-19411`: "the check writes nothing and injects nothing" —
  `if: check_only != 0 && (c.getenv("L2_ALLOC_TRACE") != 0 || c.getenv("L2_ALLOC_LOG") != 0 ||
  c.getenv("L2_COLON_WRITES") != 0 || c.getenv("L2_EXPR_PLACES_OUT") != 0 || c.getenv("L2_PATH_FACTS") != 0 ||
  c.getenv("L2_FAIL_MALLOC") != 0)` → exit 1. A NEW var that asks the frontend for a file must join this list
  (design note for L2_STAGE_ROOT).

Adjacent (NOT the frontend, the runtime driver of a built program — listed for completeness):
`selfbuild/src/l2src/l2_driver.lm2:347` `const: (char@: path c.getenv("LMX_GRAPH_EVENTS_OUT"))` (graph-event
dump of the driver, dev/l2src_sandbox/l2_driver.lm2:341 same); `seed/c/driver.c:156900` is its generated C.

---

## 2(b) — every environment variable the TOOL (lmxtool) reads

Three variables, nothing else (grep over `dev/linux_bootstrap/sonnet/astra_port/` — only the sites below; the
os-layer modules named in the task read none).

### LM_CC, then CC — the C compiler of the recipe

- `dev/linux_bootstrap/sonnet/astra_port/tools/build.lm2:12-27` `fn: bld_cc () char@`:
  :13 `char@: configured c.getenv("LM_CC")`; :15-17 falls back to `c.getenv("CC")`; contract comment :9-11
  "LM_CC takes precedence over CC; empty values are unset … Overrides name one executable".
- Fallback when both unset: the host default — `astra_port/tools/lmxtool_methods.lm2:17-20` (win branch)
  `fn: os_build_default_cc () char@ return: "C:/Qt/Tools/mingw1310_64/bin/gcc.exe"`; POSIX branch
  `lmxtool_methods.lm2:473-475` `return: "gcc"`.
- Resolved to an absolute path before any child chdir: win by `SearchPathW` (`lmxtool_methods.lm2:29-60`,
  comment :28 "SearchPathW supplies the absolute path before os_run and executable hashing"), POSIX by a PATH
  walk — :533 `paths := c.getenv("PATH")` inside `os_find_program` (:522-560), comment :520-521 "execv
  deliberately does no PATH lookup. Resolve once in the parent, before child chdir".

### PATH — POSIX program search only

- `astra_port/tools/lmxtool_methods.lm2:533` `paths := c.getenv("PATH")` (the `default:` branch of `os:`, :457).
  The Windows branch never reads PATH (SearchPathW instead). Fallback: :534-535 `if: paths = 0 return: 0`
  (program "not found").

### The named os-layer modules read NO environment

- `grep getenv|putenv|setenv` over `astra_port/src/l2src/lmx_platform.lm2 lmx_process_deadline.lm2
  lmx_manager_running.lm2 lmx_manager_running_lane.lm2 lmx_clock.lm2` — exit 1, zero hits. These files are the
  clock/watchdog/lane door (`lmx_platform.lm2:1-9` "The native OS door for the clock and the one-operation
  watchdog"), `os:` block :10 with `win:` :11 and the POSIX branch later; no env access.
- `tools/replay.lm2` and `tools/suite.lm2` (astra_port): no getenv sites either.
- `astra_port/src/l2src/l2_frontend_lower.lm2` (the frontend module carried in the tool tree): the only
  "environment" hits are comments about source environments (:1716, :1750), no `getenv`.

---

## 2(c) — the SPAWN side: one function, two host bodies, environment always INHERITED

### The spawn function: `os_run` in `dev/linux_bootstrap/sonnet/astra_port/tools/lmxtool_methods.lm2`

One `os:` adapter block :11 with two branch bodies of one contract (comment :95-98: "The process contract: exe …
runs with argv[0 .. argc - 1] …, no shell, in cwd …, stdin from the null device, stdout and stderr to the files
out_path and err_path …, within timeout_ms …").

- Windows body: `os:` :11 → `win:` :12 → `fn: os_run` :99-244.
  - :168 `if: c.CreateProcessW(wexe, wcmd, 0, 0, c.TRUE, c.CREATE_NO_WINDOW | c.CREATE_SUSPENDED, 0, wcwd, si, pi) = 0`
    — the 7th parameter (lpEnvironment) is `0`: **the child inherits the tool's whole environment**. Suspended
    start + job object (:170-190, :215-241) only implement the tree stop at the timeout; they do not touch env.
  - The win branch includes `<windows.h>` :5 and `<stdlib.h>` :7 — `SetEnvironmentVariableW` and `putenv` are
    callable names today.
- POSIX body: `default:` :457 → `fn: os_run` :584-684.
  - :607 `pid := c.fork()`; :640 `c.execv(exe, list)` — `execv` passes no envp, so the child inherits the
    parent's `environ` as-is. A close-on-exec pipe (:598, :606, :641-644) reports a failed start as kind 1.
  - The POSIX branch includes `<unistd.h>` etc. :458-466 and `<stdlib.h>` :7 — `setenv`/`putenv` callable.
- Host selection is the L2 `os:` block syntax, compiled per platform — there is no runtime `#ifdef`; the
  frontend selects the branch by the translator's own target (`os_target_own`, helpers :4090-4098), the same
  mechanism `L2_OS_TARGET` can override (2(a)).

### Every child of the tool goes through this one function

- `astra_port/tools/build.lm2:75` — `res[0] := os_run(argv[0], argv, n, cwd, log_path, log_path, timeout_ms,
  detail)` inside `bld_step_t` (:30-108): the only executor of recipe steps. `bld_step` :110-113 is the 900 s
  wrapper.
- Callers: `lmxtool_methods.lm2:907`, :971, :1069 (the selftest child commands echo-args/echo-words/exit-with/…,
  comment :4-6); `astra_port/tools/replay.lm2:602` (replay of rows through a frontend, launched by
  `bld_frontend_launch` :594).
- `c.system()` is declared in the emitted libc ABI (`build.lm2:4896` `fn: system …`) but called NOWHERE in the
  tool sources (grep `c.system(` over astra_port/s5/selfbuild: zero hits). No other spawn path exists.

### What the children are

- The frontend: `build.lm2:270` `if: bld_step_t(rec, a, n + 3, src, lp[0], res, l2_timeout_ms) != 0` after
  `bld_frontend_launch(a, words - 4, fe)` :264 — the launch words come from the bundle's `launch.txt`
  (:115-141, `0 entry 0 --`, written at :4182 `c.fputs("0 entry 0 --\n", launch)`), the frontend's own args
  follow `--`; exe is `txt_path(out, "l2trans.exe")` :884.
- The backend `l1trans` :253-255, gcc :267-270 (`a[0] := gcc` via `bld_cc()` :232), the link steps :286-289
  (`bld_program_k`, :219-311); the built program runs through the driver `bld_run` :328-337
  (`a[2] := "entry"`).

### Is there a set/put-env function today? NO.

- `grep -rni "putenv|setenv|SetEnvironmentVariable|environ"` over `dev/linux_bootstrap/sonnet/astra_port/` and
  `tools/` — zero functional hits (only comments about "source environments", e.g. `build.lm2:4709`).
- The emitted libc ABI for generated programs declares `getenv` only — `build.lm2:4896`
  `"fn: getenv (const: @(char name)) @: char\n…"` (inside `decl_libc_abi`, :4889-4899); no `putenv`/`setenv`
  declaration anywhere in the L1/L2 glue.
- So: **env passing to children is supported only by inheritance** (both hosts). To hand L2_STAGE_ROOT to its
  children the tool would call the C function directly — the `c.` receiver emits the C name verbatim and the C
  compiler resolves it against the part's includes (evidence: `c.SearchPathW` :43, `c.GetFileAttributesW` :46,
  `c.CreateProcessW` :168 are declared in no `decl_*` list of `build.lm2` — grep for `SearchPathW` there: zero
  hits; they come from `<windows.h>` :5). On POSIX `putenv`/`setenv` resolve from `<stdlib.h>` :7; on Windows
  `SetEnvironmentVariableW` from `<windows.h>` :5 (or `_putenv_s` from `<stdlib.h>`). One call before the
  `os_run` of each child (or once, before the recipe) reaches all of them.

---

## 2(d) — the other children share the same environment; would gcc see L2_STAGE_ROOT?

Yes. gcc (`bld_cc`), the backend (`l1trans`), the link steps and the built programs all spawn through the same
`os_run` (`build.lm2:75`; `bld_program_k` :219-311 runs them in one recipe), and both host bodies inherit the
parent environment (`lmxtool_methods.lm2:168` lpEnvironment=0; :640 execv). A global `putenv("L2_STAGE_ROOT=…")`
in the tool therefore reaches gcc too.

- gcc itself ignores `L2_*` names — harmless for the compile/link steps.
- Places where the leak could matter:
  1. A nested tool. The recipe builds a new tool and runs it (`build-self` → `lmxtool-tool.exe`; driver runs
     `exe 0 entry N`, `build.lm2:328-337`), and a tool build inside a tool build (the s5 quick flow reuses the
     outer tool) would inherit L2_STAGE_ROOT silently — the same channel `LM_CC` already uses
     (`prepare_resume.py:374` passes `LM_CC` down through env_overrides). Today nothing reads L2_STAGE_ROOT, so
     the leak is latent, not harmful.
  2. The `--check-only` guard list (`s5/.../l2_frontend_emit.lm2:19410-19411`): if L2_STAGE_ROOT makes the
     frontend write a file, it belongs in that refusal list, exactly like the six names there.
  3. The lmx-dev service composes the child env itself (`tools/lmx_dev/runner.py:292` `env = os.environ.copy()`
     + config `environment`) and refuses output-asking vars for checks (`:309-310`, `OUTPUT_ENV` :62) — a new
     output var would be added to that tuple too. The service is a separate (Python) spawn channel from the
     tool; it does not go through `os_run`.
  4. The built programs' driver reads `LMX_GRAPH_EVENTS_OUT` (`selfbuild/src/l2src/l2_driver.lm2:347`) — a
     different name; no clash with an L2_STAGE_ROOT putenv.
- Script-side harnesses already scope env per invocation and would stay unaffected:
  `tools/l2_harness.ps1:1134-1146` `Invoke-WithEnv` "the variables are set for what the block runs -- one
  translator invocation -- and restored after it, failed or not".

---

## 3 — L2_RUNTIME_ROOT and L2_OS_TARGET: who writes them, when, why

### L2_RUNTIME_ROOT writers

| where | when | purpose |
|---|---|---|
| `tools/lmx_dev/configure.py:38` — `"environment": {"L2_RUNTIME_ROOT": "l2src/"}` | every operation the lmx-dev service runs (`tools/lmx_dev/runner.py:292-296` merges it over `os.environ.copy()`) | explicit but byte-equal to the built-in default; pins the env the receipt hashes (`runner.py:298` environmentHash) |
| `dev/mixa_sandbox/**/run_mixa_l2_parity.ps1:298` and `:345`; `run_mixa_app_controller_l2_parity.ps1:242`; `run_mixa_app_panel_l2_parity.ps1:273`; `run_mixa_app_win32_l2_parity.ps1:233`; `run_mixa_audio_mp3_l2_parity.ps1:195`; `run_mixa_backend_ctors_win32_l2_parity.ps1:168` (mirror copies under `helper_probe/`) — `$env:L2_RUNTIME_ROOT = "stg/l1_baseline/l2src/"` | the mixa parity runners, before the `.lm2 → .lm1` step (:281 comment "L2_RUNTIME_ROOT must be set before THIS call") | translate consumers that live OUTSIDE `stg/l1_baseline`, whose predefs must reach the baseline runtime tree; mechanism doc `lib_l2_runtime_support.ps1:54-58` |
| `dev/l2src_sandbox/FABLE_GRAPH_ABI.txt:1508-1526, 1722` | design record (2026-09) | why the var exists: the emitter hardcoded `l2src/` in ten predef sites; `l2_rt_root` + env makes the consumer's own root possible; "Unset, the output is byte-identical to before" |

Nobody in the tool or the s5 build scripts writes it: `dev/leaf_writer/opus/l1/start_pf_s5.sh`,
`quick_s5.py`, `lw_build.sh`, `tools/build_from_seed.sh` (only `export LMX_SEED_TARGET` at :38) and the tool
sources itself — no `L2_RUNTIME_ROOT` string. In the normal s5 flow the frontend always runs on the built-in
`"l2src/"` (fallback above, 2(a)).

Frontend behavior when unset: `l2_rt_root` keeps `"l2src/"` (`s5/.../l2_frontend_emit.lm2:19465-19467` overrides
only for a non-empty value; default emitted at `s5/tools/build.lm2:4699`), so the emitted predefs are
`l2src/lmx_*.h.lm1` (:18269-18346).

### L2_OS_TARGET writers — all set `"default"`, all for POSIX-target (cross) runs

| where | when | purpose |
|---|---|---|
| `dev/linux_bootstrap/sonnet/cross_target_probe.sh:32-33` (`export L2_OS_TARGET=default`, echoed at :33) | probe p1 of a finished Windows stage | generate the POSIX C of the recipe phases on a Windows host (comment :3-5: "The frontend selects the branches of `os:` blocks by L2_OS_TARGET=win|default") |
| `dev/linux_bootstrap/sonnet/cross_target_phases.sh:18` | the next phases (build-self, build-frontend-host) on the probe stage | same; comment :4 "The Windows host cannot compile or link POSIX code, so a phase ends at its C compiler or linker" |
| `dev/linux_bootstrap/sonnet/lnx_phase_again.sh:18` | re-run of the POSIX phases into new folders | same (:4 comment) |
| `dev/linux_bootstrap/sonnet/lnx_port_probe.sh:30` (`unset L2_OS_TARGET`) and `:34` (`export …=default`) | A: baseline phases with the translator's own target (win), B: the same with `default` | compare both targets from one script (:6 comment) — the only place that CLEARS the var |
| `dev/linux_bootstrap/astra/build_recovery_tool.py:279` (`env["L2_OS_TARGET"] = "default"`) | recovery replay of a Linux-target build | reproduce the original POSIX-target environment |
| `dev/linux_bootstrap/astra/prepare_resume.py:374` (`"env_overrides": {"LM_CC": cc, "L2_OS_TARGET": "default"}`) and `:378` (writes the resume script `export LM_CC=…; export L2_OS_TARGET=default`) | resume note for a stopped Linux build | pin the cross-target env of the resumed run |
| `dev/linux_bootstrap/astra/seed_frontend.py:161` | Linux seed frontend generation | translate the seed for the POSIX target |
| `dev/linux_bootstrap/runtime_contract/run.py:149` (`environment["L2_OS_TARGET"] = "default"`), `:154` (records it in the receipt) | the runtime-contract run | build/run the contract program for POSIX |

Docs that state the channel: `dev/linux_bootstrap/sonnet/WSL-BUILD.md:9` ("The frontend translates for a target:
`L2_OS_TARGET=win|default`"), :12, :28, :42; `selfbuild/README.md:764,775`; the spec note
`docs/spec/implementation-notes.en.md:1562` (+ `implementation-notes.ru.md:1440`).

Frontend behavior when unset: the translator's own target — 1 (win) on a Windows-built frontend, 2 (default) on
a POSIX-built one (`dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:4090-4098`); a value other than
`win`/`default` is refused at the CLI (`s5/.../l2_frontend_emit.lm2:19462-19463`).

The TOOL never sets either variable: no `L2_OS_TARGET`/`L2_RUNTIME_ROOT` string exists anywhere under
`dev/linux_bootstrap/sonnet/astra_port/` (grep: only the WSL script hits outside the tool tree). Normal Windows
s5 builds set neither — the frontend runs with its own target (win) and root (`l2src/`).

---

## Bottom line for the L2_STAGE_ROOT design

- **Spawn function(s):** one — `os_run` in `dev/linux_bootstrap/sonnet/astra_port/tools/lmxtool_methods.lm2`
  (win body :99-244 ending `CreateProcessW` :168 with lpEnvironment=0; POSIX body :584-684, `fork` :607 +
  `execv` :640). Every child (frontend `l2trans.exe`, backend `l1trans`, gcc, links, replay runs, selftest
  children, built programs through `bld_run`) goes through it; `build.lm2:75` is the recipe executor.
- **Env passing to children is already supported — by inheritance only.** There is no custom-environment
  parameter on `os_run`, and no `putenv`/`setenv`/`SetEnvironmentVariable` call or declaration exists anywhere
  in the tool sources (the libc ABI declares `getenv` alone, `build.lm2:4896`). The tool would add one C call
  (`putenv`/`_putenv_s` from the already-included `<stdlib.h>`, `lmxtool_methods.lm2:7`; `SetEnvironmentVariableW`
  from `<windows.h>` :5) — the `c.` receiver needs no new declaration list (win32 names resolve the same way).
  Because the inheritance is global, a putenv before the recipe reaches gcc and any nested tool as well (harmless
  today; see 2(d) for the two places that need attention: the `--check-only` guard list and lmx-dev's
  `OUTPUT_ENV`).
- **Full var list.**
  - Frontend (l2trans.exe) reads: `L2_OS_TARGET`, `L2_RUNTIME_ROOT`, `L2_FAIL_MALLOC`, `L2_ALLOC_TRACE`,
    `L2_ALLOC_LOG`, `L2_COLON_WRITES`, `L2_EXPR_PLACES_OUT`, `L2_PATH_FACTS` — 8, complete for the s5
    generation (its base-stage modules included).
  - Tool (lmxtool.exe) reads: `LM_CC`, `CC`, `PATH` (POSIX branch only) — 3, complete.
  - Adjacent, not part of this channel: the runtime driver of a built program reads `LMX_GRAPH_EVENTS_OUT`
    (`selfbuild/src/l2src/l2_driver.lm2:347`); the lmx-dev service reads/writes none itself but forwards
    `os.environ` + config `environment` to its operations (`runner.py:292-296`).
