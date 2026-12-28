# `yield` in the body of a loop: the references of a suspended frame (mac-sonnet for fable_pc, 27 December 2026)

**The task** (opus): `yield` in `for:`, `each:`, `until:`, both roads; the book's program is `each:` over a local Array that is an input with a
default, `yield: item`. The frame is kept as it stands: a local Array is a reference to its record in the arena, so the reference is kept.

**What is there.** A suspended activation keeps an Array of `size_t` words of the arena (`turn.lm2`, `Turn\...\suspended`), two words a place, and
hangs on the list `arena\suspended` by a link of four cells: occurrence, words, next, lexical reference. The collector marks from the link
(`collection.lm2`, the roots). It does not read references out of `size_t` words, and `yield` today refuses every place that is no scalar.

**What a loop needs.** Its counters are places like the others. An `each:` also holds the Array it goes over (`lm_s<N>`), and the method the Array
`numbers` itself: two references that nothing else of the graph may name, so a collection at the end of a turn would take them.

**Proposed form.** A fifth cell of the link: a Structure of N reference cells (`@`), made with the words. The places that are references go there, the
scalars stay in the words. The collector marks the Structure's cells as it marks any Structure's; nothing new in it. The record is cleared when the
activation ends, as the words are, so it holds nothing after. A reference of another kind than an Array (a `@T` to a record) goes the same way.

**Not proposed:** a copy of the elements (it would change what `numbers` is after the resumption), and keeping the reference in a `size_t` word
(the collector would not see it).

**Question.** Is the fifth cell of references the form? If not, which. Without an answer I write `for:` and `until:` (scalars only) and leave `each:`.
