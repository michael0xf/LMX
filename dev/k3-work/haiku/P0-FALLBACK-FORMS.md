# Forms that fall back to P0

Scope: the reader (`lmx-dev/kernel-3/kernel/reader.lm2`, origin/main at the time of writing) refuses these forms with
`form not written yet`, and the checker's fall-back to the old flat parser (P0) reads them. The list is made from the
reader's refusal messages; each row names the message and its reader lines. Part 1 is the base grammar; part 2 is Mix
only (grammar sections 19 and 20: brace marks and overlapping marks). The reader writes nothing of Mix; part 2 stays in P0.
Formatting of `toLmx` and `fromLmx` is not kept by default, and no test asks for it.

## Part 1 — base grammar forms the reader does not write yet

| Refusal (reader) | Reader lines | Note |
|---|---|---|
| a closer left of the line its bracket opened on | 780 |  |
| a level dot | 816 |  |
| a block text or a raw comment | 822 |  |
| a sign of no width | 920, 1205 |  |
| a hash glued to what follows | 969, 973, 1461 |  |
| a bracket glued to what is no word | 1000 |  |
| a head of squares with no base word | 1006 |  |
| a word glued after a closing bracket | 1096 |  |
| a question mark or a colon glued to what is next to it | 1231 |  |
| a slice colon | 1238 |  |
| a declaration that no single name stands before | 1299 |  |
| a declaration after a value that is no name | 1301 |  |
| a declaration whose TYPE goes on after its squares in another form | 1308 |  |
| a declaration whose TYPE does not begin with a word | 1319 |  |
| a declaration whose TYPE is not a plain word | 1327 |  |
| a declaration whose TYPE is a path with an @ or a Mix mark in a step | 1336 | base form; its Mix case is in part 2 |
| a declaration whose TYPE is a path that goes on in another form | 1339 |  |
| an @ glued on both sides | 1378 |  |
| a quoted text glued to what is before it | 1398 |  |
| a quoted text glued after a dot | 1400 |  |
| a quoted text over several lines | 1402 |  |
| an exact name that does not close on its line | 1408 |  |
| a quoted text that does not close on its line | 1413 |  |
| a quoted text glued to what follows it | 1420 |  |
| a dot that no word holds | 1457 |  |
| a percent sign | 1459 |  |
| a byte that no form reads | 1462 |  |
| a word with an @ or a Mix mark inside it | 1475, 1746 | base form; its Mix case is in part 2 |
| a dereference glued before a bracket or a colon | 1479 |  |
| a number that heads a Frame | 1488, 1783 |  |

## Part 2 — Mix only (superstructure; stays in P0; sent to fable_pc)

| Refusal (reader) | Reader lines | Note |
|---|---|---|
| a Mix mark that goes on over several lines | 165, 773 |  |
| a dash fence with a Mix mark after it | 819 |  |
| a Mix mark that begins a line | 825 |  |
| a Mix comment mark | 1018 |  |
| text after a Mix mark that begins its line | 1122 |  |
| a declaration whose TYPE is a path with an @ or a Mix mark in a step | 1336 |  |
| a word with an @ or a Mix mark inside it | 1475, 1746 |  |
| a form inside a mark of a string | 1678 |  |
| a Mix mark inside a word that does not close | 1754 |  |
| a Mix mark inside a word that the reader cannot read | 1767 |  |
| a number with a Mix mark inside it that is no number whole | 1771 |  |

Rows marked «base form; its Mix case is in part 2» are base forms that the reader also refuses when a Mix mark is inside
them. The base form is in part 1; only the Mix case is in part 2.
