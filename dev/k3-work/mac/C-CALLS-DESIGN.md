# A call of a function of C, `c.name(…)`, in the interpreter (mac, 24 December 2026; for mac-opus, before any code)

Base read: c81693b3d.

## How a call reaches machine code today

The interpreter finds a method node, reads its native row from `Tables arena_key native`, converts the actuals by the row's shape and calls through the thunk of
that shape (`lm_native_thunks` / `lm_program_thunks`, kernel/native_thunks.lm2). A function of C has no node and no row: «a call of what is not one method of the
program» (interpreter.lm2:2358). Only `c.lmx_thread_current` is answered by hand (:2095).

## The door rule

A text from outside reaches compiled code only through method nodes that carry a native registration; it cannot name a row. A `c.` call is allowed only where the
calling frame is of the program's own text (`frame_top_to_int owned (state\frame state\own_top)`), refused otherwise as today. The count's case text is «own»
already: acceptance_run.lm2 sets the running Thread's graph to the case's root before the run, so no flag is needed (mac-opus).

## Decided (opus, 24 December; fable_pc may still object)

1. The kernel's own names get no rows in main's C: the kernel's methods are there as machine code. main's C does not change by a byte — one of the proofs.
2. The count is itself a program whose text the case and the kernel's modules are: its own build carries the rows, so the cost lies in the test.
3. A program gets rows only where the interpreter is reached in it, by the same question that decides whether the interpreter's methods are written into it.
   A compiled program that prints with c.printf and never interprets pays nothing.
4. Refused in words as section 4 says; setjmp and its like never.

## 1. Who writes the thunks and rows (fable_pc's judgement, dev/k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md)

The translator, never a list by hand. The wrapper is a THUNK, the projection of the call that stands in the graph, and no thing beside the graph. Conditions: it
stands in the translator's output only, never a Structure of the graph, never in `sys.toLmx`, not nameable from a text; the same writer and thunk form as the
methods' thunks; and its rows stand in a LIST OF THEIR OWN (name `c.x`, shape, entry), not among `lm_native_rows` / `lm_program_rows`, since every row of a method
has a Structure behind it and the shares to come lean on that. For every `c.name(…)` call written in a program that reaches the interpreter the translator keeps the
pair (name, shape of actuals, result as taken) as the walk knows them where it prints the call; each distinct pair is one thunk whose body is that very call.

THE RESULT (opus, 24 December; C99 is a rule of the book, LMX_semantics :72, :76, :3818-3821: no `_Generic`, no `__typeof__`): the thunk is made where the walk writes
the very call, and there it mostly knows what the result is taken as — a declared place, an assignment, an input, a `return`, a cast. The thunk's result is THAT
TYPE and C converts as in compiled code; a call as a statement gives nothing. The key is (name, shape of actuals, result as taken). A call inside an expression
with no TYPE from outside (`c.strcmp(a b) != 0`, `c.sqrt(x) * 2.0`, an actual of printf) is refused first, in words: «give the result of c.name a place of its
TYPE»; the 125 names are counted for how many stand so, and only then more is added (for numbers, C99 can tell the class by sizeof((e) + 1.0f) and
sizeof((e) + 1LL), not signed from unsigned; not for a pointer).

## 2. The signature

One thunk per (name, shape) answers the three kinds: a builtin (`__atomic_*`) is compiled inside the thunk; a variadic function (printf, snprintf) has one thunk per
list of actual classes that stands in the text; a plain function needs no header facts beyond the walk's actuals and what the result is taken as. The interpreter picks
the thunk of the name whose shape equals the classes of its actuals after the conversions the compiled call makes; no equal shape is a refusal.

THIRD CASE, after statements and declared places (opus by mac-opus, 24 December): where a call of C is one side of `=`, `!=`, `<`, `<=`, `>`, `>=` and the other side
is a WRITTEN number, the thunk holds the whole comparison, `return: c.strcmp(a0 a1) != 0`, its result an int: C itself knows what it compares (a pointer against 0
as good as a number), nothing is evaluated twice and no TYPE is told by hand. The key is (name, shape, sign, number); two places with one key share a thunk. The
interpreter, at an operation of such a sign, first looks whether one side is a `c.name` call and the other a written number, and asks for that row; no row refuses in
words. Everything else in an expression (`c.sqrt(x) * 2.0`, an actual of printf) stays «give the result of c.name a place of its TYPE». If the sign and number make
the keys many, they are counted over the calls and said before going on.

Counted (mac-finder, on debbf87d8, by line text): 566 `c.` calls, 128 names; statements 318, declaration or assignment 49, `if:`/`while:` 65, `return:` 34, cast 1,
inside an expression 99. Comparisons with a written number 109 (`!=` 63, `=` 46; the number 0 in 108, -1 in one; always on the right): 39 distinct keys — few.

## 3. The cost

To be measured over three programs: one with no `c.`, one that prints and never interprets (both byte for byte as today), one that interprets and calls.

Measured first (c81693b3d, the Mac): a program calling strcmp, printf, snprintf, strstr, fflush directly is 4459185 bytes of C; the same calls through five
hand-written wrapper METHODS 4464475: +5290 bytes, about 1.06 KB a wrapper (each with its module; a thunk without a Structure will be smaller). Translation
7.0-7.1 s against 5.8-7.3 s for five runs: no difference beyond the spread.

## Two questions of the prototype

* Two shapes that differ only in what C converts anyway (int and char actuals of printf): ONE row — after the default promotions they are the same shape; wider
  integers (long, size_t) keep their own, since a format reads them by their width.
* A call whose value is not used, or a function that gives none: the wrapper with no result (above).

## 4. What stays refused, in words

* a `c.` call from a frame that is not of the program's own text;
* a `c.` name with no row, or no row of the actuals' shape: «a call of a function of C that the program's own text does not call this way»;
* `c.setjmp`, `c.longjmp`, `c.va_start`, `c.va_arg`, `c.va_end`, `c.alloca`: they cannot work through a wrapper's frame.

## The eleven of the count

The count's build carries the rows of its case and the kernel's modules (decision 2), so every shape of the eleven is written there. Alone, the kernel's shapes would
serve the `__atomic_*` (kernel/memory.lm2), `c.strcmp` (interpreter.lm2:2580) and `c.fflush`; not `c.snprintf` of join_index (9 actuals; the kernel has 5 at most)
nor `c.strstr` of l1_unit. The published count (dev/k3-work/haiku/count/RESULT-f9373e0f9-root.tsv) stops at other refusals first; the names come from mac-opus's
later run (mac-finder, C-CALLS-ELEVEN.md).

## Where the generator goes (walk.lm2, c81693b3d)

The actuals' TYPEs are known where a `c.` call is typed (`foreign:` at :9908, each actual's `shown\type`); the typing gives no result TYPE. The result as taken is
known at the sites that take it: the declaration of a place, an assignment, an input of a call, `return:`, `cast:`; a call as a statement (:7026) takes none. So the
collection stands at those six sites, each asking `foreign:` for the shape; anything else is the refusal «give the result of c.name a place of its TYPE».

## Slice 1 (statement calls), by files

1. kernel/layout.lm2: WalkState gets the list of keys (name, shape), grown like `tests`.
2. kernel/walk.lm2 (:7026, a `c.` call as a statement, in a program that reaches the interpreter): each actual's TYPE by `state_slot_out_to_int type`, its class
   as NativeThunks spells a shape; the key recorded once.
3. kernel/translator.lm2 (:175): the list goes to NativeThunks write, which adds a table `lm_c_rows` {name, shape, entry} and one thunk per key to the added texts;
   the whole unit declares the table empty, a program's own overrides it (splice prints the program's tables over the ready ones).
4. kernel/interpreter.lm2: a `c.` statement whose name is not a method asks `lm_c_rows` by (name, shape of the computed actuals), only from a frame of its own
   (`frame_top_to_int owned`), and calls the thunk; no row refuses in words.

## Delegated

mac-finder: the inventory (done, C-CALLS.md) and the keys of the counted programs (asked, C-CALLS-KEYS.md). mac-haiku:
one test per form (done, c-calls/).

## 5. The rows and thunks as text (opus, 24 December): the forms of mac-haiku's eight tests

The list of the door is `lm_c_rows`, apart from the methods' rows. A row is {name, key, thunk}. The key is one string: what
takes the result, then the class of every actual, spelled as NativeThunks spells a shape (`@` any pointer to data). A thunk
has the signature of the methods' thunks, so the interpreter calls it the same way; `entry`, `failure`, `graph` are unused.

Declarations:

    struct: lm_c_row
        name :@char 0
        key :@char 0
        thunk :lm_native_thunk 0

Methods (each body is the very call):

    LmC:
        thunk:
            actuals :@@
            result :@
            failure :@
            entry :@
            graph :@
            return: int
            s0:
                lm_out :@int (cast: (@int) result)
                lm_out[0U] := c.strcmp((cast: (@@) actuals[0U])[0U], (cast: (@@) actuals[1U])[0U])
                return: 0
            s1:
                lm_out :@@ (cast: (@@) result)
                lm_out[0U] := c.strstr((cast: (@@) actuals[0U])[0U], (cast: (@@) actuals[1U])[0U])
                return: 0
            s2:
                c.printf((cast: (@@) actuals[0U])[0U], (cast: (@int) actuals[1U])[0U])
                return: 0
            s3:
                c.snprintf((cast: (@@) actuals[0U])[0U], (cast: (@uint) actuals[1U])[0U], (cast: (@@) actuals[2U])[0U], (cast: (@int) actuals[3U])[0U])
                return: 0
            s4:
                c.fflush(c.stdout)
                return: 0
            s5:
                c.__atomic_store_4((cast: (@@) actuals[0U])[0U], (cast: (@uint) actuals[1U])[0U], (cast: (@int) actuals[2U])[0U])
                return: 0
            s6:
                lm_out :@uint (cast: (@uint) result)
                lm_out[0U] := c.__atomic_load_4((cast: (@@) actuals[0U])[0U], (cast: (@int) actuals[1U])[0U])
                return: 0

The table (a function's name stands here as the writer gives it, the C name of `LmC\thunk\sN`):

    const:
        lm_c_rows :[]lm_c_row [["strcmp" "int @ @" s0] ["strstr" "@ @ @" s1] ["printf" "void @ int" s2] ["snprintf" "void @ uint @ int" s3] ["fflush" "void c.stdout" s4] ["__atomic_store_4" "void @ uint int" s5] ["__atomic_load_4" "uint @ int" s6] [0 0 0]]

| test | name | key | thunk |
| --- | --- | --- | --- |
| c_call_strcmp (`return: c.strcmp(a b)`, a method `return: int`) | strcmp | `int @ @` | s0 |
| c_call_strstr (`p :@char c.strstr(a "ll")`) | strstr | `@ @ @` | s1 |
| c_call_printf_int (`x :int`) | printf | `void @ int` | s2 |
| c_call_printf_char (`ch :char`, promoted) | printf | `void @ int` | s2, the same row |
| c_call_snprintf (`16U`, `7`) | snprintf | `void @ uint @ int` | s3 |
| c_call_fflush | fflush | `void c.stdout` | s4 |
| c_call_atomic_store_4 | __atomic_store_4 | `void @ uint int` | s5 |
| c_call_atomic_load_4 (`v :uint`) | __atomic_load_4 | `uint @ int` | s6 |

A comparison with a written number (third case) has the sign and number in its key: `"int @ @ != 0"`, the body
`lm_out[0U] := c.strcmp(…) != 0`.

A WRITTEN `c.X` actual (`c.stdout`, `c.stderr`) is no value of LMX: it goes into the thunk as written and its word stands in
the key, like the written number (proposed; for opus and fable_pc).

The C form of these thunks and of the comparison, with the program's `prototype:` lines for the two atomics, builds by
TinyCC `-Werror` and by `clang -std=c99 -pedantic -Wall -Wextra -Werror` (`-Wno-unused-parameter`) and gives the expected
values on the M1. The L1 text above has not been through L1Unit yet: there is no generator.

THE EIGHT TESTS AS WRITTEN CANNOT GIVE VALUES. Each reads its text at run time (`L1Graph … read`, then
`graph\parent := …`): that text is no cell of the program's graph, so `frame_top_to_int owned` says it came from outside,
and the translator never saw its calls. By the door rule it stays refused, with the door's words. For a value the same
call has to stand in a method of the program's own text, run through the interpreter; the eight then keep their keys, and
one of them stays as the proof that outside text is refused.

## 6. How a row is chosen where the arguments vary (printf, snprintf), C99 only

The key is taken from the call AS IT IS WRITTEN, by the translator for the row and by the interpreter for the look-up, by
one rule: the class of each actual after C's default argument promotions (C99 6.5.2.2: every integer TYPE narrower than int
and bool give int, float gives double), a pointer to data `@`, every other TYPE its own name (long, size_t, ulonglong stay
themselves: a format reads them by their width). The rule is applied to EVERY actual, the fixed ones too: the value is the
same and C converts it back to the parameter's TYPE, so nobody has to know where a function's varying part begins (no
header facts). The format string plays no part and is never read: it is an actual like any other; two calls of one key
share a thunk. The interpreter converts each actual to the class in the key and calls; no row of the key: refused. No
`_Generic`, no `__typeof__`, no thunk that takes a list at run time.

## 7. The counted programs that stop at a call of C (mac-finder, C-CALLS-KEYS.md; count RESULT-f9373e0f9-root.tsv)

No list of ten was found; that run has ELEVEN: writer_marks (fprintf), decimal_result (decQuadToString), include_inside
(isdigit), hex_reader, float_printer (memcpy), memory_returned (getrusage), decimal_field, decimal_field_minus,
decimal_fold_quantum (printf), graph_tool_types (fflush), float_midpoint (strtof). Their own files hold these calls
(methods of other files not followed); the lines were read, and each falls under a form:

| how the result is taken | names, as the programs write them | thunk body |
| --- | --- | --- |
| not taken (statement) | printf, snprintf, fprintf, memcpy, memset, fflush, getrusage, decContextDefault, decQuadFromString, decQuadFromInt32, decQuadToString | the call |
| compared with a written number | memcmp `!= 0`, strcmp `!= 0`, isdigit `= 0` | `lm_out[0U] := c.f(…) != 0` |
| a declared place | strtof into `:float`, strtod into `:double` | `lm_out :@float`, `:@double` |
| `return:` of a method | strtof, strtod, strtold | by the method's TYPE |
| an input of a method | strlen (hex_reader:168) | by the parameter's TYPE |

Written `c.X` actuals among them, which go into the thunk as written (section 5, proposed): `c.stderr`, `c.NULL`,
`c.RUSAGE_SELF`, `c.DEC_INIT_DECQUAD`. So slice 1 (statements) does not alone free all eleven: nine of them also need a
comparison or a taken value. Other actuals are values the walk knows (`@x`, a cast to a pointer is `@`, `sizeof` a size_t,
`ldouble` keeps its own name).

## 8. Rows of calls under `os:` (24 December 2026, for 205)

A call written only under `os:` has its thunk there too, or the one C text of all platforms names what a platform has not (`SO_NOSIGPIPE` under `mac:`, the author's server on Linux). The second byte of a key line is the platforms of the method that writes the call: a bit for each row of `Target` and the next for `default:`, told by the same question the writer asks for the `#if` of the method (`Walk state_to_int\platforms`). A key that several branches write has the union; all of them is a thunk with no guard.

The natives are L1, not walked: a method under `os:` there is the module itself for `default:` and the same path under the top group `os:` for a named branch, and it is called by its C name. So a guarded row names an unguarded thunk `thunk\sN` that calls `thunk_os\sN`; on a platform that does not write the call the body is `return: 1`. The count and order of the rows are the same on every platform.

Case `c_call_platforms`: names that only another platform has, in `win:`, `mac:` and `default:`, and a row after them that the interpreter runs. The tool of 204 does not build it.

## 9. Places of a C TYPE in the interpreter (25 December 2026, for 206)

A TYPE of C that the registry does not hold (`c.decContext`, `c.pthread_mutex_t`) has a size only the C compiler knows. The walk writes a key `c.T sizeof` wherever the program's text makes it zeroed (`sys.c\zero(c.T)`) or measures it (`sizeof(c.T)`), and the thunk of that row answers `sizeof(c.T)`. The interpreter allocates that many zeroed bytes at an address of 16 and gives them a TYPE of their own: `@v` is the address, which goes to C (`(cast: (@c.U) …)` included, and in a key it is `@`), and a copy of the whole object is refused. `c.T: u := sys.c\zero(c.T)` is read as such a place too, told apart from a call of C by what its cells are.

Case `c_type_place`. Of the 20 programs of `dev/k3-work/texts/c-type-cases`, none is now refused for a place or a cast of a C TYPE; those of `decimal` that still refuse ask for the library's methods, which are not in the program.
