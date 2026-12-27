# A root group called by its bare name: what the books say (mac-finder, 27 Dec 2026)

Asked by opus. Search only; the places are quoted, not decided. Quotes are word for word from `html/*.en.md`
(English editions; the Russian `DECISIONS.md` headings are cited as they are written). Line numbers are of the file as on main.

Scope: all 356 `html/**/*.en.md` files; every fenced block was checked for a column-0 group name that is also called as
`name(` in the same block (not preceded by `\` or `.`), and for a column-0 group with a `return:` child.

## 1. Examples with a root group called by its bare name

Only one example in the books calls a column-0 group by its bare name with a `(`:

| file:line | the example (whole, as in the book) | what the call is |
| --- | --- | --- |
| `html/LMX_semantics.en.md:3899–3905` | ```seen :int 0`` / `x :int 5` / `C:` / `    \seen := x` / `Main:` / `    x := 9` / `    C()``` | `C()` inside root group `Main` calls root group `C`; procedure (`C` has no `return:`). |

Introduced by `html/LMX_semantics.en.md:3896`: «This fragment defines callable bodies as data. An already running program or handler can call `Main()`; the name itself has no startup role.»

Continued at `html/LMX_semantics.en.md:3908`: «`Main` sets its own `x` to 9. In `C()` this value fills the input `x` of `C`. The explicit write to `\seen` stores 9 in the graph.»

Near-misses, not root groups:

| file:line | example | why it is not one |
| --- | --- | --- |
| `html/LMX_semantics_guide.en.md:524–527` | `state :@ @closed` / `state()` / `state := @opened` / `state()` | `state` is a pointer at root, not a group; `closed` and `opened` are not in the block. Introduced at `:521`: «Call a known method by name, for example `closed()`.» |
| `html/LMX_semantics.en.md:995–998` and `html/LMX_semantics_guide.en.md:1473–1484` | `D:` ... `const:` / `    Inner(return: 7)` / `    Call(return: Inner())` | `Inner` is under `const`, not at root. Bare name found, result not obtained (see 4). |

Excluded: `html/LMX_grammar.en.md:334–336` (`f(a b c)`, `f: a b c`) is a Frame, not a call.

**No book example has `return: bare()` in which `bare` is a column-0 group.** The only call of a root group by bare name is a
procedure call (no result consumed).

## 2. What makes a group a method

| file:line | sentence (word for word) | what it says |
| --- | --- | --- |
| `html/LMX_semantics.en.md:349` | «**CODE** is the Structure `C` that we call. **DATA** is its immediate parent, so `DATA = parent(C)`. It describes inputs, defaults and the result. A target without a parent has no DATA.» | A method is a Structure that is called; its DATA is its immediate parent. Nothing said here makes a group a method by its children. |
| `html/LMX_semantics.en.md:893` | «Calling selects an ordinary Structure and executes its body. The selected Structure is CODE; its actual parent supplies DATA.» | Calling is what makes the body CODE. |
| `html/LMX_semantics.en.md:914` | «A **callable** is an ordinary Structure selected for execution. The call executes the selected C's own body as CODE.» | Same. |
| `html/LMX_semantics.en.md:318` | «The role of a Structure determines whether it is read as data, a declaration, a method call or an expression. For example, `x :int calculate()` lets a reader inspect the call `calculate()` itself.» | A group's role (DATA or CODE) is decided by how it is used, not by a marker written in it. |
| `html/LMX_grammar.en.md:589` | «`return: int` is in `SquareData` and specifies the result type of methods that use `SquareData` as their DATA. `return: x * x` is in the CODE of `square` and returns the product. The first `return` is alongside the declaration of `square` and belongs to `SquareData`; the second is nested in the body of `square`.» | A `return:` **beside** a method's name, in its parent, is the method's result description (DATA). A `return:` in the method's own body is CODE. |
| `html/LMX_semantics_guide.en.md:211` | «The outer `return: int` specifies square’s result type; the inner `return: x * x` returns the square of x. A headed form in CODE calls a method.» | Same, in the guide. |
| `html/LMX_semantics.en.md:324` | «A blank physical line closes all open blocks and resets the level to 0, as `---` does at level 0.» | `---` closes blocks. It does not mark a method. |
| `html/LMX_grammar.en.md:40` | «Besides indentation, a fence of 3–80 dashes can explicitly mark a boundary.» | Same: a boundary. |
| `html/LMX_grammar.en.md:542` | «A fence of 3–80 dashes after the leading zone serves the same purpose.» (the purpose is the level marker's: it «opens an anonymous Structure» at `:529`) | `---` is a level marker; no method sentence. |
| `docs/DECISIONS.md:541` (Russian heading) | «DATA метода — его непосредственный parent: там описаны входы, значения по умолчанию и результат» | Decision: a method's DATA is its immediate parent. Points to `LMX_semantics.ru.md#data-code-roles`. |

On the owner: the book says a method's DATA is its immediate parent (`:349`), and a target without a parent has no DATA. For a
column-0 group the immediate parent is the root (see 3). I found no sentence that requires a further owner around a method
for it to be a method.

## 3. Calls of a method that declares no result

| file:line | sentence (word for word) |
| --- | --- |
| `html/LMX_semantics.en.md:3622` | «In both native and interpreted execution, it starts as a procedure without DATA or user arguments.» (R0) |
| `html/LMX_semantics.en.md:3625` | «Main remains an ordinary name. A method description stored in DATA does not by itself become an entry point. For example, `Example\run()` is an ordinary call that must be reached by running root code or a message handler once its dependencies are available.» |
| `html/LMX_semantics.en.md:3641` | «R0 has no enclosing lexical scope.» … «writing a CODE call does not manufacture the child.» |
| `html/LMX_semantics.en.md:3643` | «R0 itself declares no result, so return at that entry is bare.» |
| `html/LMX_semantics.en.md:1026` | «The `return` field specifies the result requirement; without it, the signature describes a procedure—a call with no returned value.» |
| `html/LMX_semantics_guide.en.md:648` | «Bare `return` exits without a value; reaching the end of the body likewise leaves the call without a return value. A signature without a result description specifies a **procedure**.» |
| `html/LMX_semantics_guide.en.md:1688` | «The program root, denoted R0, starts as an ordinary L3Thread. Its entry is a procedure without DATA or user arguments.» |
| `html/LMX_semantics_guide.en.md:1692` | «Running root code or a handler can call `Example\run()`; that method's DATA remains its actual parent, Example.» |
| `html/LMX_semantics.en.md:3630` | «A parent equal to 0 is an ordinary Structure state. It occurs at every Thread's R0, at an independent constructed root …» |

The examples in section 1 call a procedure with no result consumed (`C()` at `:3905`; `state()` at `:525`, `:527`).

## 4. Sentences that forbid or limit a call by bare name of a root group

No sentence says a root group may not be called by its bare name. The limit is on **taking a result** from a call whose
parent has no result description.

| file:line | sentence (word for word) |
| --- | --- |
| `html/LMX_semantics.en.md:998` | «The later Call can find Inner by its bare name, but it cannot obtain a result from `Inner()`. Inner's actual parent is const, which has no result description.» |
| `html/LMX_semantics.en.md:1002` (table) | `Inner()` — «Find Inner by name. No result can be obtained: its parent const has no result description.» |
| `html/LMX_semantics_guide.en.md:1484` | «Call's DATA is D, whose return description is int. Inner's actual parent is the const record, which has no result description. Consequently the result-consuming `Inner()` is rejected before Inner executes. Bare-name visibility does not make D its parent.» |
| `html/LMX_semantics_guide.en.md:1507` | «The same rules apply to a result consumed at the program root.» |
| `html/LMX_semantics.en.md:893` | «Neither a name, a pointer nor an alternate route through the graph substitutes a different parent.» |
| `html/LMX_semantics.en.md:914` | «A bare name and an explicit path to the same C use the same DATA …» |
| `html/LMX_semantics.en.md:3641` | «If an accessible child is an actual immediate child of the root, `parent(child)` supplies the root reference. This is conditional on that graph relationship; writing a CODE call does not manufacture the child.» |
| `html/LMX_semantics_guide.en.md:1694` | «The designation R0 does not introduce a universal source name for the root; lexical paths and no-argument DATA queries do not provide that reference.» |
| `docs/DECISIONS.md:997` (Russian heading) | «R0 — актор как любой другой; отличается только заглушка» |

## Points that bear on the question

1. The book calls a column-0 group by its bare name only as a **procedure** (section 1). Taking a **result** from such a call
   is not shown anywhere in the books.
2. The sentence at `:998`/`guide:1484` rejects a result-consuming `Inner()` because its parent has no result description.
   By its words, a root group's parent is the root, and the root "declares no result" (`:3643`). The text does not say
   whether `:1507` ("The same rules apply to a result consumed at the program root") covers this case.
3. Your Probe example puts `return: int` **inside** `bare` (its own body). By `grammar:589` a `return:` beside a method
   describes that method; a `return:` in its body is CODE. The book has no case with `return:` inside a column-0 group that
   is also called by bare name.
4. `:3896–3899` declares root DATA (`seen :int 0`, `x :int 5`) while `:3622` says R0 starts "without DATA". The fragment is
   a file that a running program calls, not the R0 entry; the book does not connect the two.
5. The book uses `Example\run()` (`:3625`, `guide:1692`) as the form for calling a root-level method from root code. It
   does not show the bare form at root.

## Searches run

- All `html/**/*.en.md`: fenced-block scan for column-0 group names called as `name(`: 3 hits, 1 real (section 1), 2 excluded
  (grammar `f` Frame; guide `state` pointer). Result stored in the scan's output only; the scan is not in the repo.
- Word searches in `LMX_semantics.en.md`, `LMX_semantics_guide.en.md`, `LMX_grammar.en.md`: `bare name`, `by name`,
  `no result`, `declares no`, `procedure`, `is a method`, `method when`, `---`.
- `docs/DECISIONS.md`: headings and `R0`, `корн`, `bare`, `procedure`, `процедур`.
