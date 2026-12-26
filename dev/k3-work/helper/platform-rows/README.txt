platform-rows: the platform methods that the kernel reaches by path and name, one program per part (helper, 26 December 2026)

Candidate kernel: dev/k3-work/helper/kernel-3 (BASE there: base commit 80b4601155). Five kernel files changed, all copies of the base
with the changes listed in its BASE: kernel/platform.lm2, kernel/sys.lm2, kernel/l1_text.lm2, kernel/stub.lm2, kernel/l1_receivers.lm2.
The calls of the programs are the wrappers of sys.lm2: sys.platform\GROUP\METHOD(args), the group's inputs first, in their order.
Each program is root group Rows, method run:, and returns the exit code (0 when every check passes).

Programs:
  rows.lm2        folders and files in the run folder: make_folder, the write (path_mode.open, stream_bytes_count.write, stream_status.close),
                  kind_of of both, full_path of both, remove_file, remove_folder, kind_of of both again. All names relative.
                  Bits: 1 make_folder; 2 the file is not written (open 0, write not 4 bytes, close not 0); 4 kind of the folder is not 2;
                  8 kind of the file is not 1; 16 full_path gives 0; 32 remove_file not 0; 64 remove_folder not 0; 128 kind after the
                  removal is not 0 for the folder or the file.
  rows_space.lm2  the same checks with a Cyrillic folder and file name with a space: "папка проба" and "папка проба/файл проба.txt".
  rows_repeat.lm2 a second make_folder of a folder that exists gives EEXIST (bit 2); remove_folder of a folder that is not empty gives
                  ENOTEMPTY (bit 8); the other bits as in rows.lm2 (see the header of the file).
  rows_links.lm2  a folder link and a dangling link with sys.platform\path_link\make. On Windows it answers ENOSYS (no link is made): the program
                  prints SKIP with the reason for the link rows, and the other rows run. POSIX follows the links (symlink, stat, realpath).
  rows_args.lm2   the text the kernel takes from Windows, by hand, with no files: the split of a command line by the rules of the MS
                  C runtime (a mini-language for the command lines only: a space is _, a tab is #, a quote is ~, a backslash is ^), the environment block (its characters as they are, an entry ends at |), the lookup
                  of a name (ASCII letters without regard to case), UTF-16 to UTF-8 (Cyrillic, a pair of surrogates, a lone surrogate,
                  ASCII), and the value of LMX_ROWS_NAME through sys.platform\name\environment. The run must have
                  LMX_ROWS_NAME=папка проба (UTF-8) in its environment. Bits: 1 the split; 2 the block and the lookup; 4 UTF-16 to
                  UTF-8; 8 the environment value.

Where the text comes from (Windows): the command line and the environment come as UTF-16 and are turned into UTF-8 by the kernel's own
groups (platform.lm2: utf16, wide_words, env_text, arguments and env_table; stub.lm2 at the start of the program and of its open). The
file names go through the W functions (text_wide). POSIX: argv and getenv as before (the table is not used there).

Status (26 December 2026, 14:43; the candidate as shared on main with path_link and the environment block fix; job log
/tmp/k3-coder-fast-helper-l1c/log, platform summary /tmp/helper-platform-checks/summary.tsv in WSL):
  - Generations of the candidate: fixed point (products 2 and 3 identical). Product 1 differs from product 2 by 6 lines: the tag
    stat (2 lines) and the Windows block of lm_env_vector (4 lines).
  - Named acceptance: 25 of 25 PASS (thread_leave, forms, thread, l1_graph, l1_text, l1_state, l1_emit_expr, l1_emit_stmt,
    l1_emit_decl, l1_emit_header, l1_receivers, l1_emit_fn, l1_platform, l1_unit, l1_two_routes, struct_occurrence, thread_methods,
    platform_file, thread_stack, platforms_same, platforms_operation, platforms_asked, platform_names, thread_names, thread_graph).
    The table has no stub* rows.
  - Linux (the tool of those generations, the candidate kernel): rows, rows_space, rows_repeat, rows_links and rows_args exit 0 and
    print nothing; the run folder is empty after each. rows_links printed no SKIP, so the system made both links. rows_args, with
    LMX_ROWS_NAME = папка проба, passes all four bits.
  - Windows, compile only (no run): the five programs compile for win32 with 0 warnings and each produces an .exe. The run on
    Windows is Opus's.
  - Earlier red rows, both fixed: rows_args step 4 (the mini mapping of _ was applied to the environment block); rows_links refused
    by the translator (make_link had its inputs inside its body; now the group path_link with group-level inputs).
  - Mac (mac-haiku): not run; on the Mac the folder methods are the POSIX ones (default's).

Run order (after the lead merges the candidate):
  1. helper, Linux (WSL): done, 26 December 2026: 5 of 5 exit 0 with the candidate kernel, no leftover in the run folder.
  2. helper, Windows: done as a compile of the five programs (win32, no run), 26 December 2026.
  3. Opus, Windows: the run of the binaries on Windows (not done here).
  4. mac-haiku, Mac: last.
