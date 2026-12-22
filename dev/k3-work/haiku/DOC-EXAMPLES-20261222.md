# DOC-EXAMPLES-20261222

The ```lmx blocks of html/LMX_grammar.en.md and html/LMX_semantics.en.md through today's Reader. Tool: `check_doc_examples` of lmx-dev (native kernel-3 parser; the checker is fresh: source commit b62c4a4bc, built 2026-12-22T09:36:12). No execution and no semantic admission: the answer is about syntax and the forms the Reader writes. The author's text is not touched; no block is changed.

Blocks: 124 (grammar 63, semantics 61). Accepted: 117. Not written yet by the Reader: 7. Refused: 0. `tools/lmx_dev/doc_examples.json` lists no example of these two files, so no block is declared deliberately invalid.

The seven blocks the Reader does not write yet are valid by their text. So each is a fault of ours: the form is not written yet. None of them says it is an error on purpose. Two accepted blocks have an error sentence close by (rows marked «no —» with a reason): the sentence belongs to another construct.

| block (file:line of the first line) | the block's first line | the Reader's answer | «meant as an error» |
|---|---|---|---|
| `html/LMX_grammar.en.md:20` | `place :@size_t reserve_query\find(arena item)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:33` | `Document:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:47` | `dataset: harvest` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:75` | `{style: system}` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:169` | `plainName` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:178` | `Names:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:200` | `0 123 0123 0x7B 123u 123UL 123ll 0xffULL` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:222` | `"hello"` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:236` | `"physical\` | not written yet at 236:1: «a quoted text that does not close on its line» (no exit code; native checker: unavailable, notWritten) | no — the text before the block shows it as a valid example: «A backslash immediately followed by a physical line ending splices that ending out of the value.» |
| `html/LMX_grammar.en.md:243` | `str := "должен" "стоять" "пробел" ",не как в Си"` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:258` | `text: """"hello""""` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:264` | `text: """"a"""""b""""` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:273` | `"""''''text"""` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:280` | `text: """line one` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:291` | `===` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:302` | `===` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:315` | `x:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:335` | `f(a b c)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:366` | `f:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:381` | `head: arg0, arg1` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:391` | `f: a b` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:400` | `(1; 2)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:436` | `Point:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:443` | `Point:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:464` | `r:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:473` | `r: twice:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:487` | `D: (` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:534` | `a` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:545` | `match: value` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:565` | `D:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:582` | `SquareData:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:601` | `Root:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:626` | `print: count # current count` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:637` | `#Draft:` | accepted (no diagnostics; the expectation of acceptance matches) | no — the sentence «Both are errors.» (line 634) is about `#abc` and `#)`, not about this block; the block is a valid disabled Structure (line 630) |
| `html/LMX_grammar.en.md:660` | `item: {color: red} value` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:681` | `{color: red}` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:697` | `x: "text{)}text{mix}"` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:715` | `b: merge A C` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:733` | `-x` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:755` | `SumSignature :: (int: a b; return: int)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:776` | `condition ? first() : second()` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:791` | `Percent:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:815` | `Width: 8 + 2` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:839` | `value :int 5` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:853` | `T :lmx type(sample)` | not written yet at 855:3: «a declaration whose TYPE is not a plain word» (unavailable, notWritten) | no — the text before the block shows it as a valid example: «A single declaration's complete requirement can come from a type variable or a computed expression:» |
| `html/LMX_grammar.en.md:865` | `pointer :@(P)Model` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:878` | `arr :[]Model [@Model @Model]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:894` | `[1 2 3]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:909` | `matrix :[][3]int [1 2 3 4 5 6]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:918` | `matrix :[][sizes[axis]]int` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:931` | `volume :[](3)int` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:960` | `[][]int: [1 2; 3 4; 5 6]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:969` | `Struct: [a b c] [a b d] [a b c d]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:978` | `[` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:996` | `arr[k]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1013` | `values[lo():hi():step()]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1030` | `a .(2)+ b` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1100` | `light:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1141` | `(a b c) := (c a b)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1178` | `Plain:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1195` | `c.sqrt(9)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1210` | `f("""a` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_grammar.en.md:1222` | `doc:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:164` | `double:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:366` | `Holder:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:384` | `count :int 1` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:391` | `Object:` | accepted (no diagnostics; the expectation of acceptance matches) | no — the sentence «Failure to fill a required place is an error.» (line 388) is about a formal without its own default, not about this block |
| `html/LMX_semantics.en.md:403` | `int: a b c := 1` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:414` | `Identity:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:425` | `Arithmetic:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:439` | `LikeSample:` | not written yet at 441:9: «a declaration whose TYPE is not a plain word» (unavailable, notWritten) | no — the text before the block shows it as a valid example: «Here T resolves as a descriptor variable, so `T:` is a `[3]T` declaration group.» |
| `html/LMX_semantics.en.md:455` | `Model:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:483` | `Context:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:593` | `operators:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:633` | `S1: 3 +` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:649` | `int: normal := 2 + 3 * 4, sequential := linear(2 + 3 * 4)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:779` | `FlatDepth:` | not written yet at 782:23: «a quoted text glued to what follows it» (unavailable, notWritten) | no — the text before the block shows it as a valid example: «The same input matrices produce different results depending on the operation and depth:» |
| `html/LMX_semantics.en.md:803` | `MatrixPowerValues:` | not written yet at 806:23: «a quoted text glued to what follows it» (unavailable, notWritten) | no — the text before the block shows it as a valid example: «`[**]` applies matrix multiplication to a square matrix. Power zero produces the identity matrix:» |
| `html/LMX_semantics.en.md:877` | `Model:` | not written yet at 882:20: «a word glued after a closing bracket» (unavailable, notWritten) | no — the text before the block shows it as a valid example: «A name in the frame selects a visible place under the common rules:» |
| `html/LMX_semantics.en.md:913` | `Counter:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:938` | `D:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:979` | `SumSignature :: (int: a b; return: int)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:991` | `SumData:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1005` | `f :: (int -> (int int))` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1015` | `SumContext:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1038` | `PrioritiesTemplate:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1061` | `SelectSignature :: (count :int; text :[]char; return: int)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1097` | `f :: (int -> (int int))` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1199` | `cycles:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1244` | `cycles\iterate(` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1285` | `stream:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1305` | `place :@size_t reserve_query\find(arena item)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1354` | `CoordinateModel:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1388` | `CoordinateProbe\run()` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1461` | `test: op @checkIncrement` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1644` | `Unselected:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1681` | `SharedFailures:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1726` | `GreetingFailures:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1857` | `ArrayCopyProbe:` | not written yet at 1860:23: «a quoted text glued to what follows it» (unavailable, notWritten) | no — the text before the block shows it as a valid example: «Assignment fills an existing Array. A pointer provides access to the original Array:» |
| `html/LMX_semantics.en.md:1885` | `Half:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:1927` | `values :[][3]int [1 2 3 4 5 6]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2035` | `@[]@: destination := @myStruct, source := @templates` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2064` | `[]int: short := [1 2], longer := [1 2 3]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2082` | `obj :[]int [1 2 3]` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2105` | `light\(choose(type(pixel)))\white()` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2126` | `math:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2143` | `T :lmx type(x)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2153` | `dispatch(methods, code, args)` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2164` | `S :@ (` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2318` | `int:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2330` | `A:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2366` | `Original:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2384` | `SharedValue:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2407` | `Replacement:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2782` | `Library:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:2804` | `Library:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3434` | `Example:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3451` | `Example:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3527` | `Caller:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3550` | `Context:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3593` | `Library:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3637` | `Worker:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3674` | `seen :int 0` | accepted (no diagnostics; the expectation of acceptance matches) | no |
| `html/LMX_semantics.en.md:3703` | `F:` | accepted (no diagnostics; the expectation of acceptance matches) | no |
