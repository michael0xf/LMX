# Embedding inventory for plan item 41: one-page conclusions

Source table: `dev/k3-work/finder/EMBED-41.tsv` (rows A = author's words, B = code, C = tests and libraries, D = plan requirements). Read only: no build, no run. Files read are clean at `fc98eb9e4` (`git status` empty for them). Line numbers refer to that tree.

## What the author promised

- The book says the compact kernel "can be embedded in any program capable of calling C functions in a shared library", with a C99 gateway, a Python gateway and "an installer for the embeddable version" (`html/language.en.md:93`).
- The decision is two start modes, full or compact, with nothing between (`docs/DECISIONS.md:456-462`). The author's words there: «у нас заявлено компактное встраиваемое ядро, вот в нём как раз ничего и не нужно»; «сами вы, разумеется, собирайте в режиме компактного ядра».
- No author sentence with the words "C99 gate" or "Python gate in both modes" was found. Those phrases come from the spec and the book; the author's own words are the two-mode quotes above.

## What exists

- A C host can run the kernel in its own process today: `docs/com.mtk.map/http/network/pair/entry.c` includes the whole `lmx.c`, renames its `main` and calls it (rows B01, B05). It is an executable, not a library.
- The start object (`stub.lm2`: open, load, begin, finish, landing) is complete for an executable (B10).
- Calls from LMX to C are well covered: 191 kernel test files use `c.*` (C01).
- Recipes for Linux, macOS and Windows exist as switch rows for an executable (B27, B29, B31).
- Compact-start rules exist in code by reading: the `kernel_end` marker (B12) and a translator refusal of kernel-graph reads (B13). Neither has an acceptance row.

## What is missing

- No C-callable entry: the seed exports only `main` (B01); there is no export syntax (B02); the `external:` translator rule has no user in the tree (B03); no kernel C header (B08).
- No installer: `include_languages/src/install.lmx` is marked DRAFT and its validation says NOT_RUN (A12).
- No Python session: `installPython`, `openPython`, `closePython` are not in any tracked kernel, tool or seed file; no live `py.*` call in kernel tests (C04, C05). The Python platform notes are DRAFT (A13).
- No Java, Go or JS binding: `include_languages/jvm` and `vm` are empty; the JS folder is a documentation parser (C07–C09).
- No shared-library build flags anywhere in the kernel recipe: no `-shared`, `-fPIC`, `/LD`, `-dynamiclib`, `install_name` or `soname` (B25–B32). Only the third-party collection sets PIC (B33).

## Defects found by reading, which a library would hit

1. **Two kernels in one process fail.** The only mutable file-scope object is the thread-local key `lm_tls_key` (`seed/linux/lmx.c:3205-3207`). Every `open` creates a new key and overwrites it; no key is ever deleted (`:12468`, `:16537-16552`). A second `open` makes the first kernel's threads lose their block (B19, B20).
2. **A library cannot find its own text.** The text beside the binary is found from the running program's path: `GetModuleFileNameA(0)` on Windows, `_NSGetExecutablePath` on macOS, `/proc/self/exe` on Linux (`:16579`, `:16596`, `:16611`). For a library this gives the host's path. The seed has no `dladdr` or `GetModuleHandleEx` (B15).
3. **`main` writes per-build constants** (`platforms = 7`, `system_end = 713`, `kernel_end = 713`, `:148587-148589`). A library entry needs its own copy of these (B16).
4. **The landing point uses `setjmp` in `main`** (`:148603`). A library needs the jump target in its own entry frame (B17).
5. **Stack and signals belong to the host.** The kernel sets no signal handler, and the Windows first-Thread stack is set only for the executable (B22, B23). The pair host sets SIGPIPE itself (`pair/entry.c:27`).

## Suggested order for plan item 41 (for Opus to decide)

1. Make the TLS key per kernel instance or per process once, with deletion at the last close (fixes B19–B20).
2. Find the library's own path with `dladdr` (Linux, macOS) and `GetModuleHandleEx` (Windows), and pass it to `load` (fixes B15).
3. Write a small C entry with explicit `argc`, `argv`, constants and a landing frame (B16, B17). This is the library's API, the first item of D01.
4. Add shared-library rows to `kernel-3/recipe.lm2`, one per platform, and test TinyCC's shared output on Linux first (B25, B28). macOS and Windows rows follow.
5. Add the compact-start acceptance rows (B13, D02) and size and start-time rows (D05).

## Caveats

- Nothing was built or run. Every row is by reading or grep, and says so in its status column.
- Two statements about the macOS compiler disagree: `tools/lmx_dev/host.sh` uses TinyCC with `mac_shim.h`; the pair README says Clang (B29).
- Whether TinyCC 0.9.27 can emit a shared object on each platform is not checked (B28).
- The author's "both modes" wording for Python was not found (A08).
