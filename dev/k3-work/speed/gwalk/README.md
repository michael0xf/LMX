# What the garbage between records cost (28 December; `run.sh`, `walk.c`)

One plain visit of every Structure and field of the graph as loaded (383-389 thousand Structures, ~795 thousand fields), against the SAME visit of a compact copy of the same cells laid one after another (25 MB). Same instructions; 10 repeats; perf counters in the process (LLC misses are not given by the WSL kernel); load 13.

| per walk, as loaded / compact | cycles, M | L1 data misses, M |
| --- | --- | --- |
| j231b (name rows and fillers between the records) | 37.6 / 14.9 (**2.5×**) | 1.54 / 0.45 (3.4×) |
| jg1 (names in the table, fillers gone) | 28.6 / 17.1 (1.7×) | 0.59 / 0.46 |
| tg2 (graph2x) | 30.5 / 16.2 (1.9×) | 0.59 / 0.46 |

The author was right: the walk of j231b's graph was 2.5 times slower than the same graph laid compactly. jg1 already brings the L1 misses near the compact copy; the cycles still left (×1.7) are misses further out, not counted here.
