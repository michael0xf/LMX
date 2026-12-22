### Table: int, form by operand kind

| form (row) | L: a literal | V: a local | I: an input (a formal of the method) | F: a field of the graph | P: a field behind a pointer | A: an element of an Array | C: the result of a call |
|---|---|---|---|---|---|---|---|
| return (return of the operand alone) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| decl (declaration with an initial value) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| assign (assignment to a local, source = operand) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| if (if: condition is the operand) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| while (while: condition compares with the operand) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| neg (unary minus) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| pos (unary plus) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| not (unary logical not) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| bnot (unary bitwise not) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| add (binary +) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| sub (binary -) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| mul (binary *) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| div (binary /) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| mod (binary %) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| pow (binary ** (compound sign)) | refused 15 [2] | refused 15 [2] | refused 15 [2] | refused 15 [2] | refused 15 [1] | refused 15 [3] | refused 15 [2] |
| shl (binary <<) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| shr (binary >>) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| band (binary &) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| bor (binary |) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| bxor (binary ^) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| land (binary && (compound sign)) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| lor (binary ||) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| eq (equality = (LMX spelling)) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| ne (inequality !=) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| lt (binary <) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| le (binary <= (compound sign)) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| gt (binary >) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| ge (binary >=) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| cond (conditional ? :) | ok | refused 15 [4] | refused 15 [4] | refused 15 [5] | refused 15 [1] | refused 15 [6] | refused 15 [7] |
| call (call with the operand as the actual) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| index (index of a table by the operand) | ok | ok | ok | ok | refused 15 [1] | ok | ok |
| path (path to a field of the graph) | — | — | — | ok | — | — | — |
| preinc (prefix ++ (needs a place)) | — | TCC [8] | TCC [9] | TCC [10] | refused 15 [1] | TCC [11] | — |
| predec (prefix -- (needs a place)) | — | TCC [12] | TCC [13] | TCC [14] | refused 15 [1] | TCC [15] | — |
| postinc (postfix ++ (needs a place)) | — | TCC [16] | TCC [17] | TCC [18] | refused 15 [1] | TCC [19] | — |
| postdec (postfix -- (needs a place)) | — | TCC [20] | TCC [21] | TCC [22] | refused 15 [1] | TCC [23] | — |

Cells by verdict: NA 14, OK 176, REFUSED-15 46, TCC 16

### Wrong values (first, to Opus)

None: every cell that translates prints the expected value.

### Refusals of the tool, by its first line (the number in the table)

[1] a form is not written yet: name Cell — 35 cells: return x P, decl x P, assign x P, if x P, while x P, neg x P, pos x P, not x P, bnot x P, add x P, sub x P, mul x P, div x P, mod x P, pow x P, shl x P, shr x P, band x P, bor x P, bxor x P, land x P, lor x P, eq x P, ne x P, lt x P, le x P, gt x P, ge x P, cond x P, call x P, index x P, preinc x P, predec x P, postinc x P, postdec x P
[2] a form is not written yet: sign roots — 5 cells: pow x L, pow x V, pow x I, pow x F, pow x C
[3] a form is not written yet: sign 2 — 1 cells: pow x A
[4] a form is not written yet: conditional opc — 2 cells: cond x V, cond x I
[5] a form is not written yet: conditional fc — 1 cells: cond x F
[6] a form is not written yet: conditional 2 — 1 cells: cond x A
[7] a form is not written yet: conditional value — 1 cells: cond x C
[8] /tmp/k3-matrix/out-full/preinc_V/product/lmx.c:1945: warning: implicit declaration of function 'var' — 1 cells: preinc x V
[9] /tmp/k3-matrix/out-full/preinc_I/product/lmx.c:1941: warning: implicit declaration of function 'var' — 1 cells: preinc x I
[10] /tmp/k3-matrix/out-full/preinc_F/product/lmx.c:1941: error: 'var6' undeclared — 1 cells: preinc x F
[11] /tmp/k3-matrix/out-full/preinc_A/product/lmx.c:1946: warning: implicit declaration of function 'var' — 1 cells: preinc x A
[12] /tmp/k3-matrix/out-full/predec_V/product/lmx.c:1945: warning: implicit declaration of function 'var' — 1 cells: predec x V
[13] /tmp/k3-matrix/out-full/predec_I/product/lmx.c:1941: warning: implicit declaration of function 'var' — 1 cells: predec x I
[14] /tmp/k3-matrix/out-full/predec_F/product/lmx.c:1941: error: 'var6' undeclared — 1 cells: predec x F
[15] /tmp/k3-matrix/out-full/predec_A/product/lmx.c:1946: warning: implicit declaration of function 'var' — 1 cells: predec x A
[16] /tmp/k3-matrix/out-full/postinc_V/product/lmx.c:1945: error: 'var' undeclared — 1 cells: postinc x V
[17] /tmp/k3-matrix/out-full/postinc_I/product/lmx.c:1941: error: 'var' undeclared — 1 cells: postinc x I
[18] /tmp/k3-matrix/out-full/postinc_F/product/lmx.c:1941: error: 'var' undeclared — 1 cells: postinc x F
[19] /tmp/k3-matrix/out-full/postinc_A/product/lmx.c:1946: error: 'var' undeclared — 1 cells: postinc x A
[20] /tmp/k3-matrix/out-full/postdec_V/product/lmx.c:1945: error: 'var' undeclared — 1 cells: postdec x V
[21] /tmp/k3-matrix/out-full/postdec_I/product/lmx.c:1941: error: 'var' undeclared — 1 cells: postdec x I
[22] /tmp/k3-matrix/out-full/postdec_F/product/lmx.c:1941: error: 'var' undeclared — 1 cells: postdec x F
[23] /tmp/k3-matrix/out-full/postdec_A/product/lmx.c:1946: error: 'var' undeclared — 1 cells: postdec x A

### The refusals with exit 15, ordered by how basic the form is (rows in the order of the matrix, columns L V I F P A C)

- return x P: a form is not written yet: name Cell
- decl x P: a form is not written yet: name Cell
- assign x P: a form is not written yet: name Cell
- if x P: a form is not written yet: name Cell
- while x P: a form is not written yet: name Cell
- neg x P: a form is not written yet: name Cell
- pos x P: a form is not written yet: name Cell
- not x P: a form is not written yet: name Cell
- bnot x P: a form is not written yet: name Cell
- add x P: a form is not written yet: name Cell
- sub x P: a form is not written yet: name Cell
- mul x P: a form is not written yet: name Cell
- div x P: a form is not written yet: name Cell
- mod x P: a form is not written yet: name Cell
- pow x L: a form is not written yet: sign roots
- pow x V: a form is not written yet: sign roots
- pow x I: a form is not written yet: sign roots
- pow x F: a form is not written yet: sign roots
- pow x P: a form is not written yet: name Cell
- pow x A: a form is not written yet: sign 2
- pow x C: a form is not written yet: sign roots
- shl x P: a form is not written yet: name Cell
- shr x P: a form is not written yet: name Cell
- band x P: a form is not written yet: name Cell
- bor x P: a form is not written yet: name Cell
- bxor x P: a form is not written yet: name Cell
- land x P: a form is not written yet: name Cell
- lor x P: a form is not written yet: name Cell
- eq x P: a form is not written yet: name Cell
- ne x P: a form is not written yet: name Cell
- lt x P: a form is not written yet: name Cell
- le x P: a form is not written yet: name Cell
- gt x P: a form is not written yet: name Cell
- ge x P: a form is not written yet: name Cell
- cond x V: a form is not written yet: conditional opc
- cond x I: a form is not written yet: conditional opc
- cond x F: a form is not written yet: conditional fc
- cond x P: a form is not written yet: name Cell
- cond x A: a form is not written yet: conditional 2
- cond x C: a form is not written yet: conditional value
- call x P: a form is not written yet: name Cell
- index x P: a form is not written yet: name Cell
- preinc x P: a form is not written yet: name Cell
- predec x P: a form is not written yet: name Cell
- postinc x P: a form is not written yet: name Cell
- postdec x P: a form is not written yet: name Cell

### The column P (field behind a pointer): probes on the join94 tree

Six probes (`translator-matrix/probe_pointer.py`; each is a `calc:` method of Cell that should print 6):

| probe | the declaration or operation | verdict |
|---|---|---|
| P1 | `pa :@int @Cell\holder\fa` (a declaration only, no read) | refused 15: a form is not written yet: name Cell |
| P2 | `x :int 6`, then `pa :@int @x` and `return: pa@` (the address of a local) | OK 6 |
| P3 | `pa :@int @holder\fa` (a relative path) | TCC: struct or union expected (C that does not compile) |
| P4 | `pa :@int @Cell\fz` with `fz :int 6` in Cell, and `return: pa@` | refused 15: name Cell |
| P5 | `pa := @Cell\holder\fa` (an assignment of the address) | refused 15: name Cell |
| P6 | `pa :@int @Cell\holder\fa` with `return: pa@` | refused 15: name Cell |

Answer to "one form or several": several. (a) The address of a path that starts at a group (`@Cell\...`) is refused with "name Cell" in a declaration, an assignment and a read alike; this is the 35 cells of the column. The shortest program of (a) is P1: one declaration. (b) The address of a relative path (`@holder\fa`) gives C that does not compile (P3). (c) The address of a local works (P2).

### The TCC rows (++ and -- in V, I, F, A)

On the tree of 5fa85a89c the sixteen cells gave the C `++var(opa)` and `var++(opa)`; the writer fix 84a8402b1 is in HEAD but not in 5fa85a89c. On the join94 tree the same sixteen cells fail the same way (`'var' undeclared`, `lvalue expected`, `'var6' undeclared`). They are to be run again on the kernel that j95 publishes.
