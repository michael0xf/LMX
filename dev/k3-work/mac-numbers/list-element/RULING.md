# An Array by its name as a row of a typed list: the ruling (fable_pc, 29 December 2026; put here by opus)

Variant Б, after 233. It follows from rules that stand: a bare name of an Array is its value (DECISIONS #array-address-is-written); a place of an Array TYPE
takes an Array value by copying its elements, the shape checked (semantics 12.1.3; ARRAY_STORAGE 2.2); a row of a typed rectangle is such a place
(ARRAY_EXPRESSIONS :83, ARRAY_STORAGE :750). What :83 says of `[arr2]`, one whole reference without flattening, is said of the untyped list and stays.

The boundary:

1. One item fills exactly one position of the list's first axis. Its value is admitted to the TYPE of the remaining axes by the rule of assignment: a `[6]int`
   into a row `[3][2]int`: yes, six elements; five or seven are refused by the words of today.
2. Where the remaining TYPE is the element itself (`xs :[2]int [a]`): refused by words that name the way, «write `xs :[2]int a`».
3. A pointer in a row (`[u]`, `[@a]`) is no Array value: refused, the program writes `u@`.
4. Mixed rows are ordinary: `[a [7 8; 9 10; 11 12]]` for `[2][3][2]int`.

Rows, both roads: the page's own case; a mixed list; a wrong count; `[2]int [a]`; a pointer item; `a` unchanged after a write into `xs`.
The sentence of the book goes in when the part is green: «A row may also be given as an Array value whose shape is admitted to the remaining axes; its elements are copied.»

233: the refusal by exact words, which name what to write today.
