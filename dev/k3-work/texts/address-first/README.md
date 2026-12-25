# `@p\field` is `(@p)\field`, whatever p points to (24 December 2026; ordered by opus)

Over the files of 203 (509167264) after ../sys-arena: `apply.py KERNELFOLDER`, walk.lm2, one place (the first operand of a path).

LMX_grammar :745: "Prefix `@` binds before postfix `@`, which binds before path `\` … To address the complete path result, write `@(S\field)`." For a Structure named directly `@S` is that Structure, and the path goes on from it (prefix_address_path). For a variable that is itself a pointer `@p` is the address of its place, one level deeper than p. The book has no sentence that leads from there to a field, so it is refused with 15 and the spelling named.

Before: for a pointer to a record of C the walk wrote `&p->field`, and C's own precedence made that the address of the field; for a pointer to a Structure of the program it wrote C that does not compile ("field not found").

The texts that meant the address have got their brackets in ../sys-arena: walk.lm2 two lines, and index_paths, `@(b\call_from[…])`. In index_paths the index binds to its step `call_from`, not to the whole path, so the prefix `@` still stood before `b` alone.

Tests: refused_path_address_record, refused_path_address_structure.
