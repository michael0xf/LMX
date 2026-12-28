# `yield` in `each:`: what is to be written (mac-sonnet, 27 December 2026)

Form: fable_pc, the end of dev/k3-actors/fable/SUSPENSION-20261226.md. The kept places are one ordinary Structure of records hung on the link; the
words keep the number of the `yield` and the lexical reference.

1. `turn.lm2`: the link of `suspended` gets the places Structure (a fifth cell of the link; the words Array keeps its three header words). Made
   with its records once for an activation, cleared when the activation ends.
2. `walk.lm2`, the writer of `yield`: a place is stored through its cell, in the order of the declarations: a scalar into its `{type value}` record, a
   pointer into its pointer record, an Array as the cell itself (nothing copied). The flags of `for:` and `until:` are places of the same Structure.
3. `walk.lm2`, the writer of `each:`: the Array gone over (`lm_s<N>`) is an Array cell, the counter (`lm_e<N>`) a scalar; the refusal of `each:` and
   of a place that is an Array goes. The method's own Array (`numbers`) is a place like the others.
4. `interpreter.lm2`: the index and the Array of an `each:` are kept in the frame, and the statement that loads the item is passed over on the way back.
5. Rows: F_yield_loop_book 15 on both roads; a collection between two resumptions leaves both Arrays alive (owed to fable_pc).
6. Counts owed to fable_pc: the pair on the real Structure, with the making of the records: 10 000 000 resumptions of one activation, and 3 an
   activation; kernel and C switches named. Above a tenth: the two numbers to fable_pc before anything is changed.
