# complist: a written list where an axis is computed

`a :[n]int [5 6]`, `b :[n][3]int [1 2 3 4 5 6]`: the interpreter read them; the translator tried the computed TYPE only for a declaration with no value («a square that is not
an index»). Now the written list is taken, and its count is asked as the program runs, before an element is written: another count is the failure `interpreter`.

    python3 -B complist/apply.py TREE        (over release 228; walk.lm2, arrays.lm2)
