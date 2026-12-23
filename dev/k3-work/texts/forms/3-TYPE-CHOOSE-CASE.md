# 3. `type(x)` as a value, `choose` and `case` (texts, 23 December 2026)

**Accepted by fable_pc and `opus`** the same day; slice 2 is written by texts.

Blocks 58, 105, 107, 103, 104, and 106. `S` is `html/LMX_semantics.en.md`, `G` the grammar. **D** is mine, not his. The kernel was read, not run.

**What he did not name:** nothing in slices 1 and 2. Slice 3: a library method that gives a running program the address of a shared description.

## His sentences

- G:1114 «`choose` resolves in the current frame; the current path Structure is supplied implicitly. It considers only direct `case` branches and returns a pointer to the first match: `satisfies` for Structures, base-type
  agreement for primitives.» The same: S:2140, S:2148.
- G:1097, G:1120 «A computed step selects an address»; a computation in a path «must yield a pointer when its result continues navigation».
- S:2140 «The `case` modifier applies only to its direct children: `double:` and `float:` here are ordinary branch Structures, not variable groups.» His word of 16 December: «case отменяет все специаьные слова на у своих
  детей» (`LMX_blog/2026-12-16-names-restricted-only-where-compiled.md:6`).
- S:2148 «Different owners have their own branches. The literal field path remains `math\T`; a shared type descriptor is not itself invoked.»
- S:2047 «`type(x)` returns the `lmx` value from the `type` field of the `{type value}` record. For a frame variable this is its declared type even after structural admission. … Constant primitive, pointer and Array types
  use shared descriptions. … A user Structure is its own type».
- S:2093 «Since `savedType` is declared as `lmx`, `type(savedType)` gives `lmx`.»
- S:950-951, the path through a modifier: `D\Inner()` fails, `D\const\Inner()` finds it.

## What is known at translation, and what is in C

`type(x)` of a declared x is its declared TYPE, so in `choose(type(pixel))` everything is known: the owner, the TYPE, the branch. The step leaves nothing in C; the call is an ordinary direct call:

```c
got = l_light_case_int_white_<hash>();      /* light\(choose(type(pixel)))\white(), pixel :int */
```

The TYPE of the call is the `return:` of the chosen branch: `int` here, `double` where `pixel` is `double`.

## Slice 1: the path that names `case` (106)

`math\double\sqrt(4.0)` of the program `e106` is my reading of a wrong path: `case` is a written node, so by S:950-951 and by his own `math.sdl\case\double\x\sqrt` (G:1093) it is `math\case\double\sqrt(4.0)`. By reading, the walk
takes that path already: `case` and `double` are Structures with a method below them. To do: run it. The short path is refused by name, as for `const`: `walk.lm2:714` `passed_over` asks `Modifiers`, which does not know
`case` (`modifiers.lm2:74-78`). `case` must not simply be added there: what stands under those modifiers is declared for the frame, and a branch named `int` is not. `passed_over` asks for `case` beside them.

## Slice 2: `choose(type(x))` as a step (58, 105, the last line of 107)

- **The question «which branch of this owner has this TYPE»** is one method, `Modifiers\arena_owner_types_count_found_to_int\branch` (the TYPEs of several operands have their place in it; today one): `case` is a modifier, and the walk, the interpreter and later the operators by TYPE
  (step 2 of fable_pc's OPERATOR-BY-TYPE-20261223.md) ask the same. How the branches of a SIGN are reached from its record in `sys.operators` is not said here: the record holds the address of a method (S:590), no Structure of branches. It goes through the `case` Structures that stand directly in the owner, in order, and through their children; the head of a child is read as a TYPE
  word, and the first with the same description is the answer (`Admission\arena_left_right_to_int\same`, so that `uint` and `uint32_t` are one).
- **The walk**, `state_step_to_int\advance`: a step without a name refuses with `path_noname` (`walk.lm2:7626`). A group of one call `choose` whose name no visible declaration takes is this step: the actual gives the TYPE, the
  branch becomes the container, and the path goes on. A program's own `choose` is a call that runs: `path_computed`, not written.
- **The actual**, three forms with a known TYPE: `type(e)`, the TYPE the walk gives to e; `T`, the automatic input of `1-CALL-RESULT.md`, in each variant its own; `T`, a place `:lmx` declared with `type(e)` that nothing
  writes and whose address nothing takes (D; else its value is of the run).
- **A block under `case` is no variable group** (S:2140), but the walk cannot tell it yet: three tests of the kernel have a METHOD named `case`, and in its body `size_t: a b` is a block of variables. So the step by `choose`
  takes the branch itself, whatever it holds, and `declaring` and `headed` stay as they are; a branch that holds only `x := 1` is not reached by the written path `case\int\x`. Found while writing the code.
- **The interpreter**: `state_holder_to_int\based` takes each step by its name; a step without one asks the same method, with the TypeRef of the place's record.

## Slice 3: a description as a value (103, the rest of 107)

- A place `:lmx` holds the address of a Structure; in C it is `@KernelLmx`. No test of the kernel has such a place: the writer looks first at what a local `:lmx` does today without `type`.
- `type(x)` outside `choose`: for a Structure its node in the graph (`graph_node`); for a shared TYPE the address of its description. A program has it at run: `Arrays\offset_levels_axes_count_to_ref_lmx\array` gets a
  description by the offset of the base among the system TYPEs, the levels and the axes. That part of it becomes a method of its own in `types.lm2`, and `array` calls it.
- One description is one address (`Types\arena_element_axes\intern`), so in 103 `shortType = longerType` holds although the lengths differ. Links are compared by `=` and `!=` already.
- The interpreter: the TypeRef of the record; a place `:lmx` is not read or written by it yet (`pointered` answers 0 for it).

`sys.descriptor` (104) comes after: for a description it gives the description itself; for an Array a Structure with the addresses of `parent`, `length`, `storage` (S:2214 has its use). It is not designed here.

## Refused by name

By his sentence, `errors`: the owner has no `case`, or no branch of the TYPE, which is known: no pointer goes on (D from G:1120); `math\double\…` past `case`. Not written yet, `unwritten`: `choose run`, a TYPE only the run
knows; `choose structure`; `choose pointer`, a pointer or an Array, for which he names no rule; `choose several`, more than one TYPE; `type number`, a bare number; `type@`; `switch`; `dispatch`.

## Cases

| Block | What | Value |
| --- | --- | --- |
| 58, 105 | `pixel :int 0`: `light\(choose(type(pixel)))\white()` | 255 |
| — | `pixel :double 0`: the same, into a `double` | 1.0 |
| — | `pixel :char 'a'` | refused: no branch |
| — | a second `case:` in `light` with `int:` again | 255: the first |
| 106 | `math\case\double\sqrt(4.0)`; `math\double\sqrt(4.0)` | 2.0; refused |
| 107 | `x :double 4.0`: `math\(choose(type(x)))\sqrt(x)`; `T :lmx type(x)`, `math\(choose(T))\sqrt(x)` | 2.0; 2.0 |
| 103 | `shortType = longerType` | 1 |
| — | `type(savedType) = type(shortType)`, both `:lmx` | 1 |
| — | `T: left right` with `math\(choose(T))\sqrt(left)` in the body, called with `double` and with `float` | two functions, each its branch |

255 and the one description of 103 are the book's; the rest is mine from his rules. `e107` prints nothing of what it computes: it should compare both results with 2.0. **The gate:** no source of the kernel has `choose` or `type(`, so
its C stays byte for byte.

## Decided by fable_pc

1. **A branch for a Structure**, `case: Point: …`: its head is read as a TYPE, as the head `int:` is, and `satisfies` checks the TYPE of the value against that Structure. One rule for every branch: the head names a TYPE.
2. **A `case` for two TYPEs** is a branch inside a branch, `case: int: case: double: …`. His first form of 13 December, `struct\choose(type(a))\choose(type(b))\field` (`LMX_blog/2026-12-13-choose-ordered-types.md:6-8`), is that by the rule
   above, and he wrote the other two beside it as the same selection. So `choose` with several TYPEs is the same steps in order: `choose several` has its rule and is only not written yet.

## Open: the result of a method that returns `lmx`

A bare variable `ptr :lmx @S` gives the address it holds; only a link, the mention of a Structure by its name, is expanded (fable_pc, 23 December, by the author's words in `LMX_blog/2026-12-23-lmx-variable-is-a-pointer.md`).
For the RESULT of a method that returns `lmx` the book says otherwise: section 6.2.1, step 4, «A computed lmx is obtained once and follows the same grouping rule», and the author on 1 December: «раскрывается любой lmx, и результаты вычислений». By his words of 23 December it would be a pointer like the variable.
No code depends on it. It goes to the author, with both sentences, when a program needs it; until then the first row of the table of 11.1 stays as it is.
