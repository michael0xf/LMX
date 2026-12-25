# Item 28, `(i)name`: half a page before any code (examples, 25 December 2026; kernel 215, fd4d6a9c3)

**The rule.** Repeated declarations are allowed and want an explicit `(i)` (the author, LMX_blog/2026-12-01-lmx-revision.md); «With repeated names, `(i)a := value` specifies the occurrence» (semantics, declaration selection); 7.2.1: `Model\read(5,8)` and `read((0)x := 5, (1)x := 8)` give 8, `read(x := 5)` is ambiguous.

**A place of its own in C.** Occurrence 0 keeps the name; occurrence k ≥ 1 of the same level is `lm_<k>_<name>` (`lm_` is the translator's). A program without repetitions gets the same C byte for byte, and so does the kernel.

**One place that resolves (i).** The walk resolves a number today in three places: the counted step of a path (`counted`), the counted step that is called, and the run over occurrences; all three ask `state_holder_name_to_size_t\occurrence(state holder name number …)`. That method serves all. Missing is one method above it that takes the composite word `(n)name` and answers the cell and the C name, asked by the five places that have none: an expression's word, the left of an assignment, a declaration (local and header formal), a call by position (the header), a named actual `(i)name := v`. A repeated name without `(i)` is refused 11 in the words that exist: «the name is declared more than once at this level; write (i)name».

**Today, the translator.** `a :int 1` twice with `(1)a := 9`: 15 `operand_field`; a field twice read by a method, or two inputs of one name: 15 at the header; only the path from outside, `Model\(1)x`, works.

**Today, the interpreter (the answers to hold to, tool built by itself from 215).** `(1)a := 9; (0)a*10 + (1)a` → 19; `read: return (1)x` → 8; `read(5, 8)` → 8; `read((0)x := 5, (1)x := 8)` → refused «a named argument of this form is not interpreted yet»; **`read(x := 5)` → 8: WRONG, the book says ambiguous** (a defect of the interpreter, silent today).

**Rows of the share.** `control_calls_single_c22` (19; no row runs it today), and the five texts above, each both ways, `read(x := 5)` as `refused:11`.

**Size.** Medium to large: the C name goes through headers, locals, calls and assignments; a first share can be the locals and the DATA read (`(i)name` in an expression and on the left), the inputs after it.
