# How far what we counted was truly interpreted (25 December 2026, over 207, d68226d63, without top-rows)

The interpreter was made to print every method that it calls by machine code, the handed one apart (a print in `by_row`, a build of its own, laid nowhere).

1. The tests that name the interpreter, 62 rows, the long way: in none was a method called by machine code, the handed one or another. They hand it texts, and a text has no rows. 60 end by 0. TWO WERE NOT BUILT, sljit_int and sljit_wide, for want of sljitLir.c in my small harness, and so NOT COUNTED: opus found by the table of 209 that both hand methods of the live graph, which went to machine code. For them the sentence above does not hold; ../sign-type mends what then showed.
2. haiku's count reads each case as a text: no rows by construction. Not run again for this.
3. The second count, 40 programs drawn by lot from the rows that expect 0, the short way: the handed method was never called by machine code. 33 gave a result; the others were not translated or not prepared as wrapped programs, or ran out of their time. All methods called by machine code are of the kernel, but for one program: registration_walk, whose module stands under `immutable:`, and the wrapper looked for modules at the first column only.
4. The wrapper is mended (../own-count/own_count.py, named_in). It concerns 16 rows of 768. All sixteen were run again with their own methods hidden: the same answers as the table where they give a value, and the same refusals by words.

So what was counted as right was interpreted. What was wrong was the way open to it: a method of a group inside, handed to a run by a program that does not hide its rows, went to machine code; of the rows looked at here none did that; sljit_int and sljit_wide did (see 1).
