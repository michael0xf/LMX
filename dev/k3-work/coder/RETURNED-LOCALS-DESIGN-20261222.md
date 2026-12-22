# Returned local storage (plan item 1): a half page for fable_pc and Opus (coder, 22 December 2026)

The rule: `html/LMX_semantics.en.md:1882-1896` and the author's words of 20 December (`LMX_blog/2026-12-20-returned-local-storage.md`).
Today: `return: @x` is refused (`return_local_address`, walk.lm2 `frame_address`). **The refusal sees only
a `@` written in the `return:` itself; `p :@int @x` then `return: p` is translated and returns a dead address.**
Shown by a run (18:52, the tool of the seed ce32a6b18): `int x = 5; int * p = &x; return p;`, not a word said.

**1. Which locals stand in the arena.** A local or an input `x` of a method, when the method's result can carry an address
(a pointer, a `@Model`, an Array reference) and the method takes `@x` anywhere; a local Array of a method whose result is an
Array reference. No following of aliases: `return: p`, `return: id(@x)`, `s\f := @x` with `return: s` are all covered, at the
cost of a cell for some addresses that do not leave. A method with a number result changes nothing.

**2. One pass.** The walk already collects the names whose address is taken before it writes (`Walk\state_pointed_to_int`, for
the whole unit). The same collection per method, over the method's graph, before its first line.

**3. The C.** One cell a call, made at entry (a place belongs to the activation, `:428`), a typed record of the Thread's arena:

```c
int *x = <new int record in the arena of Thread current()>;   /* an input: the cell takes the formal's value */
*x = 5;            /* every use of x is (*x), @x is x */
return x;
```

`return: @(a + b)`: a fresh record of the result's TYPE at that line, its address returned.

**4. What keeps it until endturn: nothing is needed.** The collector runs only at endturn (turn.lm2,
`Collection\arena_thread\collect`), when no C frame of the turn is left; it marks from the graph, the Thread, the mail and the
handed values, never from the C stack. The cell outlives the turn only where the program put its address into something
reachable, and the collector finds it there by the TYPE of that record. Not checked yet: that the mark follows a place of TYPE
`@int` into the cell (the first thing to try).

**5. Questions.** (a) My reading: `:1882` covers RETURNED values only. A store of `@x` into the graph, through an out pointer,
or an actual that a callee keeps, with no return, stays as C has it (native L2 checks nothing). Is that so? If the store into a
graph place is covered too, (1) loses its condition on the result: every local whose address is taken. (b) No memory at entry:
what does the method return — the only honest end I see is `abort`, as the watchdog's.

**Cases.** `losses_return_local`, `_input`, `_expression`, `_local_array`: PASS, and each reads the value after a second call
(two cells, the first keeps its value); new: through `p :@int @x`, through `id(@x)`, a recursion (a cell a call);
`losses_return_element` unchanged; helper's family P4 in the random methods.

## Decided (fable_pc and Opus, 22 December, about 18:55)

- Returned values only (a: yes). Native L2 checks nothing else.
- **The rule of (1) is a superset by decision**: a place `x` of TYPE T of a method whose result can hold a `@T` (the result is
  `@T`, or `@` with no TYPE, or a `@Model` with a field of `@T`, or an Array of such addresses), whenever the method takes
  `@x` anywhere — never narrowed to the `@` written in the `return:`. The kernel's `@status`, `@count` handed to a callee in
  methods that return `@KernelLmx` make no cell. Proof with the code: the list of kernel methods that get a cell, each looked
  at; the self-translation's time and peak unchanged.
- No memory (b): the method calls ONE method of the kernel for «the arena of this Thread cannot give a cell», which ends the
  process with a line naming the cause and does not return. **Not written yet: a Thread ends alone on its memory.** A local
  Array today does not look (a null arena answer is written through); it goes to the same method later.
- A transparent input is the caller's place and gets no cell. `return: @(a + b)` makes its record at that line, once.
- **Until the step lands, a known fault of the tree: `p :@T @x; return: p` returns a dead address with no word.**

## The collector (proof done: `tests/returned_cell.lm2`, PASS)

A cell whose address stands in a place of TYPE `@int` survives a collection and reads 5; blocks filled with cells nothing
reaches are freed. The sweep frees whole blocks only, so a dead cell beside a live one stays. `collect` does nothing on a
canonical arena and answers 0: `tests/array_commit.lm2` collects on such an arena, so its check of survival proves nothing.


## For the day `@@S` is written (Opus, 22 December, evening)

**A pointer place leaves only by a result of its own TYPE**, not by an untyped `@`. Tried with the wider rule: `Memory\cell_acquire`
(`loaded :@ 0; __atomic_load(… @loaded …); return: loaded`, result `@`) got a cell on every atomic load, the self-translation
went from 81 s to 109 s, and the address never left. Today no program can take the address of a place `a :@S` (the admission
check refuses `@a`), so nothing of this is in the walk.
