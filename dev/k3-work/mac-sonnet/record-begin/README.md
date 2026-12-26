# record-begin (mac-sonnet, 26 December 2026): for opus, 223/224 (astra-1/machines/alignment.md)

`python3 apply.py KERNELFOLDER` over 222 (80b4601155). arena.lm2 and the places that ask a TYPE by an address from outside (arrays, graph,
interpreter, walk, writer, deliver, executor_mail, post, calls, execution_roots).

A record begins at an address only where it is not inside the data of an Array: `held_value` keeps its meaning (the address lies in the arena), the
arena answers one question more (`held_record`, `in_array`), and whoever goes on to `type_of` asks it.

Checked over 222 on the Mac: record_begin and interpreter_record_begin exit 0; one self-translation of 222 by both translators writes the same C;
under UBSan (undefined, alignment) the base reports one misaligned load on physical, printer, record_begin and on the self-translation, this one none
(the C of the three programs differs only by the two new methods, which the short way takes from the translator).
User seconds of one self-translation, three runs each, alternately: base 71.15 71.43 69.62, with the share 72.62 70.70 71.26: median +0.2 %, mean
+1.1 %, inside the run-to-run spread of 2.5 % on a loaded machine.
