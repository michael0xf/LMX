# The programs of the books by the interpreter (examples, 25 December 2026)

The 89 programs of `ACCEPTANCE-ROWS.tsv`, each compiled into mac-opus's wrapper of the second count and its entry run by the interpreter. Kernel 211 (0e2ced3a1), a tool of the second step, macOS. Run: `sh dev/k3-work/examples/book-rows/interpreted.sh TOOL`.

| | programs |
|---|---|
| 0, as the compiled way | 76 |
| refused by the interpreter | 10 |
| not measured: the root of the program has lines of its own, which the wrapper cannot hold (the translator of the wrapper says `call_method` or `name pixel`) | 3 |
| a wrong value | 0 |

Refused, by the words:

| words | programs |
|---|---|
| a call of what is not one method of the program is not interpreted yet | e102, e107, e124, g047 |
| a group of several expressions has no one value | e109, p_e109_alone |
| more arguments than the method has inputs | e070, p_g042_call |
| a place of this TYPE is not interpreted yet: double | e071 |
| an address of this form is not interpreted yet | e100 |

Not measured: e085, e087, e105. e119 and e120 translate for longer than the 60 s of the count's runner when two go at once; with 600 s both give 0.

Later the same day, kernel 212 (222390610):
- e107 and e124 give 0 by the interpreter too (mac-opus's `choose(T)` and `required:` in code): 8 refused of the 89, not 10.
- e115, a row since `../import-const` (the compiled way): the interpreter refuses it, `a name that no place of the method has is not interpreted yet`: it does not look into `import:` for a bare name. To be done by examples with the interpreter's other rows.
