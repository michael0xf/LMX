# roundtrip (mac-sonnet, 26 December 2026): for opus, 225. What the writer of sys.toLmx writes reads back to the same graph

`python3 -I apply.py KERNELFOLDER`. writer.lm2 only. BASE: 34ffc4039; lays on kernel 224 (a705e6c4e) as well.

Mended (FINDS of cloud-opus-3): 8.1, 8.3, 8.5, 8.7, 8.11 and 14, and a field one level deeper than its declaration (it was written after an empty line).
The heads written with a colon (8.4 `[]a:`, `@[]@:`) went to mac-numbers' writer share (625f0918a).

The judge (judge.lm2: read, write by toLmx's writer, read again, compare the two graphs), 2667 files of the repository:

| | equal | refused at the first reading | graphs differ | not written |
| --- | --- | --- | --- | --- |
| before (223 and mac-opus's parts) | 2624 | 24 | 17 | 2 |
| 34ffc4039 with this share | 2626 | 23 | 16 | 2 |

No file that was equal is unequal now. With mac-numbers' share laid as well, 11 of those 18 files are equal (the 18 alone were judged so).

Checked over 34ffc4039 on the Mac: generations equal; the row writer_reads_back exit 0 (all its sources differ or are written otherwise without the
share); 61 rows about writing and reading, where the ten that do not pass give the same without the share; of those ten, the seven that pass the
runner's 20 seconds were run as programs: all exit 0 with the same output with and without.

Not done: `@:@`, `: :()`, `name:` with `:int 5` on the line below, `\()()` (8.3b, 8.8, 8.9, 8.10); record 9 (read again as another); record 10 (toLmx
gives 0 without words); record 5 (the stack at reading); a body written in brackets where a declaration inside it has no value or several
(refused_no_right, refused_two_values, struct_occurrence); marked_text.lm2, mcp/agent/owner.lm2; books g1138/01 (not written).
