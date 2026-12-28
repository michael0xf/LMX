# coder's `copy_measure` under callgrind (230's tool, gcc -O1; `run.sh`; 28 December)

The copy call: 21.1 G of 28.2 G of the run (CPU 20.3 s under TinyCC, per coder's print); 379 697 Structures.

| part | G | what |
| --- | --- | --- |
| `Tables head_key find` from `NativeRows ... copy` (397 700 calls) | **10.7** | for EVERY copied Structure the native rows (about 3 367) are walked as a linear list: quadratic |
| `Arena head_address_count_to_ref_KernelChunk` (13.2 M calls) | 1.7 | owner of an address found by walking the chain of chunks |
| copier's map (AddressTable) | not at the top | the weak hash of mac-sonnet's finding is not the cause here |

Mend: walk the native rows ONCE and map each row's key through the copier's map (O(rows)), or an address-keyed table for them; the owner question by a range table, not the chain.
