# speed-read (helper, 29 December 2026; speed's READ-COST request): the cost of one outer data read, drafts only

Status: DRAFTS. climb.lm2 and formal.lm2 are not translated yet; their call forms (Root\Mid\Leaf\walk() and Root\run()) and the nested groups are unconfirmed.
Nothing is measured here: the measurement waits for the table of 232 (opus: "table ended") and for the room to be quiet.

What is measured (speed): instructions a turn by callgrind (or perf) under TinyCC and under gcc -O2 (the release compiler, to be named), for
(1) climb.lm2: the loop reads the root place grid through two steps up and two index reads on every read;
(2) formal.lm2: the same loop reads the same values through a formal that the owner passes.
Both give exit 216 (3800 mod 256) when translated and run, so a wrong form shows at once.

Next: when the room is quiet, translate both drafts; fix the call forms by the translator's words (not by guessing); then measure with callgrind under the TinyCC product, and once more under gcc -O2.
