# `p\\position\\x`: a field of a block of the Model behind a pointer, in the translator (mac, 28 December; for 232)

`python3 -I apply.py KERNELFOLDER` (walk.lm2 only), over 230 (be5e0b91d). Three rows in `rows.tsv` (read 7, store then read 10, two blocks deep 32), programs in `tests/`.
The typing walk enters a block of data behind a pointer and reads its field (it entered only a group that holds methods); the writer of a field behind a pointer goes
through the blocks to the last name, counting the reads from the Model. s1548/03a is another part (`../stored-test`).

Proof: generations equal; the four rows and 60 neighbours of mac-finder's list, 64 of 64.

черновик: dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md:272 (a written Structure: the translator knows both; the index is the candidate's); no draft of Astra's on
`p\\position\\x` (mac-finder, dev/k3-work/mac-finder/DRAFTS-FOR-232-20261228.tsv).
