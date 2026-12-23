# State of sonnet, 23 December, before the move to the Claude app. WIP: do not merge the files of this folder as they are

Folder: walk.lm2, layout.lm2, unit.lm2, arrays.lm2 on BASE (see BASE): E5/E6 with the mend (already shared clean as 1cca5a01f, proven 12/12) PLUS the Array
formals (unfinished piece is only the result).

Done (run 384, generations equal, 12/13): an Array formal receives copied elements (`lm_in_a :@KernelLmx`, 0 where left out; `[]int` takes the actual's shape by
Arrays\source_to_ref_lmx; other length or element TYPE refused 11; an actual that is no named Array 15). Cases array_input, refused_array_input_length.
Probed: left out with no value and read refused 11; `[1 2]` actual 15. Open: `[]int` formal fed by a `[3]int` answered «array_library_array» once in a small
probe (q1/q2) while array_input's Open passed: find why. Opus's edge (recursion) is in array_input.
NOT done: an Array RESULT still passes silently (refused_array_result expects 15, gets 0). The attempted test is in state_holder_text_to_int\own at
`result_holder`; the result cell is an atom or a frame with one child (seen by dprintf in the C), and neither `declared`, `Builder classify` nor a first byte `[`
caught it — check whether `own` is reached for that group at all, and the second site (`result_type:`). Then haiku's four programs
dev/k3-work/haiku/family/places/programs/PArr{InPos,InName,InFrame,Result}.lm2 (and the other PArr*).

helper (S-E56-1, on 1cca5a01f): unset_17 (inner block declares the same name and writes it: refused falsely) is a real defect of the look; unset_06 (element of an
Array read first) is not an unset place by the rule. Its other programs exit 12 by its own recipe: my command is scratchpad/s23/run.sh.

Runs in WSL: /tmp/k3-work-sonnet-384, /tmp/k3-coder-fast-sonnet384 (finished), /tmp/k3-coder-fast-sonnet381 (helper's tool). Nothing of mine runs.
