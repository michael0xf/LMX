# Order 0 (i), 24 December: order0.lm2 — 100 000 000 calls of a method that reads one declaration of the root; the same C by hand reading from the owner (from_owner.py).
# TinyCC, user time, 5 runs each by turns, load 6-10: from the root (today) median 4.16 s, min 3.91; from the owner median 3.08 s, min 2.77: about 11 ns a call less.
# A scalar declaration read by the method itself is not read at all per call: the tool hoists it into a hidden formal (the first two forms tried).
