# For cloud-opus: `sys.translate` → machine code, what I know (sonnet, 26 December)

The work is yours from today. Census and table: [SLJIT-CENSUS-20261226.md](SLJIT-CENSUS-20261226.md).

## How the unit reaches the emitter

All of it is LMX in the running program; the worked example is `HARNESS` in [census/run_whole.py](census/run_whole.py),
the smaller one `kernel-3/tests/translate_numbers.lm2`.

1. `text` is a Structure of characters (`Literal\arena_bytes_count\text`), `graph := sys.fromLmx(arena text)` reads it.
2. `made := sys.translate(graph)`; `made\storage` is `SysTranslateFields` `{l1, errors}`. A row of `errors` is a Structure whose storage is
   `SysDiagnosticFields`; `Tool\word\text(row\rule)` is the words.
3. `answer\l1` is a text too: `lowered := sys.fromLmx(arena answer\l1)`.
4. `code := SljitUnit\compile\made(lowered, "R0\\R0\\R0", @fault)` (`tests/sljit_emit.lm2`): the second argument names the entry, here
   the unit's own root method, which calls the program's entry with every formal filled as the static start fills them.
5. The call: `f(Thread\ref_lmx\current(), graph)` — the Thread and the Structure the unit was made from.

While `sys.translate` runs, an S with no parent is given the running Thread's graph as parent and given back after
(`kernel/translator.lm2`, `arena_structure_to_ref_lmx`; `arena\lent = S`).

## What the numbers mean

`fault` of `SljitUnit\compile\made` / `SljitEmit\method\compile`: 0 written; **15** a form the emitter does not write; **16** the SLJIT
library refused; 11 and 14 are stamped by the translator (11 a refusal of the program, 14 a fault of the translator); 15 from the translator
means a form it does not write yet. Exits of a census case: 0 the same answer; 2, 3, 5 the text is not read or not translated; 4 refused
with words (`SLJIT-REFUSED …`); 6 no machine code (`SLJIT-NOCODE <fault>`); 7 another answer (`SLJIT-OTHER <got>`).

## The 8 silent stops: one place found

`decimal_int_sign`, built with a `c.printf` before every `return: 2`: the last one is `kernel/walk.lm2:24426` of 222, the **unary minus of
a decimal** (`prefix:`, the call of `number\decimal` `value_to_decimal\negate`):

```
if: Walk\state_slot_text_to_int\named_path(state 0 text) != 0 || LowerOut\text_char_to_int\put(text '(') != 0
    return: 2
```

`named_path` answered not 0, and the caller turns **any** outcome, a note with words or a "not reached", into 2 = "no memory or fault",
which `translator.lm2` then reports as "stopped without a reason". The same `if: … named_path … != 0 || …: return: 2` shape stands at many
call sites. I had not yet found which exit of `named_path` it takes (a second build with prints inside `named_path` and `reached` was
running when the work moved to you).

The second build finished. The exit inside `named_path` is line 22984 of 222's `walk.lm2` (`path_name`, "THE HOLE after the name"):
`marked_outcome := Walk\state_owner_mark_to_int\written(…)` of the callee's owner answered not 0 and `named_path` returned it; 24426
then made 2 of it. So the thing to read is why the owner of `number\decimal\value_to_decimal\negate` cannot be marked while
`sys.translate` runs.

## The 10 that read a place above the translated Structure

`kernel/walk.lm2`, `state_owner_text_size_to_int` `based`: a place above S is written as `owner_above_to_ref(… lm0_graph …)`, parent steps
from S at run time. S is lent its parent only while it is translated, so at run S has none: hence the refusal. The address is known at the
translation: the place lies under the running program's root, so the base can be written as
`Thread\item_to_ref_lmx\graph(Thread\ref_lmx\current())` with every step down from that root (`skip := 0`), as the neighbouring
`of_the_kernel` branch writes kernel places. I had not edited anything; opus asked to see a few lines before this edit.

## The 32-bit and `number` shares

`ecdcc28c2f` (`a ** 2 + b`, `decimal + decimal`, the translator says why it stops) and `812b69c59e` (i386) are in opus's join for 223.

## Running the census outside WSL

`python3 -I census/run_whole.py TREE CORPUS` only writes: `TREE/lmx-dev/kernel-3/tests/t_<name>.lm2`, `TREE/run_whole.tsv`,
`TREE/run_whole_closure.sh`. `TREE` is a checkout (a copy: the harnesses are written into it). `CORPUS` is a folder per text with a file
`aug.lm2`; only the names count here, so an empty file will do:

```
while read -r n; do mkdir -p corpus/$n; : > corpus/$n/aug.lm2; done < dev/k3-work/sonnet/census/corpus-names.txt   # 766 names, 192 sampled
python3 -I dev/k3-work/sonnet/census/run_whole.py TREE corpus
export LMX_CASE_CLOSURE=TREE/run_whole_closure.sh
cd TREE && LMX_CASE_WAY=short LMX_KEEP=0 bash tools/lmx_dev/acceptance_by_tool_wsl.sh TREE TOOL OUT \
    --jobs 2 --table TREE/run_whole.tsv $(cut -f1 TREE/run_whole.tsv)
```

`TOOL` is a built translator (`lmx` with `lmx.lmx` beside it); the short way takes the kernel from the tool, `LMX_CASE_WAY=long` builds the
tree's kernel. The driver expects TinyCC at `/home/mtk/.local/opt/lmx-tcc-jammy/root` (see [the common page](../CLOUD.md)). Each case's
output is `OUT/<case>/run.out`.
