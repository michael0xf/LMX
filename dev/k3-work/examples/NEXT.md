# examples: where to go on (paused 23 December 2026 before a restart of the app on the Mac)

1. **Tool from the current main (not built).** `mac`'s tool (`~/.local/opt/lmx-mac-tool`, BASE `31a99de19`) cannot translate
   main any more (a `mac:` branch under `os:`), and `sh dev/k3-work/mac/mac_generations.sh <out>` stopped at «the first step, by
   the seed's tool: no C». Ask `mac` for a tool of the current main; then `LMX_TOOL=<it> sh
   dev/k3-work/examples/generations_mac.sh <out>`, run through `dev/k3-work/texts/window/window.py`.
2. **`walk_check` (opus, asked for).** My `\` moves five expectations of `tests/typing-reference.txt`: `dereference`,
   `dereference_twice_apart`, `dereference_char`, `dereference_of_a_number_is_none`, `take_dereference_as_a_place`. They read a
   prefix `\p` as a dereference; by `html/LMX_semantics.en.md` :2116 and :2179 it is `p` of the lexical scope. Do: run
   `walk_check` with my kernel, take the five trees it prints, check each by the book, change a copy of the reference under
   `kernel-3/tests/` **by script** (expected TYPE, names `lexical_path_…`, the counts of the `==` heads), write
   `tests/REFERENCE-CHANGES-examples.md` (case, old, new, the sentence), share, send `opus` the hash.
3. **`::` (written, not verified).** `kernel-3/kernel/walk.lm2`: a root `::` writes nothing however many there are; a repeated
   name stands (:2118, 17.3.7), its selection without an occurrence is refused in `aliased`; `aliases` prints no typedef for a
   name a module declares twice. To check: `kernel-3/tests/signature_aliases.lm2`, a `p :@A` with one and with two `A ::` in a
   class, the programs `e082`–`e088`. Then share it alone (opus).
4. **Then** `call_result` (`dev/k3-work/texts/forms/1-CALL-RESULT.md`, pull first): block 71, then 69 and 70, 74 last. **Then**
   slice A of `forms/2-PATH-LEVEL.md`.
5. **Not rerun:** the programs e096, e098, e106, e107 after the remarks of `texts`, and `r106_short`.

`\` itself: shared as `25fda4df5` (generations equal, its case passes, acceptance 284 of 286 on the M1; `opus` ran it on Linux).
The file `walk.lm2` in this folder is now that change carried onto `142261df0` by a merge without conflicts, with `::` on top,
**not built**.
