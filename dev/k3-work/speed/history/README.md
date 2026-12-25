# The 13 seconds of 23 December beside today (speed, 25 December; run.sh; one run each, 05:42, load about 6)

| tool (seed of) | input | lines / files of kernel | calls | user s | peak MB |
| --- | --- | --- | ---: | ---: | ---: |
| d424f4fb0 (23 Dec 06:48) | kernel 3635e48b2 | 56 316 / 100 | 7 315 M | 51.7 | 184 |
| 3635e48b2 (23 Dec 07:26, «13 s») | kernel 3635e48b2 | 56 316 / 100 | 2 390 M | 20.8 | 184 |
| d68226d63 (207, today) | in204b | 83 866 / 102 | 2 834 M | 31.5 | 398 |

Neither side reads the other's kernel (the old tool: no module Imprint in today's; today's: Stub lacks groups in the old),
so there is no one input. The 13 s were helper's on a quiet machine over a tree `head-e2` (dev/daily/2026-12-23.md); the
same tool over its own kernel is 20.8 s in this loaded hour, where 207 is 31.5 (23.6 in the quiet window). Per line of
kernel: 0.37 ms then, 0.38 ms now: **the seconds grew with the kernel (+49 % of lines), not by a loss per line**; calls
per line fell (42 k -> 34 k), and a call costs more now (memory doubled). Today's tool also writes the graph's text
(4.6 MB), which the old one did not.
