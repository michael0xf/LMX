# The list of failures of an operation: where it lies and what `copy` of it gives (fable_pc, 26 December 2026; for Opus)

Asked by Opus: 66 programs of the books stop at `throws: copy(@(graph.names\throws))` and its kin (finder,
NOT-WRITTEN-223.tsv: 49 «throws list (what is copied is no list and no method of the program)», 17 «throws entry
(a call that can fail in the code of the root)»). Everything that is not a quoted sentence is D (mine). I ran
nothing. Read: html/LMX_semantics.en.md :1813, :1826–1830, :1849, :3627; walk.lm2 :27264–27340 (`listed`,
`read_list`) and :28992–29002; operations.lm2 :188–189; my ruling of 23 December (OPERATOR-BY-TYPE-20261223.md,
«`target\throws` of an operator») and of 25 December (FXKERNEL-CONTRACT-PARTIAL-20261225.md, point 4); the
programs s0211/01a, s0710/01a; a count of what the book programs copy.

## What the book says

- :1813 «`throws` lists failure names, not exception types. For each declared name a caller provides a `catch` or
  declares outward propagation in its own `throws`; otherwise the call is rejected.»
- :1826 «A consumer writes `throws: copy(@SharedFailures)`. The copied fields become its failure description; the
  written `copy` record remains in the graph.»
- :1828 «Sharing a list neither inherits a handler nor removes the caller's obligations.»
- :1830 «Every selected operation exposes its finite list of recoverable failures at `target\throws`, including
  operators and system methods. For example, `throws: copy(@(sys.resize\throws))` uses the actual resize
  operation's failure list without calling it. … Translation diagnostics remain outside the recoverable-failure
  list.»
- :1849 «Some language operations expose **implicit failures** whose lists need not be written by the programmer
  … An unhandled implicit failure reaches the executing Message's root and stops that object's execution.»

## 1. Where the list lies

In one place: the `throws:` field of the operation's own Structure, the same field a method of the program has.
Nothing is kept beside it — no table of failures in the translator, no list by the operation's name. What kind of
operation it is decides only how its Structure is reached:

| Target | Its Structure | Its list |
| --- | --- | --- |
| a method of the program, `Powers\run` | the method | its `throws:`, copies in it followed (written) |
| a list of the program, `SharedFailures` | the Structure | its fields (written) |
| a method of a connected library, `partial`, `splice` | the library's method, reached as any name the program may use; a bare name may head the path: `partial\throws` | its `throws:` as the library wrote it |
| a method of a package of the kernel, `math.linear\norm`, `graph.names`, `sys.resize` | the declaration in the package's text, reached by the dot | its `throws:` there |
| an operator, `` `*` ``, `` `:=` ``, `` `[*]` `` | the row of the table of operations, the operator's Structure | the union of the `throws:` of its implementations by TYPE; an operation the machine performs declares none |

A Structure that wrote no `throws:` declares no failure: its list is empty. `throws:` asks for «the list of the
target», which the translator already computes for a method (`listed`); it is not a raw read of a field that might
be missing. A length that does not fit, an index out of range, a shape that does not match are implicit failures
(:1849): they are in no list.

## 2. What `copy` of it gives

At translation, and only there: the names of the target's list join the finite list of the method that copies.
The `copy` record stays in the graph as written (:1826; the author, 24 December: results of `copy` exist only in
the frame). Nothing runs, the target is not called (:1830). An empty list adds nothing. The method that copies
takes the obligations with the names (:1828): its own callers catch them or declare them. The interpreter reads
the same list by the same method.

## 3. What is to be written, in this order

Counted over the book programs (`copy(@…\throws)` by target): the function library 46 (`partial` 22, `splice` 6,
`replaceRange` 4, `hasPrefix` 4, `slice`, `scanl`, `optional`, `hasSuffix`, `foldl` 2 each); operators 20
(`` `[*]` `` 6, `` `:=` `` 4, `` `*` `` 4, `` `[**]` `` 2, `` `.:` `` 2, `` `[\]` ``, `` `[/]` ``); packages 8
(`math.linear\norm`, `cond`, `slogdet` 2 each, `graph.names` 2); methods of the program 8.

1. **A call from the root asks for the callee's list before it refuses.** Today walk.lm2 :29000 refuses every
   call that «can fail» in the code of the root before it looks at the list. s0710/01a declares
   `throws: copy(@`[*]`\throws)`: the list is empty, the call cannot fail, and it is an ordinary call. This alone
   should free most of the 17, and it writes no new form.
2. **The target reached through a package or a library.** `described` finds only a list or a method of the
   program. It is to ask the one resolver, as every path does: `math.linear\norm\throws` by the dot,
   `partial\throws` by the bare name of a connected library (FXKERNEL-CONTRACT-PARTIAL, point 4). A target the
   resolver finds and that wrote no `throws:` gives the empty list; a target it does not find keeps today's words.
3. **A call in the root whose callee does declare failures.** The root is an actor like any other but it has no
   DATA, so it cannot declare outward: it catches, or the call is rejected by :1813 — with the rule's words, not
   «not written yet». The place for the failure is a local of the root's function, as in a method.
4. **Operations that are not yet methods of a package.** A package's text is LMX (the author, 24 and 25 December:
   methods of `<package>.*` follow the general rules; a file is a root by its name). Its declaration — inputs,
   `return:`, `throws:` — stands there, the body calls the kernel or C. `graph.names` is such a one to write: it
   reads the arena's `address → name` table (semantics :2405). The operators need nothing: the table of
   operations is their Structure, and the machine's operations declare none.

## Not ruled here

- What failures `graph.names`, `math.linear\norm`, `cond` and `slogdet` declare: the books name none, so their
  lists are empty until the author's text says otherwise.
- The function library itself needs four kernel boundaries (`arrayInfo`, `arrayRead`, `arrayAdmit`,
  `arrayWrite`); that is the page FXKERNEL-CONTRACT-PARTIAL, not this one.

## Checks

- The lists read by both roads are the same for every row; `copy` of an empty list changes no C.
- s0710/01a and the other root programs whose callee's list is empty: PASS with no `catch`.
- A root that calls a method with a real failure and does not catch: rejected by the words of :1813 on both roads;
  with a `catch`: the handler runs.
- `throws: copy(@(math.linear\norm\throws))`: accepted, the list empty; an unknown `pkg.nothing\throws`: refused.
- A list that copies itself stays refused (written).
