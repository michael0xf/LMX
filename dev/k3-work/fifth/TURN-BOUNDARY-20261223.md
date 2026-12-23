# Who runs a Thread's next turn: slices (fifth, 23 December). Contract: fable_pc, PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md, last section. Base: 32957aa40. NO CODE YET

Read in the base: a child Thread's turn is `thread.lm2` `within` → `item_entry\landed` → `item_entry\dispatch`; the boundary is `Turn\item_now_body_status\finish` after it.
The ROOT Thread (the tool) runs ONE turn: the written `main` calls R0 once and the stub leaves and releases. So a lent turn of the root needs a loop in the written `main`.

1. The cell and the lend for a child Thread: `ScheduleFields` gains the runner's Thread and the lender's letter (`layout`); `dispatch` — cell set: post the letter, do not start
   the body, the Thread waits; the runner's answer clears the cell and makes it runnable. Case: A names a service Thread B, ends its turn; B gets the letter and answers;
   A's next turn is native again.
2. The root: the written `main` (unit.lm2) loops while the root's cell is set; case as 1 for R0.
3. The interpreter's serve takes «run one turn» (mac-sonnet merges interpreter.lm2); the checks by the short way (speed's tool.lm2): five cases. The long way writes the
   same cell at the Thread's birth, and the «is the arena mine» test goes.
