# The order of the parts of mac-opus for 234, over 233M (for opus)

1. texts/field-by-path/group_input.py (KERNEL3): the row view_group_place refuses again
2. texts/modifier-tables/apply.py (KERNEL3), then lmx-dev/review/astra/mail/modifiers.patch (patch -p3 in KERNEL3)
3. mac-sonnet/modifier-readers/apply.py (KERNEL3/kernel)
4. texts/immutable-address/apply.py (KERNEL3)
5. texts/field-by-path/apply.py (KERNEL3)
6. the receiver of a conversion by coder (apply_receiver.py), where it is ready; it adds its case to `Walk\state_node_to_int_computed\written`, so it goes after 5
7. mac-sonnet/const-fold/apply.py (KERNEL3/kernel), after 6: it asks for the receiver only where the kernel has one
8. the collector of Astra: turns, models, each, idle (after the mail)

Rows: the ACCEPTANCE-ROWS of each folder; ROWS-GROUP-INPUT.tsv here; modifier-tables/ACCEPTANCE-ROWS-beside.tsv replaces two rows of the table; mac-haiku/const-rows/ROWS.tsv; block_computed_call and
block_computed_sum change their expectation to refused:11 with the words of 5. Without 6 and 8 the whole lies clean over 233M (build/texts/mc/f49); its generations are not run yet.
