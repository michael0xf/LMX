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
