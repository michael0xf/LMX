# `a := b` for Arrays does what initialization does (texts, 23 December 2026; judged by fable_pc)

Read: html/LMX_semantics.en.md 11.3, 12.1.1-12.1.4; html/LMX_grammar.en.md 5.4; html/LMX_semantics_guide.en.md 6.2;
LMX_blog/2026-12-23-array-lengths-of-receiver-and-source.md. Nothing run. What is marked D is a conclusion of mine.

## The author's sentences

- 23 Dec: «присваивание это не какой-то merge. В данном случае длина меняется» (of `u :[]int [1 2 3]` that takes two elements).
- 23 Dec: «невозможно присвоить массиву с фиксированной длиной массив с другой длиной (любой другой)».
- 23 Dec: «надо повотрить поведение при инициализации массивов так как это фактически присваивание».
- 23 Dec: «"запись с ;" -- это там просто способ помечать безымянные структуры, просто на этих примерах мы распиывали пвеоедение присваивания».
- The answer «равен либо больше» of the same day is withdrawn by the author.

## The book on initialization

- 12.1.2: «One missing extent can be derived by exact division of the current length by the positive product of the known extents. Multiple missing extents remain unknown.»
- 12.1.2: «Written row boundaries check rectangular input and flatten it, but neither become persistent shape metadata nor specialize the type.»
- 12.1.2: «A noninteger or negative extent, contradictory rows, violated explicit extent, or nonexact division is invalid. For example, `[][3]int: [1 2 3 4 5]` cannot be repaired by padding or truncation.»
- 12.1.4: «An input `[5]int` admits an evaluated `[n]int` when `n = 5` and rejects it when `n = 6`.»
- 12.1.4: «The length of a flat six-element Array alone does not imply the shape `[2][3]`.»

## The table

| receiver | source | initialization, by the book | so assignment (D) |
| --- | --- | --- | --- |
| `[]int` | n elements | takes them, length n | takes them, the length becomes n |
| `[3]int` | 3 elements | takes them | takes them |
| `[3]int` | 2 or 4 elements | refused: explicit extent violated | refused |
| `[][3]int` | 6 elements in a row | takes them, the other extent is 2 | takes them, the length becomes 6 |
| `[][3]int` | 5 elements | refused: nonexact division | refused |
| `[][]int` | 6 elements in a row | takes them, the shape is not known | takes them, the length becomes 6 |
| `[][]int` | rows `1 2 3; 4 5 6` | takes them: the rows are rectangular, laid flat | an Array has no written rows: takes a `[2][3]int`, the length becomes 6 |
| `[2][3]int` | rows `1 2 3; 4 5 6` | takes them | takes a `[2][3]int` |
| `[2][3]int` | 6 elements in a row | takes them | takes a flat Array of 6 (the author) |
| `[2][3]int` | 5 or 7 elements | refused | refused (the author) |

## Decided by fable_pc, 23 December

- a. was decided against the flat six and is withdrawn: the author says that `[2][3]int` takes a flat Array of exactly 6 elements and refuses 5 and 7. The book has the example `a :[2][2]int [2 1 0 3]` (html/LMX_semantics.en.md:807).
- b. `[3][2]int` goes neither into `[2][3]int` nor into `[][3]int`: the axes of the source stand as written rows do.
- A length known only when the program runs: a warning at compilation where a general TYPE meets a fixed one (12.1.3, `b := u`), the check in the interpreter and L3. In compiled L2 the check stays if it costs no more than 10% of an average operation (the author, LMX_blog/2026-12-23-native-check-within-ten-percent.md); to be measured.

## Where the book does not agree with the author's word yet (for the list to the author; html/ is not touched)

- 11.3: «Assignment to a typed Array checks the type, shape and length … Resizing is a separate operation.»
- 12.1.3: «It preserves descriptor, parent, TypeRef, length, and storage pointer. The current exact-shape requirement is checked … Resizing is separate.»
- 12.1.4: «Array assignment changes only elements.»

All three hold for a fixed receiver; for one without a fixed length the length changes.
