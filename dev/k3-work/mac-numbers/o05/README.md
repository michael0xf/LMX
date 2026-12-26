# O05 (finder's NOT-WRITTEN-219.tsv, «the number or result differs from the book»), looked at on 221, 26 December

The eight programs, by the translator (run by build/mac-numbers/o05b.sh: a one-step tool over 221):

- o-types0069/01a, 01b: no fault. The page says `bool` is `_Bool` (operators/types.en.md:77): sizeof(bool) is sizeof(char), and the programs expect the opposite.
- s0056/03a (`value : 08`): no fault. A colon that stands apart is an atom (LMX_grammar :781), so Doc holds three fields and length is 3; `value: 08` (01c) gives 1.
- s0056/01d, 03b (`value :int 08`, the field never read): translates. `08` is no number (LMX_grammar :210, «when a number is required»): where one is required it was refused as «a whole
  number past the widest machine TYPE», which was wrong; mended in ../o05fix. An unread field of data is NOT checked today, which is a FAULT by opus's reading of the same sentence
  (a declared `:int` requires a number whether the program reads the field or not): to be mended after O06. Read, it is refused («not one record value»). The graph holds the
  declaration with the word `08` as written and no value (neither 0 nor 8).
- s2148/01b (`a[row][0]`, row = 2^63): the native gives 19, which LMX_semantics :2157 allows («Native L2 omits automatic checks without making invalid accesses meaningful»). The
  interpreter cannot take `a[i][j]` yet: «a call of what is not one method of the program is not interpreted yet» (a form not written, any indices; `a[i]` is interpreted and checked).
- s3020/01a, 01b: faulty programs (they need `Message\canonical_chunk_size\open`); 01c and 01d, which have it, give the book's 11 and 10.
