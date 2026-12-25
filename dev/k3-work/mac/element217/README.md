# An element of an Array field of a record of C (mac, 25 December 2026, over 217 with ../gaps217; asked by opus)

`apply.py KERNELFOLDER` over a kernel that has `../gaps217` (218); `kernel-3/kernel/walk.lm2` is the whole proven file. Test `kernel-3/tests/l2_gap_element.lm2`, row in `ACCEPTANCE-ROWS.tsv`.

`@addr\sun_path[0]`, `entry\d_name[1]`: the step with an index in a record of C has no TYPE the walk holds, so it was refused («path_index_member»). The index is typed and the step is written as it stands; the field and its elements are judged by C from the header.

PROOF (macOS, 25 December): generations equal; the C and text of main by the two tools the same; 92 neighbouring cases asked, 92 passed. The test uses `struct dirent` of <dirent.h>, which C on Linux and macOS both declare.
