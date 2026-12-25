# slice 0 of fifth's START-SHARE3-PLAN: which programs can start by their own text (speed, 25 December)

**Proven by running, on the 682 products of join206's acceptance** (`cutrun.sh ACCEPTANCE TOOL_C OUT`, in WSL): each
product is cut by hand (helper's `cut.py` for the text; `cut_c.py`: kernel_end 0, every root step of index >= kernel_end
counted from it) and run beside the whole one, both built by the same command; exit and output compared (`result.txt`).

- **468 run alike** on their own text;
- **160 differ** (108 abort, 14 segfault, the rest another exit or output): they need the kernel's graph, **or the hand
  cut is at fault for them; the two are not told apart**. fifth's slice 1 (root steps printed as kernel_end + k) makes the
  cut exact; run this again then;
- **54 not built** by the script's plain compile command (packages' flags): not checked.

A run alike proves only the path that ran.

**`count.py`'s count of 391 own / 157 whole is wrong, do not use it:** in a method's C `lm0_graph` is the method's owner,
not the root, and the root is reached by climbing (`Records owner_above_to_ref up`) and then an index; the script
counted indices from the wrong Structure. Its lists of who calls translate, toLmx, the interpreter, the Door and who
makes a Thread are by names and stand; among the 468 that run alike, 99 make such a call.
