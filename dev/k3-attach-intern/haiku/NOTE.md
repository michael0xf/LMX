# Attach keeps one spelling per text: scope and limitation

Rule (K3-ATTACH-INTERN, `lmx-dev/kernel-3/kernel/names.lm2`, `Names\chain_attach\rewrite`): when a child arena joins an accepting
arena, every incoming name-table row whose value is a spelling that the accepting chain already holds for the same text takes the
accepting spelling as its value, and the incoming self-row of the duplicate spelling is released. The accepting chain is only read
(`Names\chain_spelling\find`), so nothing fails after the join starts.

Limitation: a kernel cache of a spelling address is valid only in the arena that interned it; attach does not rewrite caches.
Spelling addresses held outside the name table (for example `binding.lm2` lines 1880-1881) live in the translator's own arena,
which is never attached into another arena, so the rule above does not reach them.

Test: `lmx-dev/kernel-3/tests/name_identity.lm2`, group `check_attached_once` (codes 81-93) and `check_attached_fields` (codes 21-30).
