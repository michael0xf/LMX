# «A call of a method reached through a path is not written yet»: the 97 programs (mac, 25 December 2026; asked by opus, no code)

Source: `dev/k3-work/finder/BOOK-FINDS.tsv` (3555938da2), programs in `dev/k3-work/astra-web/books`. Definitions found by mac-finder; lines are of `html/LMX_semantics.en.md` unless another file is named. The order below is what mac proposed; fable_pc judged it after (`dev/k3-actors/fable/LANGUAGE-METHODS-BY-NAME-20261225.md`).

## The program's own methods through a path: 7

`Data\edit()` of a `const:` Structure (s1636/02a, 02b); `Box\independent\Part\read()` (s1675/01a, 01b); `Store\make()[Step\i()]`, an index of what a call gives (g0728/03a, 03b); `Light\(choose(type(x)))\black()`, a computed step (s2255/03b). A plain `F.run\status()` works, so the cause is in the wrapper step, the computed step or the index of a result; it is not yet found.

## Not a path: 6

`import: @Library` inside the body of a method (s0377, s2933: 5 programs): that receiver is not written there. `Target\x: j` (s0504/01b) now gives another refusal (the name declared twice).

## Words of the language: 84

The kernel does not know them, and the refusal «reached through a path» misleads: the message should say there is no such method.

| order | name | programs | defined | what it is |
| --- | --- | --- | --- | --- |
| 1 | `satisfies` | 14 | :1083 | a check of TYPEs; the walk has the admission (`state_admission_to_int\admits`), the call and the answer in the interpreter are missing |
| 2 | `copy`, `merge` | 9, 6 | :322, :229 | operations on the graph; the walk knows them in DATA, not as calls |
| 3 | `retryable` | 7 | :1890 (`retry` :1735) | control; the labels of `retry` are checked already |
| 4 | `partial` | 22 | :2658 | a change of signature: a callable with a captured prefix; the largest and dearest |
| 5 | `splice`, `replaceRange`, `foldl`, `hasPrefix`, `hasSuffix`, `optional` | 16 | :2745, :2695, :2765, :2769 | a library in L2, not the kernel |
| 6 | `types`, `graph.names` | 4 | :2651, `html/operators/graph.en.md:48` | reading the graph |
| 7 | `call`, `dispatch` | 4 | :947, :2287 | preparing a call from a Structure |
| 8 | `yield` | 2 | :1902 | suspending an activation; the hardest |

The interpreter has only `type` and `choose` of these; the walk has `copy` and `merge` as sources of DATA and `import` at the root.
