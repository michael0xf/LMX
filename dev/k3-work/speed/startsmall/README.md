# The start of a small program without the kernel's graph (speed, 25 December)

`run.sh` (in WSL): fold_bases by the tool that stands (main), cut by hand as helper's share 0 (`cut.py`: text = the
program's 1 680 bytes, kernel_end = 0), `steps.py` times the functions of the start; 201 starts, medians, load 12-14
(not a quiet machine).

| step | us |
| --- | ---: |
| whole process (shell loop; /bin/true beside it: 1 100-1 500) | 3 700-4 300 |
| main to exit | 2 314 |
| Stub open: the first canonical arena (the system TYPE descriptions) | 529 (496) |
| Stub load graph | 1 161 |
| - the text's file read | 51 |
| - Reader over 1 680 bytes | 908 |
| - Builder root graph | 123 |
| Stub begin | 621 |
| - binding the native rows | 578 |
| - the Thread made | 35 |
| the program | 0 |

What could go: the rows are bound for every kernel method the binary holds, though this program's graph has none of the
kernel (578 us); the Reader's 908 us for 1 680 bytes is half a microsecond a byte and is not looked into yet; the
canonical descriptions (496 us) are made at every start.
