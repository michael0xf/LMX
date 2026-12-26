# The 263 «не написано» on 222: the cheapest forms to write next (haiku, 26 Dec 2026)

Source: `otherwise/CHECKS-222.tsv` (the books on 222, 764 of 764). Two lists, by who is right.

## A. The interpreter is right, the translator refuses with 15 (not written yet): 15

| program | expected | translator on 222 (Tool 15) | interpreter on 222 |
| --- | --- | --- | --- |
| `g0941/01a.lm2` | 2 | Tool 15 An Array of Structures is not written in this declaration form. p in Probe\run | 2 |
| `s0896/01a.lm2` | 3 | Tool 15 throws payload (a place of a catch for the values of a failure) return in Probe\run | 3 |
| `s0896/01b.lm2` | 7 | Tool 15 throws payload (a place of a catch for the values of a failure) return in Probe\run | 7 |
| `s0911/01a.lm2` | 2 | Tool 15 an input left out of a call through a pointer to a signature x in Probe\run | 2 |
| `s0911/01b.lm2` | 3 | Tool 15 an input left out of a call through a pointer to a signature x in Probe\run | 3 |
| `s1242/04a.lm2` | 3 | Tool 15 A declaration written as a value in this position is not written yet. a in Probe\run | 3 |
| `s1242/05a.lm2` | 2 | Tool 15 The parent of what an input holds is not written yet. step in Keep\read | 2 |
| `s1242/05b.lm2` | 1 | Tool 15 The parent of what an input holds is not written yet. step in Keep\read | 1 |
| `s1548/03a.lm2` | 0 | Tool 15 A statement that is a bare word is not written yet. op in Stored\test | 0 |
| `s1548/03b.lm2` | 1 | Tool 15 A statement that is a bare word is not written yet. op in Stored\test | 1 |
| `s1888/04b.lm2` | 42 | Tool 15 This word of the language is not written yet. yield in Produce\next | 42 |
| `s2360/01a.lm2` | 1 | Tool 15 A call whose lexical parent is needed here is not written yet. A\Item in Probe\run | 1 |
| `s2360/01b.lm2` | 0 | Tool 15 A call whose lexical parent is needed here is not written yet. A\Item in Probe\run | 0 |
| `s2575/01b.lm2` | 9 | Tool 15 an input left out of a call through a pointer to a signature x in Probe\run | 9 |
| `s3145/01b.lm2` | 0 | Tool 15 This form of satisfies is not written yet. satisfies in Probe\run | 0 |

## B. The translator is right (the number), the interpreter says not yet: 14

| program | expected | translator on 222 | interpreter on 222 (not yet) |
| --- | --- | --- | --- |
| `s0056/02a.lm2` | 16 | 16 | нет ответа a call of a post was not made: a call of what is not one method of the program is not interpreted yet |
| `s0056/02b.lm2` | 4 | 4 | нет ответа a call of a post was not made: a call of what is not one method of the program is not interpreted yet |
| `s0115/02b.lm2` | 8 | 8 | нет ответа a call of a post was not made: an operation of this sign is not interpreted yet |
| `s0437/01a.lm2` | 7 | 7 | нет ответа a call of a post was not made: a call of what is not one method of the program is not interpreted yet |
| `s0504/01a.lm2` | 8 | 8 | нет ответа a call of a post was not made: a call of what is not one method of the program is not interpreted yet |
| `s0536/03a.lm2` | 8 | 8 | нет ответа a call of a post was not made: a conditional whose other branch has no TYPE that is told without evaluating it is not interpreted yet |
| `s0536/03b.lm2` | 18 | 18 | нет ответа a call of a post was not made: a conditional whose other branch has no TYPE that is told without evaluating it is not interpreted yet |
| `s1180/01a.lm2` | 19 | 19 | нет ответа a call of a post was not made: a call of what is not one method of the program is not interpreted yet |
| `s1180/02a.lm2` | 19 | 19 | нет ответа a call of a post was not made: a call of what is not one method of the program is not interpreted yet |
| `s2402/02a.lm2` | 77 | 77 | нет ответа a call of a post was not made: an operation of this sign is not interpreted yet |
| `s2402/02b.lm2` | 0 | 0 | нет ответа a call of a post was not made: an operation of this sign is not interpreted yet |
| `s2922/01a.lm2` | 1 | 1 | нет ответа a call of a post was not made: a length of what is no Array and no pointer to a Structure is not interpreted yet |
| `s2933/02a.lm2` | 15 | 15 | нет ответа a call of a post was not made: a name that no place of the method has is not interpreted yet |
| `s3320/03a.lm2` | 2 | 2 | нет ответа a call of a post was not made: a length of what is no Array and no pointer to a Structure is not interpreted yet |

Not in B: `s3320/03b` — the translator prints 2 where the expectation is 1 (a translator fault), the interpreter says not yet.
