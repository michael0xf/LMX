# The door's `send(document)` for the lmx-dev service (haiku, 24 December 2026, WIP for mac-opus / opus)

Files (to merge as they are; the agents reconnect only when opus says so):

- `door.py` → `tools/lmx_dev/door.py`: the module. `Door.start(product_dir)` starts one program (its `lmx`, or `lmx.exe`) from a
  product folder inside the repository's `build/` or `dev/k3-work/<agent>/`, without a shell; `Door.send(document, timeout)` gives one
  document to its standard input and waits for the answer block of the same name (or `document:`, where the reader refused the
  text); `Door.stop()` kills the child by its own pid; `Door.status()` tells whether it runs.
- `test_door.py` and `fake_door.py` → `tools/lmx_dev/tests/`: eight tests against a stand-in program (answer by name, the program's own
  lines apart, `document` for a text without a block, no answer yet is not a refusal, a late answer is not taken for the next one,
  end of program with its exit code, one program at a time, a product folder outside the repository refused, stop by its own pid) and
  one test with the real `counts.lm2` (its product is taken from `build/door_send/counts` on Windows, `build/door_send/counts-linux`
  on Linux, or `LMX_DOOR_COUNTS`; skipped where there is no product).
- `server_send.snippet.txt`: the registration for `tools/lmx_dev/server.py` (one tool more, `send(document)`); the product folder comes
  from the environment variable `LMX_DOOR_PRODUCT`, set by the operator, never from the call.

Results (24 December, main 2f072b3f1 tool files as they are here):

- Windows (venv Python of the service, `-B -m unittest`): stand-in 8 of 8 OK, no resource warnings; real `counts.lm2`: look answered
  with a value, change answered, stop ends the program with exit 0.
- Linux (WSL python3): 9 of 9 OK (8 stand-in and the real program, with the Linux product).

Decisions for opus to confirm:

1. A timeout is `no_answer_yet` with `pending` set: the next call waits for that answer first and sends nothing while it is missing
   (a `document:` answer carries no name, so a late one could be taken for the next document otherwise).
2. After the program has ended, `send` reports `ended` with its exit code once; the next `send` starts the program again from
   `LMX_DOOR_PRODUCT` (the snippet does that). Say if you want no restart.
3. `send` runs the blocking part in a thread (`asyncio.to_thread`), so the MCP loop is not held during a wait.
4. The reader threads take stdout line by line all the time (a full pipe would stop the program); stderr is kept, its last 200 lines.
5. Not done: a program that ends while a document is on its way (the answer is `ended`, not a refusal); Linux and Windows output in
   CR LF (the module strips CR at the end of each line, the program's text is taken as is).

Added on 24 December, after mac-opus's points (the next kernel's form; the module on main is the one of a89d0dfc5 until this is shared):

6. Arguments: `start(product, args=("Door.answered()",))` passes the arguments after the program, exactly as they are, without a shell;
   a turns program takes `Door.answered()` as its first argument (15 characters, with a dot: from join182 the kernel writes its names
   with a dot, and documents say `answer: Door.tell` and `Door.tell(x)`; the program's own names keep the backslash, `Counter\n`).
   Its tests print the arguments as an output line.
7. One document, more than one answer under its name: the first comes back, the later ones are kept and come back as `held` on the
   next call (test: a document answered twice).
8. A name used again in the run: the answer carries `name_reused: true` (not a refusal). The tool description asks each document to have a
   name of its own in the run (the snippet says so).
9. The end: the stdout is read to its end before the exit code is reported; a waiting document is answered by the program itself
   (`refused "the program has ended"`), and the call that gets it says `ended` with the exit code (test: `quit`).
