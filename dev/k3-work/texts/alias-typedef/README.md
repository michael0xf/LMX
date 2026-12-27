# The typedefs of the aliases are read as the text of their own module (mac-opus, 27 December 2026)

For kernel 228, over 227 (7098bae00).

A tool that does not know its own kernel walks every method. The program of `mac-sonnet` with two `catch: interpreter:` was refused then, exit 11, «a declaration spells a type word that is no system TYPE and no type of the unit», at `lm_shape_30`; the TYPE is `Calls_Host`.

Cause. `Host :: @(Calls\host_data)` stands in the module `Calls`, and `state_holder_text_to_int\aliases` finds the steps of the path from the root. A program sees no name of the kernel bare, and whose text is read was told by `state\method`: the method that the walk had LAST. After a method of the program `Calls` was hidden, and the typedef was passed over in silence.

Now a path of an alias is read as the text of the module where it stands. It does not depend on the order of the walk any more, and an alias of a program sees no kernel name bare, whatever was walked before it.

HOW TO ASK. `python3 -I stranger.py TOOLFOLDER OUTFOLDER` makes a copy of a tool that does not know its kernel: one digit of the writer in the line `/* text … */` of the C beside it is changed. The released 227 refuses the program by such a copy, and by the usual tool answers 2. No build is needed, about 30 seconds.

With the part: the first generation translates the program, and it answers 2.
