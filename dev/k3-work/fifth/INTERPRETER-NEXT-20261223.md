# What the interpreter still refuses (fifth, 23 December; for fable_pc and Opus)

**Counted:** every method body (a named child with code of a group that describes its result) of the 256 files of `kernel-3/tests`, run once by the interpreter of my folder:
**2539 bodies, 313 reach `return`**. Each stops at its FIRST refusal, so a form behind another is not counted yet.

**How it was counted, and what that distorts:** one file = one graph (no kernel modules, no `layout`); an input with no value was given 0; 20000 statements as a limit. Run, not read.

## Forms to write, by bodies that stop there

| bodies | the form | the words today | note |
| ---: | --- | --- | --- |
| 467 | a TYPE named by `import:` (`p :@KernelArena` 404, `@KernelLmx` 47, others 16) | a place of this TYPE | the word is looked up in the built-in TYPEs and the lexical Structures only; the imports are not asked |
| 238 | a local declared with no value (`x :@T`, `n :size_t`) | a declaration of this form | |
| 160 | a string as a value | a value that is no integer | |
| 129 + 16 + 7 | a block declaration by its TYPE (`int: a := 0, b := 1`, `size_t: …`) | a name no place has; a call of what is not one method | the TYPE word is read as a name or a callee |
| 45 | a result that is no integer (pointer, float) | a method whose group describes no integer result | |
| 29 | a block declaration of pointers (`@T: a, b`) | a statement of this form | |
| 21 | **a comment in CODE** (`#`) is taken for a statement | a statement of this form | plainly mine; small |
| 21 | a pointer place given what is no pointer of its TYPE | a pointer place takes a pointer of its TYPE or 0 | admission by structure is not interpreted |
| 17 + 14 | `@` over a path or over what is no place | an address of this form; the address of what is no place | |
| 12 | `cast:` | a call of what is not one method | |

## One refusal whose words mislead

**517** bodies stop at «a value that is no integer» where the value is a declaration that holds NO value (TYPE of family 43). The words should say so. How many of them would
also stop in a real build is not known: many are names of an outer group read with no caller.

## Artefacts of the count, not forms (do not plan from them)

- **180** path calls of what the one-file graph does not hold (kernel modules, `c.` functions). NOT only an artefact (fable_pc): with the kernel's modules in the graph
  these are the largest real class, since the kernel's own `test` cannot run a page without memory and files; the interpreter is to call native bodies too
  (LMX_semantics :491 «an interpreted Thread lets the interpreter run the retained graph or call that native body», :1277; slice 2 of
  `INTERPRETER-FIRST-20261222.md`). How a body of any signature is called is a design: half a page to fable_pc before code.
- **119** «a dereference of a null pointer»: the 0 my count gave.
- **33** «a path that names no one value», **33** «a write to what is no place of an activation», **14** «the call names an input the method does not have»: not looked into.

## The order I propose (D)

1. The comment (21), the words of «no value» (517 read rightly after), a local with no value (238), the block declarations (152 + 29): small, all inside `interpreter.lm2`.
2. TYPEs named by `import:` (467): the one large form, and it needs a rule to be told: where the interpreter asks for an imported name (the translator's own lookup is the
   candidate; I have not read it yet).
3. Strings (160), results that are no integer (45).
Then count again with the kernel's modules in the graph, so that the 180 and the calls behind them are seen.

## fable_pc's remarks (23 December)

1. Imported TYPE names: the one lookup the translator has, never a second one in the interpreter; if it cannot be asked from outside the walk, move it to where both ask
   (`WALK-ONE-QUESTION-20261222.md` section 3). Bring its file:line only if that is more than a call.
3. Strings, non-integer results and floats are expected to be ONE widening of `loaded` and `stored` by the TYPE's family and the conversion table. If they cannot be one,
   say why before writing the second.
- «No value»: the words name the read of a place that holds no value; it stays a refusal at run (within the limit of :1435), not a form to write.

## The second count (06:50, after steps 1 to 3; the kernel's modules joined to each file)

**1488 bodies** (groups are no longer counted as bodies: the first count took a group that describes its result for one, about 1050 false bodies), **425 reach `return`**.

| bodies | what stops there |
| ---: | --- |
| 214 | **formals declared as a block** (`@KernelLmx: service letter`) are not counted as inputs: «more arguments than the method has inputs» at a path call |
| 183 | a place of this TYPE |
| 167 | a dereference of a null pointer (the count's zero arguments, an artefact) |
| 105 | a call into C or a built-in: `c.strlen` 42, `c.lmx_thread_current` 29, `c.getenv` 21, `length` 11, `c.strtod` 2 (slice 2, the native call) |
| 69 | a write to what is no place of an activation |
| 51 | a path call not found |
| 45 | a result that is no integer and no pointer |
| 34 | a path that names no one value |
| 24 + 23 | a cast to this TYPE; a value that is no integer |
| 16 + 14 | an address of this form; an operation of this sign |

Written since the first count: comments, «no value», locals with no value, block declarations in CODE, imported TYPE names (the walk's lookup), strings, casts, callees and paths
through `immutable:` blocks. **Next: the block formals.**

## The third count (08:01, with the kernel's modules joined; block formals, the walk's TYPE heads, `@` over a path, procedures)

**1484 bodies, 458 reach `return`** (was 425 of 1488). What stops the rest, largest first:

| bodies | what stops there |
| ---: | --- |
| 198 | a dereference of a null pointer (the count's zero arguments, an artefact) |
| 192 | a place of this TYPE |
| 180 | **`sizeof(…)`** is read as a call of a method `sizeof`: it was hidden behind earlier refusals |
| 179 | calls into C (`c.strlen` 49, `c.calloc` 32, `c.lmx_thread_current` 29, `c.puts` 28, `c.getenv` 21, …) and `length` 12: slice 2 |
| 54 | a path call not found |
| 52 | a write to what is no place of an activation |
| 34 | a path that names no one value |
| 26 | a value that is no integer |

Three files crashed the count (`return: value` where the group describes no result), a fault of the slice's procedures; mended the same hour, two check lines.

**Next: `sizeof`, then the places of a TYPE.**

