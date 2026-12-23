# A call from a nested group leaves out a formal of the outer group that has `0`: the C names `lm_link`, which it does not declare

Found by fifth, 23 December 2026. The two files are kernel/graph_transfer.lm2 and kernel/layout.lm2 as they stood, on main of that night; no smaller text was found
(two small shapes translate rightly). To see it: lay the two over kernel-3/kernel and translate the case `child` (tests/child.lm2) by the shared tool; TinyCC answers
`error: 'lm_link' undeclared` in `GraphTransfer_context_value_context_target_copy`.

The shape: the group `GraphTransfer\context_value` has the formal `link :int 0`; its method `copy` reads `link`; the group `context_target`, nested in `context_value`,
calls `context_value\copy(context x)`, leaving `link` out. The C of that call passes `lm_link[0]`, a name the calling function does not declare. A second effect seen
with the same text: the default is read from the program graph, so every copier takes the pointer to the graph, and an address-taken method that reaches it is refused.
