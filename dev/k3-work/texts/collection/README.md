# What one collection of a program's own arena costs (23 December, 22:55)

`turn_cost.lm2`, entry `TurnCost\run`: five collections in a row of the arena of the program's Thread, nothing allocated between them. On the Mac, TinyCC, load 17: 2913, 2581, 2675, 2750, 2736 ms. The graph of the program holds the kernel's text, lmx.lmx of 3.4 MB. The mend is speed's: a turn that allocated nothing collects nothing; the kernel's
immutable modules are sealed and not judged. Finding 3a (the collection at the root's boundary) waits for both (opus).

## The root's collection (speed's 3a) and what waits (24 December, over ff8010a7c with speed/natives and speed/3a laid by me)

- **A fault to be mended with it**: the posts that wait and the door's lane stand on the heap and point into the arena, and `mark` did not know them. In the root's arena that is new danger: the handlers of an agent's document (`catch:`, `undelivered:`, `unanswered:`) are named by nothing else. `collect_waits.lm2` (CollectWaits\run): 5 without the mend, 0 with it.
  `apply_roots.py KERNELFOLDER`: collection (`state_arena waiting`), layout, door.
- With the mend: turns.py and stress.py (90 waiting documents, 400 between) right.
- **The cost grows with the number of runs of the interpreter**, though what is alive does not: `kept.lm2` (Kept\run), one step and one collection, 180 times: reading a text 4, 6, 6 ms; running a method by the interpreter 8, 9, 11; then 12, 13, 13, and it does not come back. Alive: 440239 records before and after.
- A program that waits by `sys.endturn()` pays nothing for it (0.1 s of CPU in 6 s, as before). 200 exchanges of the root with itself: 2.46 s of CPU before, 3.43 s after. A document of an agent: 2 ms before, 20 ms at the start and 84 ms after 800 of them.
