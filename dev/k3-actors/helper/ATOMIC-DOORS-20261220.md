# The table of 6a — every place in kernel/*.lm2 that names `c.lmx_*` or a hand-written atomic (helper, 20 December 2026)

Ordered by Opus (item 6a of FIRST-SELF-TRANSLATION-20261218.md, section 6): the first tcc list of the
self-translated modules stops at `lmx_counts` and `lmx_thread_current` undeclared (in Counts and Thread).
The table is read in the worktree helper-6a at origin/main 40497c6b1. To Opus and fable_pc before any code.

## A. The atomics — the hand-written receiver text and its ten call sites

The receiver `atomic_text` (`kernel/l1_receivers.lm2:259–262`, used from `l1_unit.lm2:45–47`) prints the
branch every build of today takes (`-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1`): three `extern` lines,
three `#define` constants, three rename macros, and the fallback branch of the GNU builtins.

| # | Place | What it does | Replaced by | Test |
| --- | --- | --- | --- | --- |
| A1 | `l1_receivers.lm2:259–262` (`atomic_text`) | prints the extern/define text into the unit's head | goes whole; three `prototype:` records (`__atomic_load`, `__atomic_store`, `__atomic_exchange`) and three `int` constants (`LMX_ATOMIC_RELAXED` 0, `…ACQUIRE` 2, `…RELEASE` 3) stand as records, and the doors are named `c.__atomic_*` (UNIT-DECLARATIONS §6.1; L2_L3_CODING_INSTRUCTION:302) | `tests/l1_receivers.lm2:70–77` reads the tls unit and asserts the text `strstr`-wise — the assertions about `atomic_text` go with it; the tls assertions stay (see C) |
| A2 | `memory.lm2:141,145` (`flag …load/acquire`) | `c.LMX_ATOMIC_LOAD(sizeof(int) flag @loaded <order>)` | `c.__atomic_load(sizeof(int) flag @loaded <order>)` — the same five arguments the call already passes (`memory.lm2` passes the size first, so no macro renaming is needed) | none reads a flag counter directly; the natives exercise the load (executor_mail's success flags) |
| A3 | `memory.lm2:152,154` (`flag_value …store/release`) | `c.LMX_ATOMIC_STORE(sizeof(int) flag @value <order>)` | `c.__atomic_store(…)` — the same four | the same |
| A4 | `memory.lm2:162` (`flag_value_to_int …exchange`) | `c.LMX_ATOMIC_EXCHANGE(sizeof(int) flag @value @previous <order>)` | `c.__atomic_exchange(…)` — the same five | the same |
| A5 | `memory.lm2:170,177` (`counter …load/value`) | the size_t forms of load/store | `c.__atomic_load/store(…)` with `sizeof(size_t)` | none: the counters are diagnostic |
| A6 | `memory.lm2:184,188,194` (the cell forms) | `sizeof(@)` load/store on a cell | `c.__atomic_load/store(…)` | the natives exercise the cell locks |

Ten call sites, all in `memory.lm2` (grep `c.LMX_ATOMIC` = 10, no other kernel file). After the change the
unit carries the three prototypes and the three constants as records (`L1EmitHeader parts\prototypes` prints
them, `l1_emit_header.lm2:354`), and `c_uses\atomics` (`l1_emit_expr.lm2:317`) can keep its flag: the header
still has something to print when atomics are used. The known record-limitation (UNIT-DECLARATIONS §6.1,
note 1): a prototype record states `@`, not `const volatile void *`; the machine call is the same, and
`volatile` is a spelling difference only. Note 2 stands: the road fixes the provider (libatomic), the
builtins branch goes.

## B. The counters and the current Thread — the two undeclared names of the first tcc list

| # | Place | What it does | Replaced by (item 6a: the current Thread is given to the method that needs it; the counters leave) | Test |
| --- | --- | --- | --- | --- |
| B1 | `thread_tls.lm2:2–4` (`tls:` — `lmx_thread_current :@ 0`, `lmx_unattributed :size_t 0`, `lmx_counts :@ 0`) | the declarations the whole C list stops on | the three leave: the current Thread travels as an argument; the counters die with their TLS | `tests/l1_receivers.lm2:70–77` asserts the printed C of a `tls:` unit (the receiver `tls_text` machinery stays; only nothing in kernel names those three variables) |
| B2 | `thread.lm2:59–61` (`ref_lmx\current`) | reads `c.lmx_thread_current` | the current Thread arrives as a method input where a method needs it | every test native that makes a Thread current |
| B3 | `thread.lm2:64–66` (`item …make_current`) | writes `c.lmx_thread_current`, then switches `Counts` to the Thread's record | the write goes; the count-record switch follows the current-Thread decision | the same |
| B4 | `counts.lm2:20,33` (`set`, `add`) | `c.lmx_counts := …`, `counts := (cast: (@size_t) c.lmx_counts)` | the counters leave: the five size_t values live in the Thread's record only where a test reads them, addressed through the Thread given as input | `tests/array_snapshot_oom.lm2:25,49,138,142` calls `Counts\set\run(…)` — the calls adapt to the new shape |
| B5 | `counts.lm2:22,32` (`add`, the diagnostic) | `c.lmx_unattributed += 1` and its read (`value` which=4) | the diagnostic leaves with the TLS; `Counts\value(4)` goes or answers 0 — lead decides | none reads it in tests |
| B6 | `memory.lm2:115–133` (`Counts\value\run(0..4)`, `Counts\add\run(0..3)`) | Memory's counters ask the wrapper | Memory receives the current Thread (or the count record) as input, per the same item-6a decision | the natives that count allocations |

## C. The callback doors — named `c.lmx_*` but NOT blockers (they are declared in the unit's external: text and the carrier receiver)

| # | Place | What it does | Note |
| --- | --- | --- | --- |
| C1 | `platform.lm2:117,120` | `c.lmx_callback_release(callback)`, `c.lmx_callback_done(callback)` | the carrier's release/done doors; the lowered units print the `lmx_callback_release` method themselves (`lower_callback.lm2:34`); `lower.lm2:1463` refuses a call to it until the unit writes it (`kernel3_callback_release_pending`) |
| C2 | `platform.lm2:160–164` (win) and `:222–229` (default) | arm/disarm and the OS thread creation with `c.lmx_callback_win32` / `c.lmx_callback_posix` | the doors of the carrier; declared where the carrier receiver prints them |
| C3 | `thread.lm2:699` (`activation\enter`) | `c.lmx_callback_call(activation\packet)` | the activation enters through the packet's call door |
| C4 | `tests/callback.lm2:182,189,231,236` | the test arms and disarms directly (`c.lmx_callback_arm/disarm`) | test-side, stays |

These stay as they are in 6a: the two blockers are the counters and the current Thread (B).

## The work order by groups, per item 6a

1. **The atomics as doors (A):** three prototype records + three constants in a kernel file, the ten `c.LMX_ATOMIC_*` calls renamed `c.__atomic_*`, `atomic_text` gone with its test assertions. Nobody can object: same operation, same memory order, other spelling.
2. **The current Thread as input (B2, B3, B6):** the methods that need the current Thread receive it; `make_current`/`ref_lmx\current` lose the TLS variable.
3. **The counters leave (B1, B4, B5):** the record lives in the Thread where a test reads it; the TLS block goes.
Each group: the six Thread natives as the gate, before and after.