# F2: a place of this TYPE is not interpreted yet (kernel gap, for examples) (haiku, 30 December 2026)

For examples: nine letters, each with the book's expectation (the rows' expectation in ROWS.tsv). book_35, 38, 53 expect 126 (the post is not made by the rule) and pass; the others answer 126 silently with the words of the refusal.

| row | expectation of the book (round two) | refusal words on 233G (run.out) | the book's sentence |
| --- | --- | --- | --- |
| book_35_letter | 126 | a call of a post was not made: a place of this TYPE is not interpreted yet | Calling a method, changing a local pointer or constructing a `merge` result does not remove protection from the original value. / interpreter (run.out): a call of a post was not made: a place of this  |
| book_37_letter | 57 | a call of a post was not made: a place of this TYPE is not interpreted yet | book 37, letter twin of the rewritten program |
| book_38_letter | 126 | a call of a post was not made: a place of this TYPE is not interpreted yet | The interpreter rejects an immutable write before changing the value. / interpreter (run.out): a call of a post was not made: a place of this TYPE is not interpreted yet |
| book_40_letter | 68 | a call of a post was not made: a place of this TYPE is not interpreted yet | It does not change an existing object's parent. |
| book_51_letter | 73 | a call of a post was not made: a place of this TYPE is not interpreted yet | `const(a :int 1; b :int 2)` processes two declarations. |
| book_53_letter | 126 | a call of a post was not made: a place of this TYPE is not interpreted yet | `independent` also sets the new root’s parent. / interpreter (run.out): a call of a post was not made: a place of this TYPE is not interpreted yet |
| book_85_letter | 158 | a call of a post was not made: a place of this TYPE is not interpreted yet | An Array instance arises under the common place-filling rules. |
| book_88_letter | 203 | a call of a post was not made: a place of this TYPE is not interpreted yet | Declaring a pointer creates its place and required type descriptions, not a target Array instance. |
| book_89_letter | 218 | a call of a post was not made: a place of this TYPE is not interpreted yet | Ready static primitive, pointer and Array descriptions are shared across the process. |
