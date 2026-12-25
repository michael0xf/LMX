# What a translation is doing (speed, 25 December; tool of 211, in204c; activity.py, run.sh)

Samples by the innermost frame that names an activity; seconds are the share of a quiet translation of about 23 s.

| doing | share | s | largest in it (share of all) |
| --- | ---: | ---: | --- |
| walking the code (Walk and Unit not named below) | 36.9 % | 8.5 | `Graph cell_asked fill`, what kind a cell is, 8.8 %: asked by Printer field 5.0, through_to_int pointer 1.8 |
| typing an expression | 16.8 % | 3.9 | a system TYPE's description looked up by its spelling, `Types bytes_description get`, 4.4 % |
| writing text and C | 15.6 % | 3.6 | `Writer` 2.3 %; words compared as text, `L1Text words` 2.9 % |
| finding a name | 12.8 % | 2.9 | `name_to_ref` inline and aliased 2.5 %; the scope index 1.0 % |
| reading a text (sources, lmx.lmx, L1) | 9.8 % | 2.3 | the Reader's scan |
| building a graph | 3.7 % | 0.9 | `Builder root from_graph` 2.4 % |
| admitting a value | 1.5 % | 0.3 | `Admission number` under L1Graph cell_name 0.9 % |

**Can 10 s be had by mends of 3 %?** No, by this table: the four largest single askers (kind 8.8, TYPE by spelling 4.4,
words as text 2.9, name_to_ref 2.5) are about 19 %, 4 s. The rest is spread thin over the walk. A larger step wants one
question asked once and kept (the kind, the TYPE, the name of a cell), or fewer visits of a cell.
