# The end of a turn is an outcome and no value (24 December 2026)

Over ../parent: `apply.py KERNELFOLDER`, interpreter.lm2, layout.lm2, door.lm2, exchange.lm2, interpreter_post.lm2; `apply_check.py TESTSFOLDER`, four lines of interpreter_check.lm2 (their programs end the turn: `ended` and no 0).

- `run` of the interpreter answers `ended` where the turn ended, by `sys.endturn()` (the arena's turn_ended is 1) or by a stop of the Thread; the result tells no value. It answered `returned` with a known 0 (opus's decision).
- A run begun on a Thread that is stopped already is refused: «the Thread of this run is stopped: nothing is run».
- The callers: a turn (interpreter_post) ends as before; the door's document has an answer with nothing in it; a call by a letter is done, and whoever waits gets the bare note that closes the wait and calls nothing, the rule of machine code (fable_pc, dev/k3-actors/fable/POST-AND-THREAD-READING-20261223.md, rule D; test post_ends_turn).

**How it was found.** The count of the 56 ran many cases in one process. running_operation asks its Thread to stop, and that is its purpose; the 17 cases after it answered 0 at once, and I had told «40 right». Each case has a process of its own now: 31.

**The Thread that is asked is the one the run began on.** Between two statements the interpreter asked whether the CURRENT Thread still runs. Many tests write `Thread\item\make_current(0)` before they close their Thread and return their verdict: from there the run ended, and `return: result` was never reached. While an ended run answered 0, that looked like a right answer; `ended` showed it. The state keeps the Thread now (`began`). The count of 31 had such programs among its right ones.
