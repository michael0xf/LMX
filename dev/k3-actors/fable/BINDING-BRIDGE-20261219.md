# The old Binding in the flat chain: what the L1 writers take from it, and how the walk hands it over (fable_pc, 19 December 2026)

Ordered by Opus. Paper only. I read the lines named here and ran nothing. **D** marks a derivation of mine;
**not verified** marks what only a run or Sonnet's knowledge of the walk can settle. Lines are those of
`lmx-dev/kernel-3` at `main`.

## The sentences

- "Known native calls the known variant directly in C using the selected actual signature and necessary hidden
  arguments. Arranging this call needs no graph, call-table lookup, universal actual packaging, or trampoline."
  (`docs/spec/L1_spec_en.md`, §12)
- "Known native-to-native calls remain direct machine calls with the required explicit and hidden parameters."
  (`docs/spec/CORE.md:790-792`)
- "One walk over the finished graph then writes a method, looking names up back and up" (`CORE.md:829`): the names
  are looked up once, by the walk.
- The kernel's own rule of the C name: "One method has this one name wherever it is named: its function, its
  prototype, and every call of it." (`kernel/l1_cname.lm2:3-4`)

## The decisive fact: the bridge exists because the handover crosses a TEXT

The walk works on the graph of the source. It writes L1 as text; `L1Graph\read\source` reads that text back
into another graph (`tests/flat_unit_probe.lm2:57-58`); the L1 writers print C from THAT graph. Binding's results
are keyed by the cells of the graph they were made on (`Binding\walk_slot_to_ref_result\result(calls, cell)`), so
a result made on the source graph cannot name a cell of the L1 graph. That is why `bind_l1` binds the L1 graph a
second time (`tests/flat_unit_probe.lm2:60-80`), and why no record keyed by a cell can be handed over by the walk.
**Whatever the walk hands over has to travel in the text itself.**

## 1. What the L1 writers take from Binding, exactly

Of the record `BindingResult` (`kernel/layout.lm2:647-659`, fourteen fields) the L1 writers read **four**: `noun`,
`kind`, `target`, `container`. Of the walk record they read `calls\arena`, `calls\declarations`, `calls\roots`. Of
`BindingWork` they read `items` and `count`. The one method they call for a result is
`Binding\walk_slot_to_ref_result\result` (nine sites).

| # | The use | Where | The facts taken | What it is for |
| --- | --- | --- | --- | --- |
| 1 | The head of a call | `l1_emit_expr.lm2:892-903`; the search of the call inside a path, `:1146-1172` (`path_call\of`); the statement form, `l1_emit_stmt.lm2:532-538` | `noun = call`, `kind = method`, then `target` and `container` | The C name of the callee: `L1Callee\text` (`l1_callee.lm2:36-40`) takes the name of `target`, builds the full path of `container` with `L1Path\of`, and gives it to `L1CName\name` (`:49-62`). Without a result the head is printed as it was written (`call_name\write`, `l1_emit_expr.lm2:300-319`). |
| 2 | The address of a method, `@Group\method` | `l1_emit_expr.lm2:1200-1271` | `noun = name`, `kind = structure`, then `target`, `container` | The same C name, by `L1Callee\reference` (`l1_callee.lm2:43-47`). |
| 3 | An argument that must be a TYPE (`sys\alignof(T)` and the like) | `l1_emit_expr.lm2:1013-1027` (`type_argument\is`), `:1080-1086` | `kind = type` | A yes or no. Without a walk it refuses with the rule `type_class`. |
| 4 | A cell whose head is a record of the declarations is a declaration (`c.timespec: reading := …`) | `l1_emit_stmt.lm2:391-400` | `noun = declaration` | A yes or no; 0 without a walk. |
| 5 | The collision of a name with a reserved internal control head | `l1_emit_stmt.lm2:615-640` | `calls\arena`, `calls\roots`, `calls\declarations`, and `BindingControl … visible` | A refusal. Skipped when the statement printer is called with no unit (`callee_root = 0`, `:622-623`). |
| 6 | Which Structures of the unit are functions | `l1_emit_fn.lm2:277-287` (`listed\test`), used at `:389-390`; filled by `L1Unit … exports` (`l1_unit.lm2:63-80`) and by `bind_l1` | `work\items`, `work\count` | "a Structure listed by the work of the binding is a function, and so is a member of a top-level group named external" (`l1_emit_fn.lm2:274-276`). Without a work only the members of `external` are functions. |

**For a call, then, Binding gives the L1 writer one thing: WHICH Structure the head names.** The parameter list,
the hidden places and the result TYPE are not taken from it at all: the actuals are printed as the text has
them, in its order, and C checks the rest against the prototype.

## 2. What the walk already holds when it writes the call

| The fact | Where the walk has it |
| --- | --- |
| The method that is called | `state\callee`, set by the TYPE walk of the call (`walk.lm2:2516-2520`, `:2058`) |
| Its full path from the module down | written by `named_path` (`walk.lm2:2526-2543`): `PlacesCheck\pair\sum` |
| The actuals, in the order of the inputs | `emit` (`walk.lm2:2545-`) |
| The hidden places of the owners above the callee's group | `hidden` (`walk.lm2:2646-`), written after the other actuals |
| The result TYPE | the TYPE walk of the call (`walk.lm2:1931`) |

So the walk holds everything of row 1, and more. Today it writes the callee as its PATH, `Module\group\method(a,
b)` (`walk.lm2:2503`), and the L1 side has to find the Structure of that path again, which is the name lookup that
Binding does.

## 3. The smallest handover: the C name, written by the walk in the head of the call

The C name of a method is a function of its full path and of nothing else: "l_ + the readable part of the path
+ _ + the FNV-1a 64-bit hash of the whole path" (`l1_cname.lm2:1-3`), made by `L1CName\name(path, path_count)`. The
walk has that path in its hands in `named_path`. So:

1. **The walk writes the head of a known call as the C name of the callee**, `l_PlacesCheck_pair_sum_<hash>(a, b)`,
   by giving the path it already builds to `L1CName\name`.
2. **The L1 writer needs no change for it.** A head that no result binds is printed as it stands
   (`call_name\write`, `l1_emit_expr.lm2:319`), and a head that is one word has no path to search.
3. **The same for the address of a method** (row 2): the walk writes the C name.

No record is added, and no lookup is left: the fact travels in the text. The function itself gets its name on
the L1 side from the same rule, `L1Path\of` of its Structure and then `L1CName\name` (`l1_emit_fn.lm2:412-419`),
so the two agree as long as the walk writes a method under the same full path as it writes in a call.

**Not verified, for Sonnet:** that the path of `named_path` is byte for byte the path `L1Path\of` builds for the
same method in the unit that the walk writes (the same root, the same separators). The check costs nothing: a
call whose name differs from every prototype is an implicit declaration, which the C compiler reports.

**The other form, if the lead prefers the L1 text to keep paths (D).** The L1 writer computes the C name from a
written path of words itself, by the same `L1CName\name`, with no result. It needs one rule in `path_call\of`
to tell a call of a method from a call through a field of a record (`api\step(…)`), and that rule is a lookup of
the first word in the unit. That is more than form 1, for no gain I can see.

## 4. The other five uses, each without Binding

| # | The use | Without Binding | Open |
| --- | --- | --- | --- |
| 2 | The address of a method | The walk writes the C name (section 3). | How the walk writes `@Group\method` today: not read by me. |
| 3 | A TYPE argument | The walk has typed the expression, so it knows the argument is a TYPE. The L1 writer can answer the question itself from what it already holds: the closed set of system TYPE words and the records of the unit's declarations (`L1Headers\declared\named`, used the same way for a tls place at `l1_emit_expr.lm2:312`). That is a lookup in the declarations of the unit, not in the graph of the program. | Which `sys` forms with a TYPE argument the kernel's reach writes: Sonnet. |
| 4 | A declaration by a record head | Not needed if the walk writes every local in the single form `name :TYPE value`, which the L1 writer knows as a declaration by its shape. | Whether the walk writes any declaration in the block form: Sonnet. |
| 5 | The control-head collision | It guards the reserved heads of the internal control forms of the old lowering (`lower_control.lm2`). If the walk writes none of those forms, there is nothing to collide with, and the check is already skipped with no unit. | Whether the walk's L1 uses those forms: Sonnet. |
| 6 | The functions of the unit | The walk writes only the methods of the closure, so every CODE method of the methods root IS a function. `listed\test` needs that one rule when no work is given; the members of `external` are already found without a work (`exported_by\test`, `l1_emit_fn.lm2:389`). | That the walk never writes a Structure with CODE that is not a method of the unit. |

Row 6 is the only place where a line of an L1 writer has to change. Rows 2 to 5 change nothing or are settled by
what the walk writes.

## 5. What leaves with the bridge

By my call graph of 19 December the old path is in today's reach only through this bridge and through
`Extent` from the builder: `binding` 156 methods, `expression` 45, `typing` 21, `extent` 8, `lower` 7,
`binding_control` 2, `lower_synth` 1, 240 in all ([COMPONENTS](COMPONENTS-20261218.md)). With the call head written
as the C name and the rule of row 6, `flat_unit_probe.lm2:60-80` (the work, the refusal record, the walk of
Binding, `bind_l1`) is not needed, and `L1Unit\write` is called with `calls := 0` and `work := 0`. That is the
condition of "one clean graph" for the tool.

## 6. For the lead

1. **Which form** of section 3: the C name written by the walk (my recommendation: no record, no lookup, no
   change of the call printer), or the path kept in L1 and resolved by the L1 writer.
2. **Silent:** no document says how a known call is spelled in L1 text. The L1 specification gives `c.name` for a
   foreign symbol (§21) and the direct C call for a known native (§12), and the design note P2-C-BODIES 7q speaks
   of the path. A head that is the C name of a function of the same unit is neither a `c.` door nor a path; it is
   printed today because an unbound head is printed as written. If L1 is to stay a language with a rule for it,
   one sentence is needed in the L1 specification; if L1 is only the generated artifact, none is.

## 7. The lead's decisions (Opus, 19 December), and the sentence for the L1 specification

- The C name is written by the walk (form 1 of section 3). Sonnet has it.
- The documents must say what the kernel does, so one sentence goes into the L1 specification.
- **The author, 19 December, to fable_pc, on the point I had called silent (verbatim):** «L1 грамматика повторяет
  LMX а семантику L1 вы выбираете сами удобную для язка промежуточной трансляции в Си». So the spelling of a known
  call in L1 is ours to choose: the grammar is that of LMX (a word followed by its actuals is a call), and the
  meaning (the word is the C name of a function of the unit) is the choice made here. The point is not silent and
  is no question for the author.

**The proposed text.** A new paragraph of §12, directly after the first one, which ends "…their internal ABI is not
mandatory packaging for all static calls." (`docs/spec/L1_spec_en.md:317`), and before the paragraph that begins
"`sys.compile([@S])`":

> In generated L1 a known call, and the address of a known method, are written with the C name of the callee.
> That name is a function of the callee's full path alone, so a function, its prototype and every call of it
> carry one name. The translator resolves the callee once, while it writes the method; the translation of L1 to C
> looks up no name for a call.

The Russian edition, the same place: after the first paragraph of §12, which ends «…не становятся обязательной
упаковкой всех статических вызовов.» (`docs/spec/L1_spec_ru.md:310`):

> В порождённом L1 известный вызов и адрес известного метода записываются именем C вызываемого метода. Это имя
> зависит только от полного пути метода, поэтому функция, её прототип и каждый её вызов несут одно имя.
> Транслятор находит вызываемый метод один раз, когда пишет метод; перевод L1 в C не ищет имён для вызова.

`docs/spec/L1_spec_en.md` is a normative source of the catalogue (`tools/lmx_dev/catalogue.json:8`), so after the
edit the section is checked through `lmx-dev` (`get_spec_rule`, the text and its `sectionHash`).
