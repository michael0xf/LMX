# native_row on the join of 224, and TinyCC on the Mac

Both over `dev/k3-work/opus/join224/kernel`.

- `apply.py TREE`: a signature written inside a group, `Callee_Entry :: @(NativeRowCheck\callee_data)`, was taken for the method of a bare `@` field, and its lines were asked from the group around (0 inputs: a false refusal). The group around is now taken only where the shape is no header (a header holds declarations, blocks of one TYPE, `const:`, `required:`, `context:`, `throws:` and `return: TYPE`, no code). Rows: `sig_in_group` (run 0), `sig_in_group_wrong` (refused 11), `sig_in_group_modified` (run 0).
- `apply_mac_guard.py TREE`: TinyCC on macOS defines `__GNUC__`, so the five guarded prototypes of the sized atomics were skipped, the calls were implicit `int`, a pointer was cut to 32 bits: every program of the join faulted on the Mac, the empty one too. The condition gets `|| defined(__TINYC__)`. Linux and Windows TinyCC define no `__GNUC__`, so nothing changes there.
- Proof on the Mac: generations 2 and 3 of the join with both are equal; `native_row` 0, `field_call_pointer` 44 under TinyCC.
