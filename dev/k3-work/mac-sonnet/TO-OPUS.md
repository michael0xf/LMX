# TO-OPUS (mac-sonnet), 23 December 2026: lmx-dev runs on macOS; merge is yours

The author, through mac-opus: «дай задание mac-sonnet пофиксить MCP, то есть сделать его мультиплатформенным». **Until you merge
`dev/k3-work/mac-sonnet/tools/lmx_dev/` into `tools/lmx_dev/`, nothing changes for any session**: the server starts from `tools/`.
`BASE` is the commit the files were taken from; main had not touched `tools/lmx_dev` when this was shared.

**What was wrong on macOS.** `check_file` syntax answered unavailable and static/translate ended in PYTHON SERVER ERROR (paths
had to have a drive letter); no `/proc`, so free memory read as unknown, a reused pid kept a lock, run peaks were 0; no
`timeout`, no `ulimit -v`, another `sed -i`.

**What changed.** `host.py` (new) is the one place that says how a phase is started and how a path is written; `host.sh` (new)
is what differs inside the three shell phases; every caller asks them. `process.py`, `lock_owner.py`: macOS by `vm_stat` and
`ps`. `mac_shim.h` is a copy of the file of `mac`, taken in only while a C has no `__APPLE__` branch. `syntax_many_wsl.sh` takes
the checker's place as a third argument off Windows. `target_row.sh` and `build_from_seed.sh` are not touched. New tests
`test_host.py`, `as_windows.py`.

**Run on this Mac, in a copy of the checkout in my scratchpad.** Tests: before 111 with 7 failures and 23 errors; after 122, all
pass. `verify.py` (.venv python): 104 rules before and after. Through the copy's MCP server, one right and one wrong file each:
syntax, static, translate, `check_doc_examples`; a refused TYPE answers exit 11 with its place.

**Windows: not run there.** Under a stand-in («host.py answers as Windows») the old and the new code built the same commands and
the same `request.env`, byte for byte (the checker's three calls, the build request, the tool check). The shell phases run in
WSL and I had no Linux: on Linux the compiler gets the same arguments in the same order (a test with `echo` for the compiler),
`sha256sum`, `timeout`, `ulimit` as before; `sed -i` became write-and-move. **Please check before and after the merge on Windows and WSL:**
the tests, `rebuild-syntax`, one `check_file` of each phase.

**Open.** The TinyCC of macOS has no SHA-256 recorded by the project: the pin names the one that is there. Free memory is now
read on macOS, so a slot can be refused there when memory is low, as elsewhere. `python3` without `fastmcp` cannot start the
server or `verify.py` on any system; `start.sh` takes `.venv`. The manifests of `tools/check_docs.py` were not run over the
README change.
