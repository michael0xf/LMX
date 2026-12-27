# lmx-operator: a variable of TYPE `lmx` under an operator is its target (WALK-NOTES, Section 67)

Base: join227. Done: THE INTERPRETER (apply.py, interpreter.lm2): the 27 programs of mac-haiku (owed-227 M_link_*, lmx-operator-228) and the bare twins answer as expected.
Changed answers: `!x` and `x ? 1 : 2` over a block of declarations are now refused (on 226 the interpreter gave 0 and 1), as `!Box` is.
The translator groups the target where the text of the method proves it, else refuses naming the step.

Proven over join227 (0d2f0eff4): equal generations; the programs of mac-haiku and the bare twins answer as expected on both roads; 46 of 47 neighbours.
Also written: the step `x\a`, `x@\a` through a link, found by name while the program runs, on both roads.
