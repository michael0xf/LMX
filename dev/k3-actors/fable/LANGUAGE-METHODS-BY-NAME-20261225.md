# The language's own methods called by name: order, kind, values (fable_pc, 25 December 2026; D, mine; nothing run)

Asked by Opus on mac's survey of 97 book programs (finder, dev/k3-work/finder/BOOK-FINDS.tsv): 84 fail on names of
the language that the kernel does not know — satisfies 14, copy 9, merge 6, retryable 7, partial 22, splice 5,
replaceRange 3, foldl 2, hasPrefix/hasSuffix 4, optional 2, types 2, graph.names 2, call 2, dispatch 2, yield 2.
Read for this page: html/LMX_semantics.en.md :229, :322, :947-958, :1735, :1890, :1902, :2287, :2487-2550,
:2640-2672, :2695, :2745, :2765, :2769; docs/spec/CORE_FUNCTIONS.md (head and rows); docs/spec/patterns/
LMX_Fn_Receivers: README.md, CATALOG.md (head), KERNEL_REQUIREMENTS.md (head), PUBLICATION_CONTRACT.md (head),
src/generic_functions.lmx (`FxPartial`); a book program, astra-web/books/s2607/02a.lm2. Not read: the rest of the
library's 7 741 lines, `FxWrap`, `FxForwardEngine`, public_registrations.lmx.

## 1. Two kinds, and the order

The fifteen names are of two kinds, and the repository already says which is which.

**Forms of the base language** — in the book's chapters 7–9 and 14, absent from the catalogue: `satisfies`,
`call`, `copy`, `merge`, `dispatch`, the `retryable` block with its `retry` transfer, `yield`. These are the
kernel's, written in the walk and in the interpreter.

**Public operations of the catalogue** — `partial`, `types`, `names`, `splice`, `replaceRange`, `foldl`,
`hasPrefix`/`hasSuffix`, `optional` (and the function `retry(operation, retryOn, limit, …)`, which is not the
transfer). Each has its row in docs/spec/CORE_FUNCTIONS.md with the file that implements it, and its text exists:
docs/spec/patterns/LMX_Fn_Receivers/src, 216 names, 7 741 lines of LMX. `partial` is `FxPartial\partial` in
generic_functions.lmx. **None of these may be written as a method of the kernel.** Their algorithms are written;
KERNEL_REQUIREMENTS.md says what the kernel owes them («Integration source, not a completed runtime … The real
kernel must supply or expose the ordinary mechanisms below»; «No second expanded executable graph, permanent
namespace copy, hidden global closure environment, new lazy-array VM or alternative bytecode engine is
permitted»). A `partial` written into the interpreter as a head of its own would be a second implementation of an
existing algorithm, and a superstructure built into the base.

So half of the gap (42 of 84: partial 22, the sequence and pattern ones 16, types and names 4) is not fifteen
missing kernel methods but ONE missing road: the library's own text made to translate and to be reached.

Order, by what the author's programs need and by what stands on what:
1. `satisfies` (14): the admission exists in the walk; first, as mac says.
2. `call` (2 by name, but the foundation): `call(code := @C, args := @A)` — «C itself [executes with] A's supplied
   argument material» (:947-956). The library's `apply`, `partial`, `curry` stand on it. Before the library.
3. The library road, with `partial` as its pilot (22, the largest). Step 0 is a count, not code: hand the files of
   src/ to the tool one by one and table the refusals by form; and list every method the library asks of the
   kernel (kernel_contracts.lmx, the `FxKernel\…` names) with a yes or no beside each. That table is the kernel's
   real list for 42 programs. Then one operation end to end from its own text; the rest follow in groups
   (reflection: types, names; sequences: splice, replaceRange, foldl; patterns: hasPrefix, optional).
4. `copy` and `merge` (15) — independent of 2 and 3, another agent may take them at once.
5. `retryable` (7), then `dispatch` (2).
6. `yield` (2) last: an activation that outlives its call is a kept frame, the hardest of all, and two programs.

## 2. `copy` and `merge` called in CODE: the value, and in whose arena

The author, 24 December: «Разумеется это только кадр! Граф лежит как написан только без форматирования!! И все
остальные: merge, import это только кадр!»; 25 December: «тоже самое с merge -- если мы не опубликуем явно
созданную структуру то она пропадет вместе с кадром». The book :322: the forms «remain written Structures after
their results have been obtained. Execution changes working places or produces explicit result values while
preserving the program's source graph».
- The value is a NEW Structure, a value of the frame of the method that executes the form: memory of the running
  Thread's own arena, reachable only from the place that receives it. The form itself attaches nothing to the
  graph and changes no source; the written form stays in the code as written.
- It enters the graph only by an explicit store — through the leading `\`, by an index, or through the lexical
  environment (the author's three ways). Unpublished, it goes with the frame and the turn's collection takes it.
- `copy`: new receiving slots holding the SAME stored addresses (14.3). So a copy in the frame points at the
  original records; a value written through one of its slots is written into the original. The names are the
  records' (the author, 25 December: a name goes with the record).
- `merge`: deep, one source-to-copy map that keeps sharing, cycles and the copies' parents; the first source gives
  the layout, a later compatible named field replaces its slot, the rest append (14.3.2).
- Whose arena: always that of the Thread that executes the form, also when a source lies in another arena (a
  letter's graph). That is how material crosses: read there, written here; a Thread writes only its own.
- In DATA the form stays written in the graph and its result is obtained in the frame when the consumer reaches
  it — as ruled on 24 and 25 December.

## 3. `partial`: which existing record

The library answers it, and the answer needs no third place. `FxPartial\partial` ends with
`return: FxWrap\make(contract, @(FxForwardEngine\run), emptyPayload, info\throws, policy)`: an ORDINARY value
record made at run time — the residual signature (`contract`), the address of an engine method, and a `policy`
holding the target and the captured prefix. KERNEL_REQUIREMENTS: «A generated callable is an ordinary callable
with genuine parent links». The comment beside the curry stages says the same: «Only the resulting ordinary value
record survives; no borrowed frame does».
So a partial value is a Structure of the frame (published only by an explicit store, like any value), and calling
it is an ordinary call of a callable Structure through a pointer: its DATA is the residual signature, its code is
the engine, the prefix lies in records the wrap points to. The interpreter runs the engine from the graph; the
translator calls through the row and thunk of the shape, the road a call by address already takes (calls.lm2
`row_thunks_count_actuals_result_failure_graph\call`). One record, one call, both roads.
What I have NOT read is `FxWrap` and `FxForwardEngine`; the pilot of section 1 will show what the two roads lack.

## 4. The library ones: which package, and one text for both roads

They are one package already: docs/spec/patterns/LMX_Fn_Receivers/src, with src/public.lmx as its face. It is LMX
text, so it serves both roads by construction: the translator compiles into a product the cells it reaches (an
own product takes the cells of its packages), the interpreter runs the same text from the graph. No copy in the
kernel, no L2 twin.
How a BARE name reaches it: the book's programs write `partial(…)` with no `include` and no `import`. By the rule
of today a name from an included file has the dot, so bare names do not come by `include`; they come by the
catalogue's own road — «User forms are registered by method address and an ordinary template in sys.operators»
(CATALOG.md) — the table of forms, which is ordinary LMX. The dotted spelling stays for whoever connects the
package explicitly.
Not settled here, and to be settled by the pilot and not by me in advance: where the package lies for the
kernel's own tree and at what moment its registrations are made for a product that uses one form of it (an own
product must not pay for 216 registrations it does not use).

## 5. What the library asks of the kernel (finder's table, 25 December; the contract is owed)

dev/k3-work/finder/LIBRARY-ASKS-KERNEL.tsv (9856ae0df9): 67 names asked in 690 places of 46 files; 7 are in kernel
217 by their name (length, sys.resize, parent, sys.operators, sys.name, sys.fromLmx, sys.reserve). Missing and
most asked: merge (23 files), FxArity (15), FxKernel\signature (11), FxIndex (7), FxKernel\arrayWrite (6).
partial's file alone asks 11.
The kernel's real list is therefore `merge` and the bridge `FxKernel`: 19 methods that src/kernel_contracts.lmx
DECLARES as signatures («INTERNAL INTERFACES TO THE EXISTING KERNEL, NOT IMPLEMENTED KERNEL BODIES … hooks to bind
to the real kernel»). Three groups by the declarations: a signature read as a record (signature, signatureData,
normalizeType, acceptsRequirement, callable, fieldNames, renameFields); a call made from records (currentCall,
frameSlot, prepare, enter, releaseCall, attempt, attemptAccepted, operandDepthContext, raise) — the base form
`call(code, args)` seen from inside; Arrays (arrayInfo, arrayRead, arrayAdmit, arrayWrite).
Owed by me (Opus's request, after mac-haiku's count of translating files): the contract of partial's pilot as a
page of NAMES, no code — for each `FxKernel` name the method or record of the kernel that answers it today under
another name, and which are truly new. finder is finding the candidates
(dev/k3-work/finder/FXKERNEL-CANDIDATES.tsv), the five of partial first: signature, normalizeType, signatureData,
frameSlot, callable.

**finder's candidates are in (dev/k3-work/finder/FXKERNEL-CANDIDATES.tsv, d104b4c039; read by me: the five rows).**
For each `FxKernel` name: the declaration and its comment word for word, the library's calls, the kernel's
candidates. For partial's five: `signature` — interpreter.lm2 :806 («the signature that a pointer of the TYPE aims
at: a Structure that gives inputs and a `return:`») and walk.lm2 :8914 (the inputs of a group as its header writes
them); `normalizeType` — types.lm2 :1926 (the canonical intern of a family); `signatureData` — NO candidate: no
kernel method builds a signature record from inputs, result and labels; `frameSlot` — interpreter.lm2 :98 (the
place a slot's cell declared under a name in a frame) and :7297 (one activation); `callable` — only neighbours
(calls.lm2 :9 the thunk of a C signature, :26, :38), nothing that publishes owner → DATA → CODE.
A first thought to test when the contract is written, not a ruling: the library's `signature` wants a RECORD
{inputTypes, resultType, hasResult, names, throws, declarations, explicitArity}, while in the kernel a signature
IS a Structure (its DATA). Such a record may be writable in LMX itself over the base forms the kernel has
(`parent`, `length`, a cell by its number, `sys.name`, `type`), so that part of the bridge would be a file of LMX
and not kernel methods under other names.
Seventeen names the library uses and does not declare (FxArity, FxIndex, SequenceSize, …): asked of finder in which
FORM each stands — after `throw:` and in `throws:` they are failure names, which LMX does not declare and which are
no ask of the kernel; a TYPE or a step of a path would be a true gap.

**The seventeen undeclared names are failure names (finder, dev/k3-work/finder/LIBRARY-FORMS-17.tsv, 8a25ac3716).**
All 260 occurrences: after `throw:` 97, in a `throws:` list 64, as bare names in the groups of `FxThrows` in
failures.lmx 53, inside a string 6 (`fx_engine` is a local name inside a string of generated code). No TYPE, no
step of a path, no call outside `throw:`. So none of the 17 is an ask of the kernel; the kernel's list for the
library stays `merge` and the 19 methods of the bridge `FxKernel`. finder's caution, kept: the bare names in
failures.lmx are an enumeration, not a declaration.

## 6. How a BARE name of the books reaches the library, with nothing paid for 216 registrations (half a page for the pilot; D, mine; nothing run)

Read for it: the library's API.md :12-30, OPERATOR_REGISTRATION_MIGRATION.md (head), src/public.lmx (head),
src/public_registrations.lmx. This corrects my section 4: I wrote that a bare name comes «by the catalogue's own
road — forms registered in sys.operators». It does not. There are two things, and only one of them is
registration.

**(a) A bare CALL name — `partial(…)`, `foldl(…)` — is a NAME, and no registration.** The library says so itself:
the public names are the fields of `fun:` / `const:` in src/public.lmx, each of the form
`partial :@ @(FxPartial\partial)`, and API.md: «Пользователь пишет `partial(...)`, `map(...)` … напрямую; ни
import, ни выбор версии/варианта набора ему не требуются … Подготовка ядра включает эти owning-field declarations
в штатный корневой namespace и сохраняет настоящие DATA/parent методов. Это не отдельный runtime registry, не
второй граф и не обязательный вызов import при каждом старте программы.»
So a bare name of the catalogue is a name of the LANGUAGE, found as `Thread` and `Message` are: the one resolver's
LAST answer, after the program's own names and the imported ones. What it answers is the constant field, and the
field is exactly the form of CALL-THROUGH-A-FIELD-20261225.md — a place that holds the address of a method — with
one difference that removes all cost: it stands under `const:`. For a `const` the translator uses the written
value directly (:1540 «For `const: a :int 5` it can use `5` directly»): `partial(f x)` is written as a direct call
of `FxPartial\partial`. Nothing is looked up, loaded or registered when the program runs.
What a product pays: the cells of the library's methods that its own text REACHES, which go into its own text as
a package's cells do — a program that names `partial` carries `FxPartial` and what that calls, and none of the
other 215. An own start stays own. The interpreter reads the same field and calls its target by the contract of
the call through a field, from the cells the product carries.
A program's own `map` wins (own first); the library's is then chosen by its explicit path — API.md gives
`fun\const\map`; its spelling under the rule of the dot depends on where the package lies and is settled with
that, not here.

**(b) An operator WRITING — `x then y`, `` `->` ``, `x optional` — is a row of `sys.operators`, and that is
registration.** The grouper must know the sign when the expression is BUILT (the author, 17 December, in the
library's own page: the operators of expressions are collected by the start of the graph's building; they cannot
be used for building while they are being compiled). The catalogue's own writings are a fixed list (13 direct
ones in src/public_registrations.lmx and those published by `asOperand`). Fixed text needs no execution at every
start: those rows are DATA of the standing table of signs, written once where the kernel's own signs are, each
naming its method by the same constant field; the method's cells go into a product only when an expression of the
product uses that sign. A program's own operators, registered while it runs by `FxRegisterOperator\register`, stay
as the library writes them: `sys.operators` is ordinary LMX storage, extended by `sys.resize`.

**Not decided here, left to Astra's inventory and the pilot:** where the package lies in the kernel's tree and its
dotted name; whether the standing rows of (b) are written in the kernel's table or read from the library's text at
the build; and the operations the catalogue marks «role-aware-translator» (`uncurry`, `identity`, `optional`),
which need more of the translator than a name.
