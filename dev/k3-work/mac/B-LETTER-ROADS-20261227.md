# Which road a letter takes by B step 1 (mac, 27 December; 227 with coder's rowcall and filled, the 332 rows of 227 with `post:`)

332 of 332 pass. **399 letters go by the row, 505 by the interpreter as today.** Why the 505 (a probe print on each exit of `by_row`):

| Letters | Why the old road |
| --- | --- |
| 411 | a call whose method has **no row in the recipient's arena**: `native_rows.lm2` `carried` gives a copied method no row where its code reads the graph (`takes` bit 1): the machine code reads by the places of the program's root, and the copy stands elsewhere |
| 60 | `filled` refuses a modifier block of the DATA (`state:` and the like) |
| 15 | an `answer:` block: it has no row |
| 10 | a row with hidden places or declared failures (`takes` 2 or 4) |
| 6 | `filled`: no conversion route from the actual's TYPE |
| 3 | `filled`: a computed input (2), an actual given to no input (1) |

**The main obstacle of B is the first row:** machine code that reads a graph of the Thread's own is not written (calls.lm2 says so where a method is called by its address). It is the translator's work: a compiled method reading the graph by its hidden input, not by the root's places. Without it no program that posts to a worker's method can drop the interpreter.
