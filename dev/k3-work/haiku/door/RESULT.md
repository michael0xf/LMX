# The text door on Linux and Windows (haiku, 23 December 2026, for mac-opus)

Tree: main 7ff5a2c0a (archived from its HEAD; the door's kernel files are in its lmx-dev/kernel-3). Tool: generation 3 of that tree (chain haiku-door,
first generation = j161 generation 3; generations equal; acceptance endturn_not_reached 1 of 1 PASS). Program: dev/k3-work/texts/door/programs/counts.lm2
(root line count_up\run() at column 0, no entry). Check: dev/k3-work/texts/door/programs/edges.py, run with Python 3.

## Linux (WSL, python3, the program built with the Linux flags)

six rows: PASS a line of 100000 bytes (exit 0); PASS CR LF (0); PASS the last line has no end (0); PASS byte by byte (0); PASS two hundred at once (0);
PASS a NUL inside (0). The NUL row's output holds the program's refusal of the NUL document: `refused :[]char "a statement of this form is not interpreted yet"`
(the script checks only the exit code for that row).

## Windows (the venv Python of the shared checkout, the program built with the win32 TinyCC)

five rows FAIL with exit 0 each; one row PASS (a NUL inside, the same refusal text as on Linux). In the five failing rows the output is the same text
with CR LF where the script expects LF, for example `'long:\r\n    value :int 1\r\nend: long\r\n...the program ends at -5\r\n'`. This is the C library's text
mode on the answers' side (stdout of the Windows program); the script was not changed. The exit of the program is 0 in every row, so the end of the
pipe (ERROR_BROKEN_PIPE) is not a failure here; the byte-by-byte and two-hundred rows also end with 0.

## Not done

- The one manual step (a document typed by hand in a console window with its end: line): I have no interactive console here; it is for you by hand.
- Files: door.tar of main is not kept; the programs are in dev/k3-work/texts/door/programs (unchanged); door_run.sh and door_chain.sh are in this folder.
