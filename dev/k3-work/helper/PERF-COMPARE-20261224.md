# The search of words in the identifier spelling: the first byte before a comparison (helper, 24 December 2026)

Files: `kernel-3/kernel/text.lm2` (the loop `among` of `Text\words`) and `kernel-3/kernel/l1_text.lm2` (`L1Text\words\equals\text`).
BASE: d3ff4672b. The change: a comparison of bytes is made only where the length is equal and the first byte is equal; with the count
of zero the answer is the one it was. Nothing else changes.

Proof (each tool on its own sources, and the same input):
- one translation of the kernel's own sources (the base's) by the base tool and by the changed tool: the outputs `lmx.c`, `lmx.build`,
  `lmx.lmx` are byte for byte the same;
- the ten programs of the acceptance table (base, physical, names, lexer, literal_typed, printer, arrays, places, forms, l1_text): the
  definitions and prototypes of each entry's unit are the same in the base tool's product (on the base sources) and in the changed tool's
  product (on the changed sources), in all ten.

Calls of `Memory\left_right_count\compare` in one translation of the kernel, by the same tool on the same input (the base kernel): base
300 464 010, changed 296 842 560 (−3,6 million; the total of kernel method calls 3 812 838 148 → 3 809 257 974). The word search costs about
3,6 million comparisons per translation; the bulk of the calls is elsewhere: see below.

Where the difference between two tools comes from (the tool of 2716ce893 and the tool of 8355c3dd6, the same input, the j161 kernel): the
difference of the comparisons is 205 244 989, and 206 574 443 of it is one caller, `NativeThunks\text_bytes_count_to_int\fnptr` (native_thunks.lm2,
from 8355c3dd6): it scans the text of the declarations for `fnptr: ` at every position, for every word, and compares at every position. The next
change (the first byte `f` asked before the comparison, native_thunks.lm2) is not in this share: it is proven separately.
