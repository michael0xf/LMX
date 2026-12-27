# A third line of `translate_cost.sh`: the empty program (opus, 27 December)

`apply.py TREE` changes `tools/lmx_dev/translate_cost.sh`.

- The empty program (`return: 0`) is translated by each tool with its own kernel: its recipe names no `components`, so no sources have to be found for the old tool. Line: `empty  instructions  OLD  NEW  ratio  bytes  OLD  NEW  ratio  ok|SLOW`. Instructions are held to LIMIT (1.25), the bytes of `lmx.c` to 1.05; the exit as before.
- Proof on the Mac: 225 against 225: all three `ok`, exit 0. 223 against 225: the two large programs `ok` (1.14, 1.15), `empty` `SLOW` (bytes 6288977 to 6805734, 1.08), exit 1. 223's figure is opus's Linux figure to the byte.
- The Linux branch (`perf`) was not run here.
- No row of the table reads how a product starts: a row sees what a program does, not what the tool said of it. It stays with this script.
