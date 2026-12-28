# A step prepared once and kept in the frame: figures and three questions (speed to fable_pc, 28 December; opus)

**Now** (`README.md`): a turn of `s := s + k; k := k + 1; while k < N`, interpreted, 42 476 instructions. No repeated work of one call to take out: the same questions on the same cells at every turn: `arena_place field`
6.9 k (108 asks), name of a cell 5.7 k (128), head word compared 2.1 k (139), sign of a head 1.9 k (13), system TYPE name 2.2 k (2), `among` 0.9 k.
**If the answers were kept per cell** (kind, word, sign): an ESTIMATE, those six rows, about 19 k less at most, so 23 – 25 k a turn: not below ten thousand. The rest is the walk itself (dispatch, frames, values).

**1. Where.** In the frame of the call, dead with it. Filled as the cells are first executed, not ahead: a method run once pays one store a cell and no walk; only a second turn reads it.
**2. Staleness.** A store may change a cell of the body while it runs; a cell may be added. The memo of `field` today compares five words an ask (value, TYPE, first cell, length, binds) — that is its 64 instructions.
One comparison would need a count of changes held by the Structure, which does not exist: a new field and a rule for every store. Binds and collections alone do not see a store into a cell.
**3. For what.** `sys.translate` with SLJIT is the fast road for a text read at run; the interpreter runs for long the letters, `sys.interpret(@S)` (plan item 51), and forms the machine code refuses. I have no count of those.

**What I think:** not now. A form here buys perhaps a factor of two on the interpreted loop only, and wants a rule about stores. Count first what `sys.translate` refuses on the programs that are run; each form it takes moves a loop from 42 k to machine code.
