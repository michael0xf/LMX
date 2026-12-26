# The LM3 runner (tools/lm3)

LM3 is the interpreted form of LMX: a script (an LM3 text) that the kernel's interpreter runs, not a compiled program. `lm3.lm2` is the
runner: a compiled program that reads a script, moves it into its own graph and runs its last method. Its doors are the C functions a script
may call. Written by helper, 25 December 2026; checked on kernel 218 (commit 05ae3c39d2).

## Build

    sh tools/lm3/build.sh TOOL OUT

`TOOL` is the kernel tool binary (WSL path, for example `/home/mtk/k3-tool/lmx`); the kernel sources are the commit written in `COMMIT` beside
the tool. The build exports the pinned kernel tree and the linked JSON module into a
temporary folder. The runner is translated as an application using the
Tool's kernel snapshot, which gives the permitted C calls their dispatch
rows. Run it in WSL through
`tools/lmx_dev/room_wsl.sh` (it waits for free memory). The build writes two files: `OUT`, the product, and `OUT.lmx`, the text
of its program, which the product reads beside itself: keep them together. Then `sh tools/lm3/check.sh OUT` runs the three checks.

## Start a script

The product reads standard input, one word per line: first the path of the script, then the script's own arguments in order.

    printf '%s\n%s\n' /path/script.lm3 ARG1 | OUT

The script reads its arguments with `c.scanf("%8192s" buf)`, one call per argument, in the same order. The arguments are not read from the
launch record: the record of the build (`Thread\item_to_ref_lmx\launch`) is not the program's list of arguments, so standard input is the protocol.

The product prints the script's value on one line when the run returns and the value is known; otherwise it prints the refusal sentence. Exit 0
when the run returns a known value, 1 otherwise. The script is the last method of the script's last group, as in `checks/answer.lm3`.

## What a script can call

1. Its own groups and methods, literals, arithmetic, and `if:` / `while:` / `:=`.
2. Kernel methods by name, for example `Platform\path_out_count\read(path @count)` to read a file.
3. The C functions listed in the doors of `lm3.lm2`, with the same classes of actuals and result. A row is the name of the function with those
   classes, so a script's call must be written in the form of its door. Any other C call is refused with the sentence `a call of a function of C
   that the program's own text does not call this way`.

The doors are in groups: `files` (fopen, fread, fwrite, fclose), `memory` (malloc, free, memcpy, memcmp), `text` (strstr, strlen, strcmp,
strncmp, snprintf, puts, printf, atoi), `hash` (crypto_hash_sha256, sodium_bin2hex) and `json` (cJSON). The compiled program keeps the rows of each method whose address is taken by `start`.

## How a door is added

Write the call in the group it belongs to, with the same argument and
result classes as the script. If the group is new, take its method address
in `start`. Run `build.sh`, then `check.sh`. A door that a script
needs but the product does not have is refused, so a refusal names the door's missing form, not a wrong result.

## The two written forms

- `@x[0]`: an Array given to a C call is written as the address of its first element, for example `c.snprintf(@buf[0] 16U "n=%d" 7)`. The
  tool refuses the bare name (`an Array is no pointer to its element`).
- `:@` for a result whose C TYPE the script does not name: a cJSON function returns `cJSON *`, so `root :@ c.cJSON_Parse(text)`. The declared
  class `:@char` tells the compiler the result is `char *` (for example `cJSON_GetStringValue`); TinyCC refuses a `cJSON *` assigned to it.

## Known refusals (gaps)

- a bare `return:` (the sentence `a return: of this form is not interpreted yet`);
- a cast to a C TYPE, for example `(cast: (@c.cJSON) 0)`;
- a method whose result is a pointer (`a method whose group describes no integer result is not interpreted yet`);
- a C call inside a cast, `(cast: (@char) c.malloc(n))`: it has no row. Write `x :@char c.malloc(n)`.

## Protection

The runner moves the script into the program's own graph: it is for scripts of one's own, written by the team and run on this machine. It is
NOT for texts from the network or from another agent: the interpreter gives a text from outside its parent and no place in the graph
(interpreter.lm2, frame_top_to_int), and this runner does not do that.

## The example: docs_spec_manifest.lm3

`docs_spec_manifest.lm3` is `tools/docs_spec_manifest.py` written as a script. Its arguments are the root and the mode (`check` or `fix`):

    PRODUCT=OUT sh tools/lm3/judge.sh /tmp/judge-out

`judge.sh` runs the tool and the script on the same trees (a clean tree and a stale one) and compares the line, the value and, after a fix,
the manifest byte for byte. Its summary is in its output folder.


## Line endings and control bytes

`check_docs_eol.sh` runs the LM3 port of `check_eol` and `check_ctrl` from
[check_docs.py](../check_docs.py). Git supplies the NUL-terminated listing.
On success the checker prints the number of tracked paths and exits 0.
A rejected tree prints the Python diagnostic and exits 1.

From the repository root:

~~~sh
sh tools/lm3/check_docs_eol.sh "$PRODUCT" .
python3 -B tools/lm3/judge_check_docs_eol.py "$PRODUCT"
~~~

The judge compares output bytes and exit status on five temporary trees.
The cases cover index and working-tree endings, binary classification,
allowed control bytes, the first offending byte per line, truncation at
12 findings, UTF-8 paths and a removed working copy. It prints the time
of each Python and LM3 check. The LM3 script covers the Git and byte checks
at the end of `check_docs.py`. The full document checker still runs in Python.
