# assign-array-field: an Array field in an assignment of a Structure (232)

`python3 apply.py KERNEL` over base232 (232K); arrays.lm2 alone. `First := Second` assigns the fields (LMX_semantics 11.3); for an Array field that is the ordinary assignment of an Array (12.1.3): the elements go into the
destination's own storage, an open extent takes the source's length. The value held before the first store, which Mix calls as `duplicate_fields_to_ref_lmx`, gets an Array of its own. structure-assign had refused
every Array field by words, and Mix stopped on its Page. A nested Structure stays refused by words until the grouper writes it (plan 65). An Array field given an Array of another element TYPE ends by words.

State (29 December, macOS): three generations equal, C 013f57ebe9464099, 48, pointers clean. The rows of ACCEPTANCE-ROWS.tsv are right on both roads, but assign_open_empty by the translator alone (42): the
interpreter refuses `sys.resize` of an Array field by words. assign_array_words replaces the row of structure-assign that expected an abort. Neighbours: 384 of 385 (graph_copy_bytes needs two runs, which the script of rows here does not make). Mix: check_text and check_pages pass by the third generation;
check_storage is refused at the translation by 232K without this part too.
Not asked by a row: a field that is an Array of Structures (`list :[2]Item`), whose elements take the fields one by one: `Two\A\list[1]\n` writes a C that does not compile (233, element-path);
kernel-3/programs/assign_instances_field.lm2 waits for it.
