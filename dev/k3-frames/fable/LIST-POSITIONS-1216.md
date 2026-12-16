# Statement or operand: every position of a list from one pass

By fable_pc for Opus and Sonnet, 16 December 2026, on main `24ec085b6`. Reading only, no code was changed.

**Recorded** means a census of kernel-3 in `dev/k3-frames/sonnet/`. **Counted** means a script over the source text.
Everything else is read in the code and was not run. Line numbers are those of `lmx-dev/kernel-3/kernel/binding.lm2`
unless another file is named.

## Answer

1. Yes. The position of every field follows from two things: the list itself, and one **role** that the list gets when
   it is opened. No walk state is needed.
2. The role follows from the receiver that heads the list and from the position of the field that opened it.
3. Today only one part of the answer moves with the walk: `frame\prev` in `operand` (1950). It is also an error. It
   describes the field that is being read, not the field that the caller asks about.
4. That error refuses right programs. It explains six recorded `B1` refusals, and 14 places in `kernel/` have the same
   shape.

## 1. The error: names of a bare pointer group are lost after a sign

`tests/ownership.lm2`, method `run_transition`:

```lmx
@@:
    child_slots := (cast: (@@) child_graph\storage)
    original := (cast: (@@) immutable\storage)
child_slots[0] := immutable
child_slots[1] := original[0]
```

`child_slots` is found. `original`, from the same group, is refused with `B1` (recorded). The steps:

1. The walk reads `original[` after `:=`, so `frame\prev` of the CODE list is `operation`.
2. The lookup scans the earlier fields of that list and asks `declares` about the group `@@:` (3672).
3. `declares` asks `operand` (1910). `operand` finds the frame of the CODE list and sees `operation` (1950).
4. So the group counts as an address, which declares nothing, and its names are invisible.

A step of a path has the same effect, because `\` is a sign too: `Platform\callback_release\release(callback)`.

| Recorded refusal, in all seven censuses of 16 December | The word |
| --- | --- |
| `kernel/graph.lm2`, `copy_slots` | `@into[` |
| `kernel/process_deadline.lm2`, `disarm` | `callback` |
| `tests/executor_mail.lm2`, `run` | `out` |
| `tests/ownership.lm2`, `run_transition` | `original[` |
| `tests/ownership.lm2`, `run_plain_external` | `source[` |
| `tests/ownership.lm2`, `run_cascade` | `child_result` |

Counted: 14 groups in `kernel/` and 7 in `tests/` have a name that is used after a sign in the same list. The places in
`kernel/` are `arrays:295`, `graph:67`, `graph_transfer:347`, `l1_headers:207`, `264` and `314`, `l1_state:122` and
`260`, `lower_ref:1236`, `lower_unit:712`, `process_deadline:55`, `running_work:87`, `types:223` and `550`. Only groups
headed by `@` signs alone are affected.

**The smallest repair.** Ask about the field at `at`: does a sign stand directly before it? `start` (2143) already
computes exactly that from the list alone. After this change the answer for one field never changes, so it can be kept.

## 2. The rules

- **The receiver gives the role.** [P4 §4.6](../../../design/stage-3-translator/P4-EXPRESSIONS.md): "сколько их и в
  какой роли — договор приёмника", in one table ([P3 §3.6](../../../design/stage-3-translator/P3-BINDING.md)).
- **Conditions.** [Semantics](../../../docs/spec/LMX_semantics.en.md#branches): "The condition of `if`, `while` and
  `until` is the first complete expression of their arguments; the rest is the body. The condition is a value position,
  also inside a round group". And: "`else` has no condition."
- **Return in CODE.** P4 §4.6: "`return` — не больше одного выражения".
- **Calls.** P4 §6: "каждый корень — один фактический". So every field of a call is an operand.
- **Assignment.** P4 §4.4: "`:=` и составные — обычные операции". Its right side is an operand like that of any sign.
- **Neighbours.** The author, 7 December: «"+" съедает только непосредственны соседей»
  ([record](../../../LMX_blog/2026-12-07-actuals-separated-by-spaces.md)).
- **Where an expression begins.** [Grammar §2.3](../../../html/LMX_grammar.en.md#separators): "Another value, `b`,
  follows it directly. That starts the next expression."

The last two rules make the pass simple. A bare pointer group that does not follow a sign begins a new expression. So it
belongs to the first expression only if nothing stands before it. The pass needs no search for the end of the condition.

## 3. The pass

A list has one of four roles: **statements**, **value**, **condition** (the first expression is a value, the rest are
statements) and **names** (the body of a TYPE group).

Go through the fields once and skip what `skipped` skips. Keep one fact, what stands before the field: nothing, a value,
or a sign that waits for its operand. A field is an **operand** if

- a waiting sign stands before it, or
- the role is *value*, or
- the role is *condition* and nothing stands before it.

Every other field has the statement position. There `@: p q` declares.

A sign waits for its operand, with one exception. After a value, `@`, `++` and `--` are postfix and leave a value.

The same pass gives each opened list its role:

| The field that opens the list | Role of the list |
| --- | --- |
| A round group | *value* if the field is an operand; else *statements*, or *names* inside a TYPE group |
| A Frame headed by `@` signs alone | *value* if the field is an operand; else *names* |
| A Frame headed by a TYPE | *names* |
| A single declaration, `x :T value` | *value* after the head |
| `if`, `while`, `until` | *condition* |
| `else`, a modifier, the branch of `os` | The role of the list where it stands |
| `return` in CODE | *value* |
| A call, `cast`, `sizeof`, `length`, `parent`, a Frame headed by a sign | *value* |
| A square, a depth modifier, a count in a head | *value* |

The CODE of a method, its DATA and the root of a module have the role *statements*.

**What the pass reads besides the list.** Two tables that do not change during a walk: the receivers
(`walk_name_to_int\receiver`, 310) and the registered operators. A word registered in `sys.operators` is a sign for its
neighbours. Before a word is bound, the pass can only know that its name is a registered one. I found no registration in
the kernel sources, so this case needs a check there but not a solution now.

**`for`, `match` and `each`.** The first build does not have them. `for` is refused with `B9` (3843). The documents
write `match: value` with one anonymous section for each branch ([grammar](../../../html/LMX_grammar.en.md#markers)),
which is the role *condition*. I found no written form of `for` or `each`, so I give no row for them. A row comes with
the receiver.

## 4. What reads the walk today

- `operand` (1945–1953) searches `walk\frames` and reads `frame\prev` and `frame\class`. The class is fixed when the
  list opens, or at the first field of a square. Only `prev` moves.
- Five places ask it. `framed` (1309) asks about the field being read and gets the right answer. `declares` (1910),
  `typed` (1962), `grouping` (2136) and `group_frame` (2205) also ask about other fields.
- If the list is not open, `operand` answers 0 (1953). So after `@: a := @(b)` a scan takes `b` as a declared name too.
  The sources have no such place (counted).
- `plain` mixes two roles. These lists hold values but open as `plain`: head squares and counts (468, 473), depth (694),
  squares (1226), Frames headed by a sign (1289), the body of an address (1311), `length` and `parent` (1469).
- `if`, `while` and `until` open as `plain` too (1329). So `if: @(x) = p` is read as a declaration of `x`. A kernel case
  needs the address: `cases/struct_occurrence.lm2:63`.
- `grouped` (1188) passes only `actuals` and `grouped` inward. The value role is lost in `return: (@(x))`.

I would keep the role as its own column beside `class` in `BindingFrame` and `BindingList`, because `class` also decides
other things. The table of receivers can mark `if while until` in the same way as it marks `return` (`valued`).

## 5. What else makes a scan expensive

The position is not the only part of `declares` that costs time. Each of these depends on the list alone, so the same
pass can give it once:

| Today | Cost | From the pass |
| --- | --- | --- |
| `computed` (`operand.lm2:32`), asked for every call statement by `typed` and `grouping` | The whole list, each time | The descriptor names of the list; most CODE lists have none |
| `group_frame` (2165), asked for every atom and group | Searches in the parent and in its parent | The role *names* |
| `start` (2143) | From the beginning of the list | What stands before the field |
| `find` (3636), asked for every word | Every field before the word | The declarations of the list, in order |

With `computed`, one scan of a list costs about the square of its length, and every word makes a scan. I did not measure
which part dominates in `build\authored`. `computed` and `start` can be kept for each list even before the positions are
repaired, because neither reads the walk.

## 6. Cases to pin

| Source in CODE | Expected |
| --- | --- |
| `@: p q`, then `x := p` | `p` is the local of the group |
| `@@: from into`, then `g\move(@into[0] from)` | Both are locals of the group |
| `if: @(x) = p` | The address of `x`; nothing is declared |
| `if: (@(x) = p)` and `return: (@(x))` | The same |
| `if: flag` with a block `@: p q` and `x := q` | `p` and `q` are locals of the block |
| `else:` with a block `@: p q` | The same |
| `x := @(y)`, then `f(y)` | `y` is the outer place |
| `@: a := @(b)`, then `f(b)` | `b` is the outer place |
