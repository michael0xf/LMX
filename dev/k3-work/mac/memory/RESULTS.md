# Memory of the tool's start on macOS (`measure.sh`)

Both tools in one run of the window:

| | 230 (be5e0b91d, `build/mac/g230/3/lmx`, C 73117ebe616d) | the tables of the graph (`build/texts/mc/a3/lmx`, slices 1-3 over base231, C 5215c36cb681) | difference |
| --- | ---: | ---: | ---: |
| heap while the graph is loaded, bytes | 187 493 072 (268 blocks) | 102 707 136 (263 blocks) | -84.8 MB (-45 %) |
| peak footprint, MB (three starts) | 200.6, 201.2, 200.0 | 125.6, 125.6, 125.1 | -75 MB (-37 %) |
| resident, MB | 201.6, 202.3, 201.0 | 126.6, 126.6, 126.2 | -75 MB |
| start, s | 0.92, 0.98, 0.97 | 1.02, 0.96, 0.93 | not told apart |
| blocks of 16 MB | 8 | 3 | -5 (80 MB) |
| the block of 32 784 KB (the address table) | 1 | 1 | stays |

The machine was busy (the window had held the run 21 s), so the times are noisy: 230 alone gave 0.59-0.60 s an hour earlier and
0.77-0.81 s before that.

28 December, M1, macOS 26.4.1, run through the window.

What the number is, said plainly:
- The arenas take large blocks from `malloc` (eight of 16 MB, one of 32 784 KB - the address table of names, 2^21 slots of two
  words - and smaller ones), so the count of blocks says nothing of rows. The bytes are those of the blocks held, the unused room
  in them included.
- 230 and 231 are different kernels: part of the difference may be of the 34 parts of 231. No build of a clean 231 without the
  slices was found on this Mac (only its sources, `build/texts/mc/b231/tree`), and none was made.
- speed's figures (150.2 MB live, 3.45 M allocations) are of another tree (231), on Linux, and count the bytes ASKED of the
  arenas. They are not the same measure and are not to be subtracted from this one.
- At exit everything is released (185 blocks, 31 KB by `leaks --atExit`), so the measure is taken while the graph is loaded:
  the tool with no arguments, stopped under lldb at its first write to the terminal.
