# The tool's C by three compilers (speed, 26 December 2026)

Kernel 220 (`700447ced`), WSL, gcc 11.4.0, load about 6 (`cc/three.sh`). The C of the tool is 5.5 MB in one file.
`-Werror` of `lmx.build` is left out for gcc (`-w`). The kernel's C written by the gcc builds is byte for byte the tcc one.

| | TinyCC | gcc -O1 | gcc -O2 |
| --- | --- | --- | --- |
| compile the tool: seconds / peak memory | 0.44 / 13 MB | 32 / 322 MB | 51 / 339 MB |
| start, a small program, user s (5 runs) | 3.2-4.8 | 1.7-2.3 | 1.5-2.0 |
| translation of the kernel, user s (2 runs) | 39-46 | 20 | 16-17 |
| LM3 manifest check, runner compiled by it, user s (3 runs) | 12-13 | 3.1-3.6 | 3.2-4.2 |
| peak memory of the runs | the same within 1 MB |

A whole acceptance table was not timed with a gcc tool: its rows also compile and run their products.
