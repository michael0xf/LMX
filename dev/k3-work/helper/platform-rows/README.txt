platform-rows: one run of the folder and file methods of Platform (helper, 26 December 2026)

Program: rows.lm2 (root group Rows, method run:, returns the exit code). The calls are the wrappers of sys.lm2 (candidate):
  sys.platform\path_to_int\make_folder, \remove_folder, \remove_file, \kind_of   group path_to_int: input path :@char, return int
  sys.platform\path_to_char\full_path                                           group path_to_char: input path :@char, return @char
The candidate kernel: dev/k3-work/helper/kernel-3/kernel/platform.lm2 and sys.lm2 (not merged into lmx-dev yet).

All names are relative. The folder and the file are made in the run folder (the current folder of the run).

Checks, in this order:
  0. the leftovers of an earlier run are removed first (their results are not checked).
  1. make_folder "папка-проба": expect 0.
  2. write "папка-проба/файл-проба.txt" with c.fopen, c.fwrite (4 bytes "rows") and c.fclose: expect 0 for each.
  3. kind_of of the folder: 2 (folder). kind_of of the file: 1 (regular file).
  4. full_path of the folder and of the file: a string, not 0 (both strings are freed with sys.memory\address\free).
  5. remove_file of the file: 0.
  6. remove_folder of the folder: 0.
  7. kind_of of the folder and of the file again: 0 for both.

Exit code: 0 when every check passes. Otherwise the sum of the bits of the failed checks, each bit at most once:
  1 (1)     make_folder is not 0
  2 (2)     the file is not written: fopen 0, fwrite not 4, or fclose not 0
  4 (4)     kind_of of the folder is not 2
  8 (8)     kind_of of the file is not 1
  16 (16)   full_path of the folder or of the file is 0
  32 (32)   remove_file is not 0
  64 (64)   remove_folder is not 0
  128 (128) kind_of after the removal is not 0 for the folder or the file

Names on Windows (open point): the candidate calls the ANSI (A) functions, so the Cyrillic text is converted by the system's
code page, not read as UTF-8. The name on disk can then differ from the text in the program. Every call of one run uses the same
bytes, so the checks agree. A UTF-8 name on disk needs the W functions: the lead decides.

Open points and one blocker (the report to the lead lists them with the evidence):
  - BLOCKER: kind_of uses the C type struct stat. The translator writes it as `stat` (L1Text struct_tag lists only timespec
    and dirent), and C has no type named stat. Until "stat" is added to that list and the tool is rebuilt, the C does not compile.
  - Links: Windows does not follow a link (3); POSIX stat follows it and gives the kind of the target. full_path: POSIX realpath
    resolves links, Windows does not.
  - kind_of gives kinds 0..3 and errors as errno numbers in the same integer: errno 1 (EPERM) reads as kind 1 (a file).
  - Reparse points (cloud placeholders, application aliases) are 3 on Windows.

Run order (after the lead merges the candidate):
  1. helper, Linux (WSL): translate and build rows.lm2 with the candidate kernel. Expect exit 0 and no leftover in the run folder.
  2. Opus, Windows: a short build of the needed binary only, after step 1 gives 0 on the same version.
  3. mac-haiku, Mac: last. On the Mac the folder methods are the POSIX ones (default's).

Status of step 1 (helper, Linux, 26 December 2026; the kernel tree is base 80b4601155 with the two candidate kernel files; tool 80b460115):
  - translate: passes (the whole kernel with the candidates is translated, no diagnostics).
  - TinyCC compile of the real pipeline: REFUSED at the generated line `stat info = (stat){0};` (product lmx.c line 10756,
    `';' expected (got "info")`). The blocker is the translator's struct tag, above.
  - TRIAL ONLY, not a green: with that one line written as `struct stat info = (struct stat){0};` in a copy of the generated C,
    TinyCC compiles with 0 warnings, and the program exits 0 in a fresh run folder, which is empty afterwards.
    Control, same copy with the expected folder kind changed from 2 to 3: exit 4 (only the folder-kind bit), so the checks run.
    Scripts: trial/rows1-trial-stat.sh and trial/rows1-control-kind.sh.
  - Windows (Opus) and Mac (mac-haiku): not run.
