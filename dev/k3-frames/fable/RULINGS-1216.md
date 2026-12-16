# Four rulings for kernel-3: `@`, the automatic type, the common type, conditions

By fable_pc for Opus, 16 December 2026. Each section gives the verdict, the rule text and what has to change.

The evidence is marked. **Recorded** means that a test reference of kernel-3 holds the result of the native program.
**Probe** means that [at_forms_probe.lm2](at_forms_probe.lm2) printed it on 16 December
([output](at_forms_probe.txt)). **Read** means that I read the code and did not run it.

## A. A separate `@`: refine

The main point is right: `@ x` is the type `@` followed by the value `x`, and `x @` is a value followed by the type.
[Grammar §3.2](../../../html/LMX_grammar.en.md#operators): "A unary operation always adjoins its operand: neither a
space nor a line break may stand between them."

These are two fields, so the spelling needs no refusal of its own.
[NS-22](../../../design/stage-2-parser/NO-SPACE-CASES.md): "`f(@ struct)` passes two arguments, or more, where
`f(@struct)` passes one." The consumer refuses a type where it wants a value.

The list of the glued forms is wrong in two places and incomplete in three.

| Written | What the parser gives | Evidence |
| --- | --- | --- |
| `a[1]@` | No separate atom. The square holds `]@` as its last field. | Recorded, parser set 239 |
| `"abc"@` | A refusal, code 18 | Recorded, parser set 256 |
| `1@` | One atom `1@`, which is no number | Recorded, parser set 241 |
| `(x)@` | A separate `@` | Recorded, expression `suffix_deref_group` |
| `f(x)@` | A separate `@` after the Frame `f` | Probe |
| `` `a b`@ `` | A separate `@` after the exact name | Probe |
| `x++@` | A separate `@` after the sign | Probe |
| `@\` | A separate `@` before the sign `\`. It is a prefix. | Probe |

The refusal after a string also follows from a rule: "A closing ordinary quote must be followed by a field boundary."
([docs/spec grammar §6](../../../docs/spec/LMX_grammar.en.md#c-strings)) The last row is a documented form:
"Standalone `\` denotes that scope and `@\` takes its address."
([Grammar §6.1](../../../html/LMX_grammar.en.md#field-paths-and-updates))

**The rule I support.** It speaks about an atom made only of `@` signs (`@`, `@@` and so on).

1. In a VALUE position it is the postfix dereference if it touches the end of its operand, and the operand ends with
   `)`, with the closing backtick of an exact name, or with a postfix `++` or `--`.
2. If it touches the `\` of the lexical scope, it is the prefix.
3. Everywhere else it is the type. This includes a separate `@` after a square, because a glued one is `]@`.
4. In a TYPE position it is always the type, also after `)`: `x -> ((int -> int) @)`.

**One limit.** The parser of kernel-3 loses the adjacency after `)`. `(x)@` and `(x) @` give one tree, and the two
arguments of `g(f(x), @)` give the tree of `g(f(x)@)` (probe). Until the parser keeps the fact, the type after `)` can
only be written as `(@)`: `g(f(x) (@))`. No source of kernel-3 needs that today.

An earlier version of this note said that decision K45 fits `@`. That was wrong. The fact belongs into the graph:
[ADJACENCY-1216](ADJACENCY-1216.md).

Two stored cases pin the withdrawn reading: `address_apart_then_step` (expression) and `path_address_apart` (typing).

## B. The automatic type: reading 1, with two refinements and one conflict

Two texts refute reading 2:

- [KERNEL_REQUIREMENTS](../../../docs/spec/patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md): "neither registration nor
  a field named T turns an ordinary lmx input into an automatic type argument";
- [Semantics §2](../../../html/LMX_semantics.en.md#process-type-context): "`T :lmx` declares an ordinary call input."

Refinements:

1. Every TYPE spelling of another input counts: `left :T`, `T: left right`, `context: x :T`, `items :[]T`, `p :@T`.
2. `return: T` alone is not enough. The type "is determined from available operands", and here no operand has the type
   `T`. So `T` stays an ordinary input, and `make(int)` fills it.

### The conflict

Two lines of `html/LMX_semantics.en.md` disagree about an ordinary call:

- line 605 supplies the type automatically "for ordinary call notation as well";
- line 2481 passes it by position: "The first input supplies the type, as in `identity(type(x) x)`."

Both cannot hold. "Unnamed arguments fill successive inputs starting with the first" (line 1125), and "arity is not
guessed to fit a signature" (line 2099). Line 605 is the later text. It came with the author's commit `c2ae59ed5` of
14 December, and line 2481 came with `a979fb661` of 13 December.

So `T` takes no position in an ordinary call either. A call can still name it: `T := type(x)`. These places follow the
former rule:

| Place | Now | By the rule |
| --- | --- | --- |
| `html/LMX_semantics.{en,ru}.md`, the row of `identity` | `identity(type(x) x)` | `identity(x)` |
| `docs/spec/TYPE_DECLARATION_FORMS.md:85` | `ComputedInput\read(type(x) 7)` | `ComputedInput\read(7)` |
| the same line | `ComputedInput\read(type(x))` | `ComputedInput\read(T := type(x))` |
| `docs/spec/MONADIC_OPERATIONS.md:116` | `FxCaptureValue\capture(T \sourceRecord)` | `capture(T := T, \sourceRecord)` |

The same calls stand in `docs/spec/examples/dynamic_binding/`, in `GENERIC_IMPLEMENTATION.md` and in
`src/generic_functions.lmx` of the receivers library with its assembled copies.

`html/` is the author's document, so the author should be told about this edit. It is not a question: the later rule
decides.

### In the kernel (read)

- `used` (`binding.lm2:3492`) recognises only a Frame headed by the name, and `return: name`. It is asked only about a
  name inside an `lmx:` group. So `T :lmx` with `left :T` is not recognised, and `T` counts as a position.
- Every stored case is written `lmx: Kind` with `Kind: origin`. The documents write `T :lmx` with `T: left right`
  (grammar §3.6) and `left :T` (EXPRESSION_ALGORITHM §3). Both need a case.
- Twelve stored cases declare `lmx: K` or `lmx: Z` and never use it as a type. By this ruling it is a position, so
  `1 plus 2` in `operator_binary` fills `Z` and `first`, and `last` stays empty. KERNEL_REQUIREMENTS calls such a line a
  leftover of the retired operator signature. It should leave these cases.

## C. The common type: agree

- [EXPRESSION_ALGORITHM §3](../../../docs/spec/EXPRESSION_ALGORITHM.md#registered-operator-forms): "общий тип
  определяют по обычным правилам операции с учётом поданных сторон".
- [Semantics](../../../html/LMX_semantics.en.md#computed-type-head): "An independent `T2 :lmx` can be declared". If all
  arguments took part, `T` and `T2` would always be equal, and neither would be independent.

The input `d` has its own type, `double`, and its argument is converted to it.

Two additions:

1. An omitted input gives no type: "Finding a same-named source never defines the type of `x`."
   ([CORE](../../../docs/spec/CORE.md)) If no argument fills an input of the type `T`, the call must name `T`.
2. The case rests on the bare literal `2`. This ruling says which arguments take part. The type of a bare literal is
   another question, and the author answered it on 14 December:
   «Последний вопрос я кому то уже предложил просто брать самое большое и точное чтобы вычислять»
   ([record](../../../LMX_blog/2026-12-14-native-l2-checks-nothing.md)). A typed operand keeps the two apart: with
   `x :int 2`, the call `Mixed\m(x 3.5)` gives `<int>` by this ruling alone.

## D. A condition: agree, with three refinements

- [P4-EXPRESSIONS §4.6](../../../design/stage-3-translator/P4-EXPRESSIONS.md): "`if`, `while`, `until` — первое
  законченное выражение аргументов — условие, остальное — блок".
- [docs/spec semantics](../../../docs/spec/LMX_semantics.en.md): "In `if: p` the condition's value contract reads p".
- [Grammar §4.1](../../../html/LMX_grammar.en.md#paths): "In `@(expression)`, the prefix requests the address of the
  whole expression's result".

Reading 2 leaves `if` without a value to test. A kernel case needs reading 1:
`if: @(D\(4)field) = @(D\(5)field)` (`cases/struct_occurrence.lm2:63`).

Refinements:

1. The condition is the first complete **expression**, as P4 says. Its first field is only where it begins.
2. The position passes into a round group. "Single-element wrappers are removed"
   ([Semantics §6.2.1](../../../html/LMX_semantics.en.md#expression-structural-grouping)), so `(@(x))` has the value of
   `@(x)`. In the kernel it does not pass today (read): `grouped` (`binding.lm2:1186`) opens the group as a plain list,
   and `operand` (`binding.lm2:1934`) answers 0 there. `return: (@(x))` and `if: (@(x) = p)` would be read as
   declarations. The block after a condition is also an anonymous Structure, so the position must come from the
   expression and not from the shape.
3. State the rule by the contract of the receiver and not by three words. `else` has no condition, so its list holds
   statements. `for`, `match` and `each` have their own value positions.

A void pointer that a condition declares is written in the single form, `if: p :@ next()`, because `@: p := next()` has
the tree of `@(p := next())`.

## E. Found on the way

[Semantics §6.2](../../../html/LMX_semantics.en.md#operand-receiver) gives `` `acceleration`8 `` and
`` 8`acceleration` `` as the attached forms of a user operator. The parser refuses both with code 18 (probe;
`scan.lm2:1512` before the name, and `bounded` after it).

The stored cases write the unary uses apart: `neg a`, `a inc`, `8 Actions\accelerate`. The author's rule of
16 December forbids that: «Унарные операторы примыкают всегда. Двусторонние всегда с пробелом»
([record](../../../LMX_blog/2026-12-16-unary-adjoins-binary-separator-continues.md)).
