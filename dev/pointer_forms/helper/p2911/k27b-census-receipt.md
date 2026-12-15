# k27b — census: how the tool (lmxtool) invokes the frontend (l2trans.exe)

READ-ONLY census for the L2_STAGE_ROOT design. Every claim is `file:line` + a one-line quote.
Checked out 5 Dec 2026; the Windows checkout `C:\Nyasha_Planet\LMX` and the Linux build host
`/opt/apps/LMX` (via wsl.exe) for receipt ground truth. No builds, no MCP calls.

## 0. Active copies

- ACTIVE `tools/build.lm2` = `dev/linux_bootstrap/sonnet/astra_port/tools/build.lm2` (7990 lines).
  Overlay order: `start_pf_s5.sh:63` — "if [[ -z ${LW_EXTRA_OVERLAY+x} && $LW_HOST == linux ]]; then
  LW_EXTRA_OVERLAY=dev/linux_bootstrap/sonnet/astra_port; fi", laid LAST at :86-67
  ("for d in ${LW_EXTRA_OVERLAY:-}; do ... EXTRA_ARGS="$EXTRA_ARGS $X/$d"; done" — astra is the last
  overlay argument); `overlay_tree.py:44-47` writes every later overlay file over the tree
  ("(out / rel).write_bytes(f.read_bytes())") — the LAST overlay wins, so astra shadows the s5 copy.
- s5 copy `dev/pointer_forms/sonnet/s5/tools/build.lm2` (7876 lines); that directory holds build.lm2 ONLY
  (`ls dev/pointer_forms/sonnet/s5/tools/` → build.lm2), so suite/replay/dispatch have no s5 copies.
- tree1c copy `dev/leaf_writer/opus/l1/tree1c/tools/build.lm2` (shadows nothing, shadowed by s5/astra).
- `suite.lm2` and `replay.lm2`: astra copies are line-identical to `selfbuild/tools/` copies
  (suite bld_program_k sites 385/504/521/567/629/1040 in both; replay_one 585/602 in both).
- Header rule, both copies: `build.lm2:2` — "A program is built in a stage S (cwd S/src, its headers in
  S/headers) of the repository R".

## 1. The spawn machinery (what actually creates the child)

All tool steps funnel through `bld_step_t` (`build.lm2:46`) → `os_run`:

- `build.lm2:75` — `res[0] := os_run(argv[0], argv, n, cwd, log_path, log_path, timeout_ms, detail)`.
- `bld_step` = the same with a 900 s bound: `build.lm2:106-108`
  ("return: bld_step_t(rec, argv, n, cwd, log_path, res, 900000U)").

`os_run` lives in `tools/lmxtool_methods.lm2` (ACTIVE copy `dev/linux_bootstrap/sonnet/astra_port/tools/lmxtool_methods.lm2`):

- Windows branch, definition `lmxtool_methods.lm2:99`
  ("fn: os_run (char@: exe; char@@: argv; int: argc; char@: cwd; ...)" — comment :92-98: "exe (a path,
  no search) runs with argv[0 .. argc - 1] ... no shell, in cwd (0: this process's)").
  The spawn call is `CreateProcessW`, `lmxtool_methods.lm2:168`:
  `c.CreateProcessW(wexe, wcmd, 0, 0, c.TRUE, c.CREATE_NO_WINDOW | c.CREATE_SUSPENDED, 0, wcwd, si, pi)`
  — the 7th argument (lpEnvironment) is `0`: **the child inherits the tool's environment block**; the cwd
  is `wcwd := os_native(cwd)` (:127). argv is flattened to one command line by `win_cmdline` (:104).
- POSIX branch, definition `lmxtool_methods.lm2:584` ("The process contract of the win branch, by fork
  and execv" :581-583). `c.fork()` at :607; the child does `c.chdir(cwd)` :615 and
  `c.execv(exe, list)` :640 — **execv inherits the parent's environ** (no envp parameter).
- Job/tree handling around the child: win `lmxtool_methods.lm2:157, 182, 190, 201, 214-224`
  (CreateJobObjectW, AssignProcessToJobObject, WaitForSingleObject, TerminateJobObject); posix
  `:614` (setpgid) and `:654-676` (waitpid loop, kill(0 - pid, SIGKILL)).

**Environment state of the tool today:** the tool READS the environment only
(`build.lm2:13` `c.getenv("LM_CC")`, `:16` `c.getenv("CC")`; `lmxtool_methods.lm2:533`
`paths := c.getenv("PATH")`). There is NO `setenv`/`putenv`/`SetEnvironmentVariable` anywhere in the
tool sources (grep over `dev/linux_bootstrap/sonnet/astra_port/tools/*.lm2` and
`selfbuild/tools/*.lm2` finds none). Consequence for the design: to pass L2_STAGE_ROOT the tool must
either (a) set it in its OWN process before `os_run` (needs new win: SetEnvironmentVariableW, posix:
setenv bodies), or (b) grow an environment parameter on `os_run` (CreateProcessW lpEnvironment /
execve envp). Nothing else changes: cwd is already an explicit `os_run` argument on both hosts.

Python-side precedent (the lmx-dev MCP, not the tool): `tools/lmx_dev/runner.py:292-297`
("env = os.environ.copy(); for key, value in config.get(\"environment\", {}).items(): ... env[key] = fmt(value)"),
`tools/lmx_dev/process.py:90` (`subprocess.Popen(argv, cwd=cwd, env=env, ...)`);
`runner.py:62` — "OUTPUT_ENV = (\"L2_ALLOC_TRACE\", \"L2_ALLOC_LOG\", \"L2_COLON_WRITES\",
\"L2_EXPR_PLACES_OUT\", \"L2_PATH_FACTS\", \"L2_FAIL_MALLOC\")" — env names the frontend already reads.

## 2. SECTION 1 — census of every frontend invocation by the tool

Every tool step takes cwd as an explicit argument. EVERY frontend step of build.lm2/suite.lm2 uses
cwd = `<stage>/src`, where `src := txt_path(stage, "src")` is defined at 14 sites:
`build.lm2:231, 854, 1134, 2264, 2501, 3900, 3962, 4030, 4089, 4459, 4573, 4908, 7695`
(+ the inline `txt_path(stage, "src")` cwd of `bld_headers` at `:823`).
The unit arguments are `txt_path` joins of the same `stage` string — **absolute on both hosts in
practice, because the drivers pass the stage absolute** (ground truth in section 2.3).

The frontend argv is always opened by `bld_frontend_launch` (`build.lm2:115-142`): `a[0] := fe`
(:125), then the words of `launch.txt` beside fe (:126-141, dir found by `suite_dir_of(fe)`,
`suite.lm2:104-122`, cutting at the last '/' or '\\' :112). A hosted frontend gets the driver words
`0 entry 0 --` (written by `bld_frontend_link`, `build.lm2:4178-4185`).

### 2.1 In-tool invocation sites

| # | function | invocation line (astra) | s5/tree1c line | cwd | unit path form |
|---|----------|------------------------|----------------|-----|----------------|
| 1 | `bld_program_k`, the L2 step | `build.lm2:277` | s5 `:248`, tree1c `:248` | `src` (`:231`) | fe at a[0] (:260); `source` as the caller gave it (:266 `a[n] := source`); parts `:234-235` `txt_path(src, "l2src/convert.lm2")`, `".../primitive.lm2"`; output `:236` |
| 2 | `bld_machine_module_parts`, the machine-module L2 step | `build.lm2:1218` | s5 `:1127`, tree1c `:1125` | `src` (its argument; every caller passes `txt_path(stage,"src")`) | `:1207-1215` — `txt_path(src, ...)` for STEM.lm2 / STEM.h.lm1 / convert / primitive / STEM.lm1 (the .lm1 is written IN PLACE into `src/l2src/`) |
| 2a | callers of 2 with the frontend `fe`: `bld_libc` | `:1146` (src `:1134`) | s5 `:1055` | src | `<stage>/src/l2src/l2_libc.lm2` |
| 2b | `bld_kernel_l2` (kernel modules) | `:3765-3803` (src `:2501`) | s5 `:3664ff` | src | `<stage>/src/l2src/lmx_*.lm2` |
| 2c | `bld_primitive_profile` | `:2445` (src argument; caller `bld_kernel_l2 :2518`) | s5 `:2354` | src | `:2435-2444` — primitive/convert/convert_impl/lmx_primitive_profile.lm1 all `txt_path(src, ...)` |
| 2d | `bld_driver_l2` | `:3949` (src `:3900`) | s5 `:3848` | src | `<stage>/src/l2src/l2_driver.lm2` |
| 2e | `bld_graph` modules | `:4051, 4055, 4060` (src `:4030`) | s5 `:3950ff` | src | l2_graph_build / l2_graph_retype / l2_graph_tool |
| 2f | `bld_frontend_objects` modules | `:4109, 4113` (src `:4089`) | s5 `:4008ff` | src | l2_graph_build / l2_frontend_graph, by `previous_fe` |
| 2g | `bld_p0_l2_selected` (P0+frontend modules) | `:7534-7573` and further (src `:4908`) | s5 `:7423ff` | src | p0_own, p0_text, p0_scan, l2_machine_types, p0_parser, l2_copy_uses, l2_frontend_helpers, ... |
| 2h | `bld_backend_selected` (backend modules by `previous_fe`) | `:7734, 7736, 7812, 7866, 7921` (src `:7695`) | s5 `:7623ff` | src | l1_backend_platform_win/posix, l1_backend_text, l1_backend_state_helpers, l1_backend_emit |
| 2i | `suite_machine` | `suite.lm2:426` (src `:411`) | = selfbuild copy | src | stage module as `source` from the list |
| 3 | `suite_runs` | `suite.lm2:385` | = selfbuild | via 1 | list row source via `suite_path` |
| 4 | `suite_links` | `suite.lm2:504, 521` | = selfbuild | via 1 | row source / lib path |
| 5 | `suite_refuses` (direct frontend step) | `suite.lm2:556-567` | = selfbuild | `txt_path(stage, "src")` `:567` | `:563-566` — `source`, `txt_path(stage, "src/l2src/convert.lm2")`, `".../primitive.lm2"`, out lm1 |
| 6 | `suite_twins` | `suite.lm2:629` | = selfbuild | via 1 | pair sources from the list |
| 7 | `gate_snapshot` (direct frontend step) | `suite.lm2:1019-1040` | = selfbuild | `txt_path(stage, "src")` `:1040` | `txt_path(dir, "os/os_bodies.lm2")` (caller `:1197`) |
| 8 | `os_walk_witness` | `build.lm2:557, 559` | s5 `:466/468` | via 1 | `source` argument (gate passes `wv`, suite `:1194`) |
| 9 | `bld_child` | `build.lm2:654` (via `bld_program :209`) | s5 `:622` | via 1 | `txt_path(tools, "lmxchild.lm2")` + tools parts `:639-641` (`<stage>/tools/*.lm2`) |
| 10 | `bld_graph` (the graph TOOL built by the frontend) | `build.lm2:4068` | s5 `:3967` | via 1 | `txt_path(stage, "tools/graph_trans.lm2")` |
| 11 | `bld_frontend_link` (the hosted frontend itself) | `build.lm2:4170` | s5 `:4069` | via 1 | `txt_path(stage, "tools/l2trans.lm2")` |
| 12 | `bld_self` (the forty tool units) | `build.lm2:4638` | s5 `:4527` | `src` (`:4573`) | `:4602-4636` — all `txt_path(tools, "...lm2")` = `<stage>/tools/*.lm2` + convert/primitive `:4635-4636`; then `:4651` `bld_program_k` for `txt_path(tools, "lmxtool.lm2")` |
| 13 | `replay_one` — THE EXCEPTION | `replay.lm2:602` | = selfbuild | **`work`** (the replay work dir), NOT src | row words `f[0]` **RELATIVE to work** (:675-699: `staged := txt_path(work, f[0])`, `file_copy(src, staged)`, but the word passed is `f[0]`; parts also relative :699-709); os_run'd directly (:593 `bld_frontend_launch`, :602 `os_run(fe, argv, ..., work, log, log, ...)`) |
| 14 | `bld_headers` — the BACKEND (l1trans), not the frontend, same cwd rule | `build.lm2:823` | s5 `:732` | `txt_path(stage, "src")` | — |

The cwd=src rule is stated in the recipe itself: `build.lm2:1175-1176` — "fe is launched as its bundle
declares (bld_frontend_launch), in the stage's src, whose relative predef paths it reads."
bld_program_k: `build.lm2:219`, L2 step `:277` — `if: bld_step_t(rec, a, n + 3, src, lp[0], res,
l2_timeout_ms) != 0`. machine modules: `:1218` — `if: bld_step_t(rec, a, n + 4, src, txt_path(out,
txt_cat(stem, ".L2.log")), res, 21600000U) != 0`.

The frontend is NOT a child in `bld_graph_check` (`build.lm2:4287`): the interp step runs the graph
tool (`:4325-4339`, cwd `out`), emit-check runs the graph tool (`:4363-4383`, cwd `dir`), and the L1
step runs the BACKEND with cwd `<stage>/src` (`:4396` — "ok := (cast: (int) (bld_step(rec, a, 3,
txt_path(stage, \"src\"), txt_path(dir, \"L1.log\"), res) = 0))"). The graph tool never spawns
l2trans: grep of `dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_tool.lm2` and `lmx_graph_run.lm2`
for `os_run|l2trans|execv` finds nothing.

Fixture/suite unit sources come from the list through `fixture_suite:725`
("source := suite_path(dir, fld[1])") and `suite_path` (`suite.lm2:125-129`):
"# A row's path: an absolute one (`/...`, `C:...`) as written, a relative one joined to dir." —
with the absolute lists the drivers pass, the sources are absolute.

### 2.2 Out-of-tool frontend runs

- `start_pf_s5.sh` (`dev/leaf_writer/opus/l1/`): `:17` sources host.sh; `:30` `cd $R`; `:25/:97`
  FE0 default/reference are absolute (`$O/stage-$REF/opus-$REF-feh01/l2trans.exe`,
  `$R/build2/opus-lw/stage-lw13a/...`); `:95` `export LW_FE0=$SEED`; `:103/:110` call
  `bash "$D/lw_build.sh" "$L" "$TREE"` (TREE absolute, `:23`).
- `lw_build.sh`: `:94` `cd "$S"` — the TOOL's own cwd is the stage root; `:105`
  `build $T1 "build-self" ... 0 entry 0 -- build-self $R $S $B $FE0 $RT0/driver.o $TAG-tool01`
  (stage `S`, frontend `FE0` absolute); `:131/133/135/139` build-runtime / build-frontend-host /
  build-graph with `$R $S $B` + absolute FE/RT paths; `:117` `FE=$S/$TAG-feh01/l2trans.exe`.
  Guards set the tool's own cwd: `dev/acceptance/guarded_build.sh:80`
  ("setsid -w bash -c 'echo $$ > \"$1\"; cd \"$2\" && shift 2 && exec \"$@\"'") and
  `dev/acceptance/guarded_build.ps1:22` ("Start-Process -FilePath $Tool -ArgumentList $ToolArgs
  -WorkingDirectory $Dir ...").
- `lw_selftests.sh`: `:56-58` — the tool's `suite` command with all-absolute arguments
  ("suite $LIST $R $S $B $FE $RT/driver.o $A/selftests $RT/driver-observe.o"), tool cwd `$S`.
- `lw_graph_part.sh` → `rows_set.py`: `lw_graph_part.sh:54` passes absolute `$TOOL $FE $RT $GRAPH
  $FIXTURES`; `steps/handoff/coder-20261129/coder-tools-20261129/rows_set.py:169-171` —
  "command = [tool, \"0\", \"entry\", \"0\", \"--\", \"graph-check\", REPO, stage, base, frontend,
  runtime, graph, row, source_file, ...]" with `subprocess.Popen(command, cwd=stage, ...)` —
  row sources are absolute fixture paths (:166-168), the tool's own cwd = the stage root.
- `l2_check.sh` / `l2_check_fe.sh` — the frontend run DIRECTLY, no tool:
  `l2_check.sh:16-18` — `cd "$SRC"` then `timeout 1200 "$FE" 0 entry 0 -- --library --machine
  "$first" "$SC/$stem.lm2" l2src/convert.lm2 l2src/primitive.lm2 "$SC/$stem.lm1"` — the checked
  unit is the ABSOLUTE scratch copy (`$SC/$stem.lm2`, copied at :14), convert/primitive are RELATIVE
  to the cwd (`l2src/...`), the output is absolute scratch. `l2_check.sh:11` hardcodes the FE
  (`FE=C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/.../l2trans.exe`);
  `l2_check_fe.sh:20` is the same line with `$FE` from argv[:4]. Header says so:
  `l2_check_fe.sh:6-7` ("`--library --machine <the first function of the module> FILE convert.lm2
  primitive.lm2 OUT.lm1`, run from STAGE_SRC").
- `quick_s5.py` — never runs the frontend; it only reads receipts/records (`:88`, `:132`, `:160-161`
  read record files and product names for the plan).
- `tools/build_from_seed.sh` — pure gcc from the tracked C seed; it never runs l2trans
  (`:113-114` are the gcc compile/link of the tool; it produces the tool, the frontend bundle and
  the runtime objects only).
- `lmx-dev` MCP (Python host, not the tool): `tools/lmx_dev/configure.py:53-54` — translate argv
  `["{fe}", "0", "entry", "0", "--", "{source}", "{run}/output.lm1"]`, `"cwd": "{stage}/src"`;
  suite/bootstrap run the TOOL with `"cwd": "{repo}"` (:61-63, :70-72); the configured environment
  reaches the child (`runner.py:292-297`, `process.py:90`).

### 2.3 Ground truth from receipts (cwd is not written to records — the paths and the argv are)

`bld_step_t` records `$ argv` and `in/out/log <sha> <path>` lines but no cwd line
(`build.lm2:63-95`). The cwd=src is proven by every call site above and by the relative-predef
requirement (`build.lm2:1175-1176`; `dev/l2src_sandbox/FABLE_GRAPH_ABI.txt:1522-1526`:
"l2trans resolves a predef relative to the CURRENT DIRECTORY, not to the source file").

Linux (`/opt/apps/LMX/build2/opus-lw/stage-linux-str10/`):
- `opus-linux-str10-feh01/record.txt`: `$ /opt/apps/LMX/build2/seed-build/seed-linux-028106ae1162/opus-seed-feh01/l2trans.exe 0 entry 0 -- --library --machine lm_own_should_fail ...` with
  `in 9b7f4c8b... /opt/apps/LMX/build2/opus-lw/stage-linux-str10/src/l2src/p0_own.lm2`,
  `in e866b7b9... .../src/l2src/convert.lm2` — ABSOLUTE unit paths.
- `opus-linux-str10-tool01/record.txt`: `$ .../l2trans.exe 0 entry 0 -- --library --machine
  tool_main --header /opt/apps/LMX/build2/opus-lw/stage-linux-str10/src/l2src/lmxtool_methods.h.lm1
  /opt/apps/LMX/build2/opus-lw/stage-linux-str10/tools/lmxtool_methods.lm2 ...` — ABSOLUTE.
- `opus-linux-str10-rt02/record.txt:231/245-246`: `$ /opt/apps/LMX/build2/opus-lw/stage-linux-str10/opus-linux-str10-feh01/l2trans.exe 0 entry 0 -- --library --machine lmx_graph_eval --machine lmx_graph_run ...`
  with `in 10549265... /opt/apps/LMX/build2/opus-lw/stage-linux-str10/src/l2src/lmx_graph_run.lm2` —
  the module translation of the runtime passes the ABSOLUTE stage module path (the form the brief quoted).

Windows (`C:/Nyasha_Planet/LMX/build2/opus-lw/stage-pf11/`):
- `opus-pf11-tool01/record.txt`: `$ C:/Nyasha_Planet/LMX/build2/opus-lw/stage-lw13a/opus-lw13a-feh01/l2trans.exe 0 entry 0 -- --library --machine tool_main --header C:/Nyasha_Planet/LMX/build2/opus-lw/stage-pf11/src/l2src/lmxtool_methods.h.lm1 C:/.../tools/lmxtool_methods.lm2 ...` — C:/ FORWARD-slash absolute.
- `opus-pf11-rt02/record.txt`: `$ C:/Nyasha_Planet/LMX/build2/opus-lw/stage-pf11/opus-pf11-feh01/l2trans.exe 0 entry 0 -- --primitive-profile C:/.../src/l2src/primitive.lm2 C:/.../src/l2src/lmx_primitive_profile.lm1`, `kind 0 exit 0 log C:/.../opus-pf11-rt02/primitive-profile.log`.

## 3. SECTION 4 — the `stage` variable in the tool

- Acceptance (dispatch, `dev/linux_bootstrap/sonnet/astra_port/tools/lmxtool_methods.lm2`,
  `tool_main`; the `stage` is argv word 3 = `args[3]`, passed VERBATIM):
  - `:1707-1708` `build-frontend` — "if: bld_frontend(args[2], args[3], args[4], args[5], args[6]) != 0"
  - `:1711-1717` `build-frontend-part` — `bld_frontend_selected(args[2], args[3], ...)`
  - `:1720-1721` `build-runtime` — `bld_runtime(args[2], args[3], ...)`
  - `:1724-1725` `build-self` — `bld_self(args[2], args[3], args[4], args[5], args[6], args[7])`
  - `:1728-1732` `suite` — `fixture_suite(args[2], args[3], ...)`
  - `:1746-1747` `os-walk-witness` — `os_walk_witness(args[2], args[3], ...)`
  - `:1756-1760` `build-generation`, `:1764-1768` `bootstrap`, `:1772-1773` `rebuild` — `args[3]`
  - `:1777-1778` `build-graph` — `bld_graph(args[2], args[3], ...)`
  - `:1781-1782` `build-frontend-host`, `:1785-1786` `build-frontend-link` — `args[3]`
  - `:1838` `graph-check` — `bld_graph_check(args[2], args[3], ...)`
  - `:1843-1844` `graph-program` — `bld_graph_program(args[2], args[3], ...)`
  No normalization happens at acceptance: the string from the command line IS the stage.
- `txt_path` (the only path builder): `selfbuild/tools/text.lm2:78-80` (the copy `bld_self` compiles
  into the tool, `build.lm2:4603` lists `tools/text.lm2`; old copy `tools/l2/text.lm2:78`):
  "# dir and name joined by one slash." / "fn: txt_path (char@: dir; char@: name) char@" /
  "return: txt_cat3(dir, "/", name)" — pure concatenation with a forward slash; nothing else.
- Normalization between acceptance and path building: NONE. No backslash rewrite, no drive-letter
  case folding, no realpath anywhere in the tool sources (grep of text.lm2/build.lm2 for backslash
  handling finds nothing). The only path-aware helpers:
  - `suite_dir_of` (`suite.lm2:104-122`): cuts the last segment at '/' OR '\\' (:112) — used by
    `bld_frontend_launch` (`build.lm2:126`) to find launch.txt beside fe.
  - `suite_path` (`suite.lm2:125-129`): absolute detection = first char '/' or second char ':'
    ("if: rel[0] = (cast: (char) 47) || (rel[0] != (cast: (char) 0) && rel[1] = (cast: (char) 58))").
    No drive-letter case handling; a `/`-prefix is treated as absolute on Windows too.
  - `os_native` (`selfbuild/tools/os_native_path.lm2:8-20`): win converts UTF-8 → UTF-16
    (MultiByteToWideChar) — separators untouched; `:22-24` posix is a byte copy.
- Windows C:/ vs C:\\: nothing in the tool normalizes either. The `C:/` form in the receipts comes
  from the callers: `dev/leaf_writer/opus/l1/host.sh:11` —
  "R=$(cd \"$_lw_here/../../../..\" && { pwd -W 2>/dev/null || pwd; })", with the comment at `:3` —
  "R the root of the checkout the scripts sit in (C:/... form on Windows, as the recipes always had
  it; /... on Linux)". CreateProcessW accepts the forward-slash form; the pf11 records above are the
  evidence it works.
- Host branch that changes the path form: NONE in the tool. The os blocks change only the spawn
  (os_run) and the native conversion (os_native). The same build.lm2 runs on both hosts with
  whichever absolute form the caller passed.
- The tool's OWN cwd is irrelevant to its steps (every step passes an explicit cwd), and varies by
  driver: stage root (`lw_build.sh:94 cd "$S"`, guards :80/:22), checkout root
  (`configure.py:63,72` `"cwd": "{repo}"`), stage root (`rows_set.py:171` `cwd=stage`).

### Precedent: an env var the frontend already reads

- `dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:19465-19467` —
  "rt := c.getenv(\"L2_RUNTIME_ROOT\")" / "if: rt != 0 && rt[0] != 0" / "rt_root_cell[0] := rt";
  `:19461` — `L2_OS_TARGET` ("const: (char@: os_asked c.getenv(\"L2_OS_TARGET\"))");
  `:19468-19471, 19499` — L2_FAIL_MALLOC / L2_ALLOC_TRACE / L2_ALLOC_LOG.
- Design note: `dev/l2src_sandbox/FABLE_GRAPH_ABI.txt:1508` — "1. l2_rt_root, read once in main from
  L2_RUNTIME_ROOT, default \"l2src/\""; `:1522-1526` — "the .lm2 sources keep `predef: \"l2src/...\"`.
  l2trans resolves a predef relative to the CURRENT DIRECTORY, not to the source file" — the cwd
  dependence an L2_STAGE_ROOT would address is real and recorded.
- The frontend already accepts the `--graph` input word only when hosted by the runtime
  (`build.lm2:1176-1178`), and its launch words come from `launch.txt` beside the executable
  (`build.lm2:110-114`, `:129`), not from the stage.

## 4. Summary table

| invocation | function (file:line of the step) | cwd at that moment | unit path form |
|---|---|---|---|
| program L2 translation | `bld_program_k` build.lm2:277 | `<stage>/src` (:231) | fe as given; source as given; parts `<stage>/src/l2src/convert.lm2`, `primitive.lm2`; all absolute in practice |
| machine/library module | `bld_machine_module_parts` build.lm2:1218 | `<stage>/src` (argument) | `<stage>/src/l2src/STEM.lm2|h.lm1`, convert, primitive; STEM.lm1 written in place; absolute in practice |
| primitive profile | `bld_primitive_profile` build.lm2:2445 | `<stage>/src` | `<stage>/src/l2src/*.lm2|.lm1`, absolute in practice |
| suite rows (runs/links/machine/twins/refuses/snapshot) | suite.lm2:385, 504, 521, 426, 629, 556-567, 1019-1040 | `<stage>/src` (:567, :1040) | row source via `suite_path` from the (absolute) list dir; convert/primitive `<stage>/src/l2src/...` |
| os-walk witness | build.lm2:557/559 (via 1) | `<stage>/src` | `source` argument |
| child tool | build.lm2:654 (via `bld_program`:209) | `<stage>/src` | `<stage>/tools/lmxchild.lm2` + parts |
| graph tool build | build.lm2:4068 (via 1) | `<stage>/src` | `<stage>/tools/graph_trans.lm2` |
| hosted frontend build | build.lm2:4170 (via 1) | `<stage>/src` | `<stage>/tools/l2trans.lm2` |
| tool self (40 units) | build.lm2:4638, 4651 | `<stage>/src` (:4573) | `<stage>/tools/*.lm2`, `<stage>/src/l2src/convert.lm2`, `primitive.lm2` |
| replay row | `replay_one` replay.lm2:602 | **`work`** (replay work dir) | row word `f[0]` RELATIVE to work; staged copy at `txt_path(work, f[0])` |
| graph-check / emit-check | build.lm2:4339, 4383 | `out` / `out/<mode>` | runs graph_trans, NOT l2trans; L1 step (backend) at :4396 uses `<stage>/src` |
| l2_check / l2_check_fe (no tool) | l2_check.sh:16-18, l2_check_fe.sh:19-21 | STAGE_SRC (`cd "$SRC"`) | checked unit absolute scratch; convert/primitive RELATIVE `l2src/...` |
| lmx-dev translate/check | runner.py:283-326, configure.py:44-54 | `{stage}/src` | `{source}` as configured, `{run}/output.lm1` |

Key design facts: (1) both spawn calls inherit the tool's environment — CreateProcessW lpEnvironment=0
(lmxtool_methods.lm2:168), fork+execv (lmxtool_methods.lm2:607, 640) — and the tool never writes the
environment today, so L2_STAGE_ROOT needs a set-in-own-process or an os_run env parameter;
(2) every tool frontend step runs with cwd `<stage>/src` and the unit paths are txt_path joins of the
verbatim `stage` argument — absolute on both hosts as driven today (records prove `/opt/...` and
`C:/...`); (3) the only relative-path frontend consumers are the replay rows (cwd=work) and the
l2_check scripts (convert/primitive relative to STAGE_SRC); (4) the frontend resolves `predef`
relative to its cwd, the recorded reason the cwd is src (`build.lm2:1175-1176`,
FABLE_GRAPH_ABI.txt:1522-1526).
