# The search of words and the native thunks' scan: the first byte before a comparison (helper, 24 December 2026)

Files: `kernel-3/kernel/text.lm2` (the loop `among` of `Text\words`), `kernel-3/kernel/l1_text.lm2` (`L1Text\words\equals\text`),
`kernel-3/kernel/native_thunks.lm2` (the method `text_bytes_count_to_int\fnptr`). BASE: d3ff4672b. Each change asks the first byte before
a comparison of bytes: a comparison runs only where the first byte is equal (`count = 0`, and the length, keep their answers). Nothing else changes.

Proof (each tool on its own sources; the same input for the kernel):
- one translation of the kernel's sources of the base by the base tool and by the changed tool: `lmx.c`, `lmx.build`, `lmx.lmx` are byte for byte
  the same (for the first two changes, and for the third: 3 806 848 bytes of C identical);
- the ten programs of the acceptance table (base, physical, names, lexer, literal_typed, printer, arrays, places, forms, l1_text): the definitions and
  prototypes of each entry's unit (`l_lm_program__<Unit>_…`) are the same in the base tool's product and in the changed tool's product, in all ten.

Calls of `Memory\left_right_count\compare` by call site (the same input: the j161 kernel; site counts by `count_sites.sh`):
- the tool of 2716ce893: 71 750 920;
- the tool of 8355c3dd6 (the base of the changes that came after it): 276 995 909;
- the tool with the three changes (`mend3`): 67 894 497.
The difference of 205 million came from one caller, `NativeThunks\text_bytes_count_to_int\fnptr`: 206 574 443 calls before, 881 574 after. It scanned
the text of the declarations for `fnptr: ` at every position, for every word of a line, and compared at every position. The word search (`among`,
`equals`) costs about 3,6 million comparisons per translation.
