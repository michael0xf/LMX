# One block for a row of the address/record association (records.lm2 arena_association; names.lm2 bind), over origin/main; fable_pc's four conditions:
# each of the three keeps its own TYPE before it; nothing writes a NEW key or next record into a name row (the collector writes the value in place, a join
# appends by next's value); the collector frees whole chunks only, so the block is never freed in part. A translation: 9 900 065 -> 5 964 855 requests of
# memory; Reader: bind 29.7 -> 22.8%; the tool's start median 3.27 -> 3.06 s (min 1.94 both, load 10); same C (hash line); generations equal, 95/96 (the one: sqlite_two_threads, not prepared in the first tree for want of lmx-dev/libraries; with libraries it PASSES), 30/30 with freed memory poisoned.
