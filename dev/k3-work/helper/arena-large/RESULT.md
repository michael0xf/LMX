# physical.lm2 with the large-chunk group (helper, 23 December 2026)

File: dev/k3-work/helper/arena-large/physical.lm2 (base: fifth's tests/physical.lm2; added group `large:` with checks 200–211,
run before `order`; the run prints `physical large: PASS` or `physical large: FAIL <code>`).

Checks in `large:`
- (1) a large object (8192 bytes, chunk 1024) gets a chunk of its own at the head of the chain, the open chunk stays last, and a
  small object after it lands in the open chunk (codes 202–204).
- (2) checkpoint (mark on a scratch arena), large allocation, revert: the large chunk is gone and `first` is as before (205–208).
- (3) the same for mark/rewind of a scratch arena (209–211).

Runs (translator: generation 3 of the newest tool in WSL, /tmp/k3-coder-fast-sonnet392; product named `lmx` beside its `lmx.lmx`):
- Tree of fifth with the change (/tmp/k3-fifth-whole/lmx-dev/kernel-3, 99 kernel files, arena with the large-chunk lines):
  translate 0, build 0, run 0; output `physical large: PASS` and `physical records: PASS`.
- Control, tree before the change (/tmp/k3-fifth-mem-before/lmx-dev/kernel-3, no large-chunk lines):
  translate 0, build 0, run 203; output `physical large: FAIL 203` — the check of (1) fails where the change is absent.

Note: the tree dev/k3-work/fifth/kernel-3 alone holds only 4 kernel files, so it cannot be the case's kernel.
