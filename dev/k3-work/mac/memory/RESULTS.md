# Memory of the tool's start on macOS (`measure.sh`)

| tool | heap while the graph is loaded | peak footprint | resident | start, s (three) |
| --- | --- | ---: | ---: | --- |
| 230 (be5e0b91d, `build/mac/g230/3/lmx`, sha256 960a9a7412da) | 187 493 072 bytes (187.5 MB) in 268 blocks | 200.0 MB (at the stop 191.4M) | 201.0 MB | 0.59, 0.60, 0.60 (first round 0.77, 0.81, 0.77) |

28 December, M1, macOS 26.4.1, run through the window.

What the number is, said plainly:
- The arenas take large blocks from `malloc` (eight of 16 MB, one of 32 784 KB - the address table of names, 2^21 slots of two
  words - and smaller ones), so the count of blocks says nothing of rows. The bytes are those of the blocks held, the unused room
  in them included.
- speed's figures (150.2 MB live, 3.45 M allocations) are of another tree (231), on Linux, and count the bytes ASKED of the
  arenas. They are not the same measure and are not to be subtracted from this one.
- At exit everything is released (185 blocks, 31 KB by `leaks --atExit`), so the measure is taken while the graph is loaded:
  the tool with no arguments, stopped under lldb at its first write to the terminal.
