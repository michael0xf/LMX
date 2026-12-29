# Share scripts: catalogue of steps, words, exit codes and situations

Written by helper (Haiku 5.5), 26 December 2026, for the owner. Read only in the shared checkout; the trials ran in WSL Ubuntu (dash, git 2.34.1) in scratch folders under `/tmp/share-trial-helper/`, each with its own bare remote. Nothing was committed, pushed, reset, stashed or rebased in the checkout.

## 0. Sources

Read at checkout HEAD `d524fe889f`. All four files last changed in commit `9b92a73bf6`.

| file | lines | blob id at HEAD |
| --- | --- | --- |
| `tools/k3_share.sh` | 42 | `7eeeda1d7ce1eec3825b12358c95b89484e6e1dc` |
| `tools/k3_share_paths.sh` | 76 | `4a739d570d1d554eaad97fd9761ce68dd5cf9118` |
| `tools/k3_take.sh` | 38 | `020cb922b02f7366e54d8cd57c38a1f2dbcc1bbd` |
| `tools/docs_spec_manifest.py` | 26 | `af73a3fb5ff8c177588ba2030c121c559ad611eb` |

Rules read: `AGENT_RULES.md` section `agent-folders` and `sync-main-only`, and the sync and sharing text of `AGENTS.md`. `tools/k3_tests/test_k3_share.sh` was read as the team's own trial pattern. `tools/k3_take.sh` was read only as the reference for the lock and the take.

## 1. Conventions used below

- **Stream.** "stdout" means text written by `echo` or `printf` (or `sed`, for the clash list). "stderr" means text written by git or by the shell. The scripts write no text of their own to stderr. `git push` runs with `2>/dev/null`, so a refused push prints nothing. `git fetch -q` keeps its stderr.
- **Git wrappers.** `g` runs git as `git -c gc.auto=0 -c maintenance.auto=false -c core.safecrlf=false -c core.quotePath=false`, so non-ASCII names are printed raw, not in octal quotes. `i` runs git with `GIT_INDEX_FILE` set to the share's temporary index `$T` and `-c gc.auto=0 -c core.safecrlf=false`.
- **Temporary files.** `$T` is `.git/k3-share.<pid>` (the temporary index). The share adds `$T.theirs`, `$T.clash` (folder script) or `$T.adds`, `$T.dels`, `$T.clash` (paths script). The take adds `$T.changed`, `$T.take`, `$T.out`. The EXIT trap removes `$T` and `$T.*`.
- **Blob comparisons.** `norm` is `git hash-object --path=F F`, the blob git would store (with `text=auto`, CRLF becomes LF). `raw` is `git hash-object --no-filters F`, the bytes on disk. A missing path gives `absent`. A symbolic link or an existing non-file (a directory) gives `other`.
- **Author of the commit.** Folder share: author and committer name are the AGENT (`-c user.name="$A"`), e-mail from the checkout's config. Paths share: name is `K3_WHO`, else the checkout's `user.name`, e-mail from config.
- **Commit message.** Folder share: `printf '%s\n' "[AGENT] MESSAGE"`, so the subject is `[AGENT] ` followed by the argument, and a newline is added. Paths share: the message file verbatim (`commit-tree -F`), with no prefix and no cleaning. CR bytes and a blank first line are kept.
- **What the folder share takes.** Every file under `dev/k3-work/AGENT/` on disk: new, changed and deleted files, in subfolders too.
- **What the paths share takes.** Only the named paths. A file that is new or changed in a subfolder is not taken unless it is named. A named directory is taken recursively (`add -A` on the directory).

## 2. tools/k3_share.sh: `sh tools/k3_share.sh AGENT "message"`

Reads: the two arguments, the checkout, `dev/k3-work/AGENT/` on disk, `origin/main` after the fetch, and `tools/k3_take.sh`. It reads no message file.

- **S1** (line 8). `set -u`.
- **S2** (line 9). `A=$1`, `M=$2` (empty when missing), `D=dev/k3-work/$A`. AGENT is not checked. It is used as a path (`D`) and as the author name, so `testa/sub` is accepted as a folder.
- **S3** (line 10). Usage. Both A and M must be non-empty. Otherwise: stdout `usage: tools/k3_share.sh AGENT "message"`, exit 2. A message of spaces passes.
- **S4** (line 11). `cd "$(git rev-parse --show-toplevel)" || exit 2`. Outside a checkout git writes `fatal: not a git repository ...` to stderr, and in dash the `cd ""` that follows does not fail: the script goes on in the current directory (trial 32F then prints `no folder dev/k3-work/testa`, exit 2; section 9, F7).
- **S5** (line 12). `[ -d "$D" ]`, relative to the top of the checkout. Otherwise: stdout `no folder dev/k3-work/AGENT`, exit 2. Nothing is locked.
- **S6** (line 13). `. tools/k3_take.sh`. The intended failure text is stdout `no tools/k3_take.sh`, exit 2. In dash the shell itself ends first: stderr `tools/k3_share.sh: 13: .: cannot open tools/k3_take.sh: No such file`, exit 2, and the intended stdout text is never printed (trial 25F; section 9, F5).
- **S7** (line 14). `G=$(git rev-parse --git-dir)` (`.git`), `L=.git/k3-share.lock`, `n=0`.
- **S8** (line 15). Lock: `until mkdir "$L"`. Each failure sleeps 1 s. After 60 failures: stdout `STOP: .git/k3-share.lock is held; remove it if nobody runs this`, exit 3. Nothing is removed, because the trap is not set yet.
- **S9** (line 16). `T=.git/k3-share.$$`. EXIT trap: `rm -f "$T" "$T".*` and `rmdir .git/k3-share.lock 2>/dev/null`. From here on, every exit releases the lock.
- **S10** (line 17). HUP exits 129, INT exits 130, TERM exits 143. Each runs the EXIT trap.
- **S11** (line 18). Loop `for n in 1 2 3 4 5`, at most five attempts:
  - **S11.1** (line 19). `g fetch -q origin main`. Failure: exit 4, git's stderr only.
  - **S11.2** (line 20). `O=$(git rev-parse origin/main)`.
  - **S11.3** (line 21). `git merge-base --is-ancestor HEAD $O`. Failure: stdout `STOP: the shared checkout has a commit that is not on main: <git log --oneline -1>`, exit 5.
  - **S11.4** (line 22). `i read-tree "$O"` (temporary index = main's tree), then `i add -A -- "$D"` (the folder as it is on disk). Failure: exit 6.
  - **S11.5** (line 25). `g diff --no-renames --name-only HEAD "$O" -- "$D" > $T.theirs`: files of the folder that main changed since HEAD. `$T.clash` is emptied.
  - **S11.6** (lines 26 to 32). For each file `f` in `$T.theirs`: `W` is the `hash-object --path` of `f`, or empty when there is no regular file. If `W` equals main's blob for `f` (empty if absent), nothing is done. Else if `W` equals HEAD's blob for `f` (empty if absent in HEAD), the temporary index takes main's version: `g ls-tree "$O" -- "$f" | i update-index --index-info` when main has `f`, else `i update-index --force-remove -- "$f"`. Else `f` goes to `$T.clash`.
  - **S11.7** (line 33). If `$T.clash` is not empty: stdout `STOP: changed here AND on main, nothing is pushed; merge these first:`, then one line `  <path>` per file (two spaces), exit 8.
  - **S11.8** (line 34). `X=$(i write-tree)`. Failure: exit 6.
  - **S11.9** (line 35). If `X` equals `git rev-parse "$O^{tree}"`: stdout `nothing new in dev/k3-work/AGENT`, `C=$O`, leave the loop. No commit, no push.
  - **S11.10** (line 36). `K=$(printf '%s\n' "[$A] $M" | g -c user.name="$A" commit-tree "$X" -p "$O")`. Failure: exit 6.
  - **S11.11** (line 37). `g push -q origin "$K:refs/heads/main" 2>/dev/null`. Accepted: `C=$K`, `g fetch -q origin main`, leave the loop. Refused: `sleep 1`, next attempt from S11.1. Nothing is printed.
- **S12** (line 40). If `C` is still empty after five refusals: stdout `STOP: main moved five times, nothing is pushed`, exit 7. The words say "moved" even when the refusal had another cause (trial 16F).
- **S13** (line 41). `k3_take "$(git rev-parse HEAD)" "$C" || exit 9`. The take is section 4. A failure here comes after the push: exit 9 while main already has the commit.
- **S14** (line 42). stdout `ON MAIN <short C>`, exit 0. The take's `left as it is` lines (if any) come before it. ON MAIN is printed even when the take left files.

## 3. tools/k3_share_paths.sh: `sh tools/k3_share_paths.sh MESSAGE-FILE PATH...`

Reads: the message file (its bytes, through `commit-tree -F`), the named paths on disk, the checkout, `origin/main`, `tools/k3_take.sh`, and the manifest only when a named path is under `docs/spec`.

- **P1** (line 14). `set -u`.
- **P2** (line 15). Usage. At least two arguments are needed, and the first must be a regular file (`-f`, symbolic links followed). Otherwise: stdout `usage: tools/k3_share_paths.sh MESSAGE-FILE PATH... (-PATH: a wanted deletion)`, exit 2. This covers: no paths, no arguments, a missing message file, and a message file that is a directory. An empty file passes.
- **P3** (line 16). `M` is the absolute path of the message file, made before the `cd`, so a relative name works from the caller's directory. Then `shift`.
- **P4** (line 17). `cd "$(git rev-parse --show-toplevel)" || exit 2`. Outside a checkout this behaves as S4: the `cd ""` succeeds in dash, the script goes on in the current directory and stops at P5 (trial 32P; section 9, F7).
- **P5** (line 18). `. tools/k3_take.sh`. Same as S6; in dash the stderr line is `tools/k3_share_paths.sh: 18: .: cannot open tools/k3_take.sh: No such file` (trial 25P).
- **P6** (lines 19 to 23). Each argument is checked before anything else. An argument that starts with `-` and has at least one more character is a deletion and is not checked here. Every other argument must exist relative to the top of the checkout (`-e` or `-L`). Each missing one prints stdout `REFUSED, nothing is done: <p> is not on disk (give -<p> to commit its deletion)`, one line per missing path, all of them. Exit 2. No lock, fetch or write has happened.
- **P7** (lines 24 to 27). Lock: as S8 to S10, with the same STOP text and exit 3, the same EXIT trap, and the same HUP, INT, TERM codes.
- **P8** (line 28). `H=$(git rev-parse HEAD)`. This is the HEAD the take uses at the end (P13).
- **P9** (lines 29 to 32). Arguments are split. `-P` goes to `$T.dels` as `P`. Anything else goes to `$T.adds` exactly as typed.
- **P10** (lines 33 to 42). Function `k3_spec_check`, called at P11.7. Steps Q1 to Q4 are in section 5.
- **P11** (line 43). Loop `for n in 1 2 3 4 5`, at most five attempts:
  - **P11.1** (lines 44 to 46). Fetch: failure exit 4. `O=$(git rev-parse origin/main)`. Ancestor check: failure stdout `STOP: the shared checkout has a commit that is not on main: <git log --oneline -1>`, exit 5.
  - **P11.2** (lines 47 to 49). `$T.clash` is emptied. `i read-tree "$O"` is tried up to four times. Each failure prints stdout `index try <r> failed` and sleeps 2 s. After four failures: exit 6, no further text.
  - **P11.3** (lines 50 to 57). For each added path `p`: `h` is `g rev-parse -q --verify "$H:$p"` (or `absent`), and `m` is the same against `"$O:$p"`. The path is looked up exactly as typed, with errors silenced. If `m` equals `h`: `i --literal-pathspecs add -A -- "$p"` (the disk state of `p` is staged; failure exit 6). Else if `norm(p)` equals `m`: nothing. Else if `raw(p)` equals `h`: nothing, because the take will bring main's version. Else: `p` goes to `$T.clash`.
  - **P11.4** (lines 58 to 65). For each deletion `p`: `h` and `m` as above. If both are `absent`: stdout `REFUSED, nothing is done: -<p> is not on main, nothing to delete`, exit 2. This happens after the fetch and the lock, and nothing is pushed. Else if `m` is `absent`: nothing. Else if `m` equals `h`: `i update-index --force-remove -- "$p"` (failure exit 6). Else: `p` goes to `$T.clash`.
  - **P11.5** (line 66). If `$T.clash` is not empty: stdout `STOP: changed here AND on main, nothing is pushed; merge these first:` and `  <path>` lines, exit 8.
  - **P11.6** (lines 67 and 68). `X=$(i write-tree)` (failure exit 6). If `X` equals `git rev-parse "$O^{tree}"`: stdout `nothing new in the named paths`, `C=$O`, leave the loop. No manifest check on this path.
  - **P11.7** (line 69). `k3_spec_check || exit 7`.
  - **P11.8** (line 70). `K=$(g -c user.name="${K3_WHO:-$(git config user.name)}" commit-tree "$X" -p "$O" -F "$M")`. Failure exit 6. `git config user.name` is run only when K3_WHO is unset or empty.
  - **P11.9** (line 71). Push as S11.11: `g push -q origin "$K:refs/heads/main" 2>/dev/null`. Accepted: `C=$K`, fetch, leave the loop. Refused: `sleep 1`, next attempt. Nothing is printed.
- **P12** (line 74). If `C` is still empty: stdout `STOP: main moved five times, nothing is pushed`, exit 7.
- **P13** (line 75). `k3_take "$H" "$C" || exit 9`.
- **P14** (line 76). stdout `ON MAIN <short C>`, exit 0.

**Manifest check `k3_spec_check`** (lines 34 to 42, called at P11.7):

- **Q1** (line 35). `grep -Eq '^docs/spec(/|$)' "$T.adds" "$T.dels" || return 0`. The check runs only when a named path starts exactly with `docs/spec/`, or equals `docs/spec`. The spellings `./docs/spec/...`, absolute paths and `dev/../docs/spec/...` do not match.
- **Q2** (lines 36 and 37). Python: `K3_PYTHON` if it is set and not empty (used as it is, not tested). Else `.venv/lmx-dev/Scripts/python.exe` if executable. Else `.venv/lmx-dev/bin/python` if executable.
- **Q3** (line 38). Else `python3` from PATH.
- **Q4** (lines 39 to 41). `"$k3_py" -I tools/docs_spec_manifest.py "$(pwd)" && return 0`. The manifest is checked, never fixed. Otherwise the Python's own stdout line is printed (section 5), then stdout `STOP: the manifest of docs/spec is stale; run: <py> -I tools/docs_spec_manifest.py <top> fix, then name the manifest too; nothing is pushed`. The function returns 1, and P11.7 exits 7. The same text is printed when the Python cannot be started at all (trial 24c).

## 4. tools/k3_take.sh: sourced, defines `g`, `i`, `k3_here`, `k3_take`

`k3_here PATH MODE` prints `other` for a symbolic link or an existing non-file, `absent` for a missing path, and otherwise the blob id: `norm` as in section 1, or `raw`.

`k3_take OLD NEW` (called as `k3_take HEAD C`). The checkout moves from OLD to NEW and takes what main changed, but only where the disk still holds OLD's version byte for byte, or holds nothing where OLD had nothing.

- **T1** (line 23). `g diff --no-renames --name-only OLD NEW > $T.changed`. `$T.take` is emptied.
- **T2** (lines 24 to 31). For each name `f` in `$T.changed`, judged before anything is written:
  - a name that starts with `"` (git quoted it: a control character, a double quote or a backslash) prints stdout `left as it is, git quotes its name (control character): <f>`, and the next name follows;
  - `o` is the blob of `OLD:f` or `absent`; `c` is the blob of `NEW:f` or `absent`;
  - if `norm(f)` equals `c`: nothing (the disk already has NEW's version, or neither side has the file);
  - else if `raw(f)` equals `o`: `f` goes to `$T.take`;
  - else: stdout `left as it is, changed or missing here: <f>`.
- **T3** (line 32). `g reset -q --mixed NEW`. HEAD moves to NEW, and the shared index is reset to NEW's tree, so anything staged in it is dropped. The working tree is not touched. Failure: return 1, and the caller exits 9.
- **T4** (lines 33 to 35). For each `f` in `$T.take`: if NEW has `f`, it goes to `$T.out`; otherwise `rm -f -- "$f"`.
- **T5** (line 36). If `$T.out` is not empty: `g checkout-index -q -f -u --stdin < $T.out` writes NEW's versions from the reset index. Failure: stdout `could not write some files of main, see above`. Git's reason is on stderr.
- **T6** (line 37). `return 0`.

## 5. Programs the scripts start

**git.** The subcommands, as each script uses them, are listed in the steps above. In short: `rev-parse` (`--show-toplevel`, `--git-dir`, `-q --verify`, `origin/main`, `HEAD`, `--short`, `O^{tree}`); `fetch -q origin main`; `merge-base --is-ancestor`; `log --oneline -1` (only on the exit 5 text); `read-tree`; `add -A -- PATH` (with `--literal-pathspecs` in the paths script); `diff --no-renames --name-only`; `hash-object --path=F` and `--no-filters`; `cat-file -e`; `ls-tree`; `update-index --index-info` and `--force-remove`; `write-tree`; `commit-tree -p` (with `-F FILE` in the paths script); `push -q origin K:refs/heads/main`; `reset -q --mixed`; `checkout-index -q -f -u --stdin`; `config user.name` (paths script, only when K3_WHO is unset).

**Other programs.** `mkdir`, `rmdir`, `rm -f`, `sleep`, `sed` (clash list), `grep -Eq`, `env` (inside `i`), `printf`, `echo`, `cd`, `pwd`, `dirname`, `basename`, `test`, `trap`.

**Python: `tools/docs_spec_manifest.py`.** Started only from Q4, and only when a named path is under `docs/spec`. It runs as `"$k3_py" -I tools/docs_spec_manifest.py "$(pwd)"`:

- It reads `<top>/docs/spec/ARCHIVE_MANIFEST.json` as UTF-8 JSON, takes each entry of `files`, and compares the file `docs/spec/<path>` with the entry's size (`bytes`, or `size`) and `sha256`. A missing file counts as stale with the word `MISSING`.
- It always prints one stdout line, `spec manifest stale: <N> [<paths>]`. With nothing stale this is `spec manifest stale: 0 []`, so every docs/spec share prints it.
- Exit 1 when any entry is stale or missing; exit 0 otherwise.
- A second argument `fix` rewrites the stale entries. The shares never pass it, so the shares never write the manifest.
- The real manifest has 2362 entries, all keyed by `bytes`, in a file of 457,670 bytes. A docs/spec share therefore hashes every listed file, not only the named ones.

**Which Python runs.** Q2 and Q3: `K3_PYTHON`, then the checkout's venv Scripts path, then its venv bin path, then `python3`.

**On Windows** (by reading, not run: the Windows trials are not allowed in this task):

- The checkout has `.venv/lmx-dev/Scripts/python.exe`, which is executable, so Q2 selects it.
- Git Bash's `python3` is `/c/OSGeo4W/bin/python3`, Python 3.9.5 (checked with `command -v python3` and `python3 --version`). It runs only when the venv is missing.
- The root argument is `$(pwd)`, which Git Bash shows as `/c/Nyasha_Planet/LMX`. Git Bash converts such an argument into a Windows path for a native Python.

**On Linux** (WSL, trialled): the checkout has no `.venv/lmx-dev/bin/python`, so Q3 selects `python3`. In WSL that is `/usr/bin/python3`, Python 3.10.12. A fresh trial clone has no `.venv`, so it also uses `python3`.

## 6. Lock and leftovers

- **Taken** after the argument checks (usage, folder or path existence, the take file) and before the fetch.
- **Mechanism.** `mkdir .git/k3-share.lock`, which is atomic. Waiting: up to 60 retries, one second apart, so about a minute, then STOP 3. There is no timeout break, and nothing says who holds the lock.
- **Released** by the EXIT trap on every exit the shell takes normally, and on HUP, INT and TERM (exit 129, 130, 143). The trap does not run when the process is killed by a signal it does not catch (for example SIGKILL), or when the machine stops. Then the lock stays, and every later run prints the STOP 3 text until someone removes `.git/k3-share.lock` (`rmdir`).
- **Nothing else runs under the lock.** The fetch, the temporary index, the push and the take all happen while it is held.
- **Leftover temp files** are not removed by later runs. Two are in the checkout's `.git` now: `k3-share.1578869` and `k3-share.1768964`. They come from an earlier run that was killed. They were not touched here.
- **Lock now.** `.git/k3-share.lock` does not exist at the time of reading.

## 7. Every word and exit code

| script | stream | exit | text (exact) |
| --- | --- | --- | --- |
| both | stdout | 0 | `ON MAIN <short commit>` |
| folder | stdout | 0 | `nothing new in dev/k3-work/AGENT`, then ON MAIN with the unchanged main commit |
| paths | stdout | 0 | `nothing new in the named paths`, then ON MAIN with the unchanged main commit |
| paths | stdout | 0 | `spec manifest stale: <N> [<paths>]` (from Python, for docs/spec paths only) |
| both | stdout | 0 | `left as it is, changed or missing here: <path>` (take, before ON MAIN) |
| both | stdout | 0 | `left as it is, git quotes its name (control character): <path>` (take, before ON MAIN) |
| folder | stdout | 2 | `usage: tools/k3_share.sh AGENT "message"` |
| folder | stdout | 2 | `no folder dev/k3-work/AGENT` |
| paths | stdout | 2 | `usage: tools/k3_share_paths.sh MESSAGE-FILE PATH... (-PATH: a wanted deletion)` |
| paths | stdout | 2 | `REFUSED, nothing is done: <p> is not on disk (give -<p> to commit its deletion)`, one line per missing path |
| paths | stdout | 2 | `REFUSED, nothing is done: -<p> is not on main, nothing to delete` |
| both | stdout | 2 | `no tools/k3_take.sh`: the intended text, never printed under dash; dash prints its own stderr line and exits 2 (section 9, F5) |
| both | stdout | 3 | `STOP: .git/k3-share.lock is held; remove it if nobody runs this` (after about 60 s) |
| both | stderr | 4 | git's message only (fetch failed) |
| both | stdout | 5 | `STOP: the shared checkout has a commit that is not on main: <short> <subject>` |
| both | stderr | 6 | git's message only (read-tree, add, write-tree or commit-tree failed); paths also prints `index try <r> failed` on stdout |
| paths | stdout | 7 | `spec manifest stale: ...` line, then `STOP: the manifest of docs/spec is stale; run: <py> -I tools/docs_spec_manifest.py <top> fix, then name the manifest too; nothing is pushed` |
| both | stdout | 7 | `STOP: main moved five times, nothing is pushed` |
| both | stdout | 8 | `STOP: changed here AND on main, nothing is pushed; merge these first:`, then `  <path>` per file |
| both | stderr | 9 | git's message for the failed reset; the push has already happened |
| both | (none) | 129, 130, 143 | HUP, INT, TERM: no text of their own |

Counts of steps for the record: `k3_share.sh` has 14 steps (S1 to S14, S11 with eleven sub-steps); `k3_share_paths.sh` has 14 steps (P1 to P14, P10 with four sub-steps Q1 to Q4, P11 with nine sub-steps); `k3_take.sh` has 6 steps (T1 to T6).

## 8. Trials: base, hooks and the 21 situations

### 8.1 Where and how the trials ran

- WSL Ubuntu on a WSL2 kernel (6.18.58.1): `sh` is dash, git 2.34.1, python3 3.10.12 (`/usr/bin/python3`). The checkout's `.venv` has no `bin/python` in WSL, so the manifest check used `python3`.
- Scratch root `/tmp/share-trial-helper/`: the drivers `drv.sh`, `drv2.sh`, `drv3.sh`, `drv4.sh`, `drv5.sh` (all written by helper, read by no one else), the results `result*.txt` and the suite logs. Nothing of it is in the checkout or in git.
- Every run used a new bare remote. The scripts were copied read-only from `C:\Nyasha_Planet\LMX\tools`. No run touched the shared checkout's remote or index.
- Every run went through the WSL room (`tools/lmx_dev/room_wsl.sh`, which runs `room_wsl_q.sh`), as the team rules require. The 60 result blocks of the main run, and the extra blocks of the four smaller drivers, are the observations quoted below. A block is `=== <label>: exit <rc>` followed by stdout, stderr and the state of main and of the checkout.
- Windows (Git Bash) runs were not made. Every Windows statement in this catalogue is by reading and is marked as such.

### 8.2 Fresh base T0 (exact commands)

Each row of SITUATIONS.tsv runs in two fresh bases, once for the folder script (F) and once for the paths script (P). `d` is the run's directory, `$W/<id>-<F|P>`, and `SRC` is the checkout's `tools` folder.

```
rm -rf "$d" && mkdir -p "$d"
git init -q --bare -b main "$d/remote.git"
git clone -q "$d/remote.git" "$d/a" 2>/dev/null          # the checkout that shares (agent testa)
cd "$d/a"
git symbolic-ref HEAD refs/heads/main
git config user.name tester-a && git config user.email a@test.invalid
mkdir -p tools dev/k3-work/testa "дела"
for f in k3_share.sh k3_take.sh k3_share_paths.sh docs_spec_manifest.py; do cp "$SRC/$f" tools/; done
printf '* text=auto eol=lf\n' > .gitattributes
printf 'keep one\n' > keep.txt; printf 'change one\n' > change.txt; printf 'gone one\n' > gone.txt
printf 'own\n' > dev/k3-work/testa/own.txt
printf 'note one\n' > "dev/k3-work/testa/заметка.txt"
printf 'old one\n' > "дела/старый файл.txt"; printf 'extra one\n' > "дела/лишний файл.txt"
git add -A && git commit -q -m base && git push -q origin main
git clone -q "$d/remote.git" "$d/b" 2>/dev/null          # another agent
git -C "$d/b" config user.name tester-b && git -C "$d/b" config user.email b@test.invalid
```

A paths run writes its message file `$d/msg.txt` first. Every command in SITUATIONS.tsv is run from `$d/a`.

### 8.3 Hooks (exact text, written by the driver into `$d/remote.git/hooks/pre-receive`)

(a) Refusing hook (rows 16F and 16P, the variant): every push is refused, main does not move.

```
#!/bin/sh
echo "test hook: push refused" >&2
exit 1
```

(b) Moving hook (rows 04F and 04P): the first call moves main to `$B1`, the commit `b: change.txt` of agent b (pushed to `refs/heads/side` beforehand), and refuses; later calls accept.

```
#!/bin/sh
env | grep '^GIT_' > "$d/hook.env"
if [ ! -e "$d/moved.flag" ]; then
  : > "$d/moved.flag"
  env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "$B1" 2> "$d/hook.err" || { echo "hook: update-ref failed, see hook.err" >&2; exit 1; }
  echo "test hook: main moved to $B1 during this push; the push is refused" >&2
  exit 1
fi
exit 0
```

(c) Chain hook (rows 33F, 33P, and the situation "not fast-forward, five times"): agent b first makes five commits on base (`chain1.txt` to `chain5.txt`) and pushes the last to `refs/heads/side`; their ids are written to `$d/chain.txt`; `$d/counter` holds `0`. On its n-th call the hook moves main to the n-th commit and refuses, so every push of the share is based on a main that has moved.

```
#!/bin/sh
n=$(cat "$d/counter"); n=$((n+1)); echo $n > "$d/counter"
B=$(sed -n "${n}p" "$d/chain.txt")
env -u GIT_QUARANTINE_PATH -u GIT_OBJECT_DIRECTORY -u GIT_ALTERNATE_OBJECT_DIRECTORIES git --git-dir="$d/remote.git" update-ref refs/heads/main "$B" 2>> "$d/hook.err" || exit 1
echo "test hook: push $n refused, main moved to $B" >&2
exit 1
```

Why the `env -u` line: the first version of hook (b) had no `env -u`. Its `update-ref` did not move main (main stayed at base, the push was refused, the retry built on base). `hook.env` shows that during a push git sets `GIT_QUARANTINE_PATH` and `GIT_OBJECT_DIRECTORY` (the quarantine of incoming objects). The likely cause is that the hook's `update-ref` cannot see the object of `$B1` while those variables point at the quarantine; the run did not print git's message, because the hook exited with `|| exit 1`. The cause is inferred from the environment, not proven separately. Rows 04F and 04P use the fixed text above, and show the move.

### 8.4 The 21 situations (full setup and expected words: SITUATIONS.tsv)

Columns: id, situation, the trial labels that observed it, and the outcome in one line. The full setup and both expected texts for every row are in `SITUATIONS.tsv`.

| id | situation | folder trial | paths trial | outcome observed |
| --- | --- | --- | --- | --- |
| S01 | nothing changed | 01F | 01P | exit 0, `nothing new ...`, ON MAIN of the unchanged main |
| S02 | a file deleted | 02F | 02P1, 02P2 | folder commits the deletion; paths refuses without the minus (exit 2), commits with it |
| S03 | two sharers at once | 03F | 03P | both exit 0; the second waits for the lock silently; two commits; order depends on who takes the lock first |
| S04 | main moved meanwhile | 04F | 04P | retry on the moved main; both exit 0; change.txt "change two" on main and on disk |
| S05 | the lock held | 05F | 05P | exit 3 after about a minute; the lock is kept |
| S06 | a wrong path | 06F (wrong AGENT) | 06P | exit 2 before any lock; REFUSED line for a path not on disk |
| S07 | a Cyrillic name | 07F | 07P | both exit 0; the name is printed raw on main |
| S08 | a message with an empty line first | 08F | 08P | both exit 0; folder subject `[testa] WIP text`, paths subject `WIP text` |
| S09 | a path outside the checkout | n/a | 09P | exit 6 with git's `is outside repository` fatal line; no commit |
| S10 | a file in a subfolder | 10F | 10P1, 10P2 | folder takes it; paths does not take it unless named, and says nothing |
| S11 | the same path twice | 11F | 11P | repeat share: `nothing new`, same main commit; duplicate path harmless |
| S12 | no paths / no message | 12F | 12P | exit 2 with the usage line |
| S13 | an empty message | 13F | 13P | folder usage exit 2; paths commits with an empty message |
| S14 | a missing message file | 14F (the text is the message) | 14P | folder commits `[testa] nosuch.txt`; paths exit 2 with the usage line for a missing file and a directory |
| S15 | a stale lock | 15F | 15P | exit 3 until removed by hand; then exit 0; leftover temp files stay |
| S16 | push rejected as not fast-forward, five times | 33F | 33P (variant 16F, 16P) | exit 7; the words are true when main moved; variant (refusing hook) gives the same words with main unchanged |
| S17 | a directory as a path | 17Fclash (folder never takes a directory) | 17P, 17Pclash | paths takes the directory recursively; a clash lists the directory, not its files |
| S18 | CRLF in the message | 18F | 18P | both keep the CR bytes (one CR in 18F, two in 18P) |
| S19 | quotes in the message | 19F, 19Funq | 19P, 19Punq | folder keeps quotes but drops unquoted words silently; paths refuses text given as an argument (usage) |
| S20 | a binary file | 20F | 20P | both exit 0; byte-equal on main |
| S21 | a path with spaces | 21F | 21P, 21Punq | quoted works; unquoted splits into two paths, two REFUSED lines, exit 2 |

Rows that behave the same in both scripts: S07, S15, S16, S18 (CR kept by both), S20, and S21 quoted. The others differ, as the brief asks. S09 has no folder row, and the folder rows of S06, S11, S12, S14 and S17 are their analogues, because the folder script takes no path.

## 9. Findings

Each finding says whether it was observed in a trial or only read from the script.

**F1. The paths script can revert another agent's change on main, with exit 0 (observed, trial 22P).** The check "main changed this path" uses `git rev-parse -q --verify "$H:$p"` and `"$O:$p"` (P11.3). Those lookups need the canonical tree spelling (relative, with forward slashes, no `..`, no leading `/`). For `/tmp/.../a/change.txt` (absolute) and for `dev/../change.txt`, both lookups fail, both `h` and `m` become `absent`, so `m` equals `h` and the disk copy is added. The disk copy is the base version (the agent had not edited the file), so the commit puts `change one` back on main. Result: `2adb0cc` and `30e3018` are on top of tester-b's `b: change.txt`, but main's `change.txt` is `change one` again; exit 0; ON MAIN. The spelling `./change.txt` works (trial 22P-dot): it gives `nothing new in the named paths`, and the take brings `change two` to disk. Not trialled on Windows: a path with backslashes or a drive letter probably takes the same route (by reading). A fix for the owner to decide: normalise each named path to tree form before the lookup, or refuse any other spelling with REFUSED and exit 2; the same normalisation must feed the `docs/spec` test in Q1 (see F2).

**F2. The manifest check depends on the spelling (observed, trial 24d).** Q1 is a grep on the typed text. `./docs/spec/page.txt` does not match `^docs/spec(/|$)`, so the manifest is never checked. Trial 24d: the stale manifest was not committed (it stayed untracked), but `docs/spec/page.txt` was committed to main with no correct entry. By reading, `dev/../docs/spec/...` has the same gap.

**F3. A Python that cannot start is reported as a stale manifest (observed, trial 24c).** `K3_PYTHON=/nonexistent/python3`: exit 7; stdout `STOP: the manifest of docs/spec is stale; run: /nonexistent/python3 -I ...`; the real cause is only on stderr, as `tools/k3_share_paths.sh: 39: /nonexistent/python3: not found`. The same applies to a missing venv Python on Windows (by reading).

**F4. "main moved five times" is printed when nothing moved (observed, trials 16F and 16P).** With a refusing hook that does not move main, the exit is 7 and the words are the same; the STOP text is false in that case. With main really moving before every push (trials 33F and 33P) the words are true. Both print the same text.

**F5. A missing `tools/k3_take.sh` never shows the intended text (observed, trials 25F and 25P).** In dash, the failing `.` (line 13 of the folder script, line 18 of the paths script) ends the shell with exit 2. Stdout is empty; stderr is dash's line (`tools/k3_share.sh: 13: .: cannot open tools/k3_take.sh: No such file`). The `|| { echo "no tools/k3_take.sh"; exit 2; }` is not reached. Git Bash's `sh` is bash in POSIX mode; I expect the same exit, but this is not trialled.

**F6. A double quote in a file name gets the wrong words (observed, trial 27F).** The folder share committed `dev/k3-work/testa/q"x.txt` correctly, and then printed `left as it is, git quotes its name (control character): "dev/k3-work/testa/q\"x.txt"` before `ON MAIN`. The words are wrong: git quotes names with a double quote or a backslash too, not only control characters, and the file was not left as it is. NTFS cannot hold such names (by reading), so the case arises only for names made in WSL and pushed to main.

**F7. Outside any checkout (observed, trials 32F and 32P).** Git writes `fatal: not a git repository ...` to stderr. In dash, `cd ""` does not fail, so the scripts go on in the current directory. The folder script prints `no folder dev/k3-work/testa` (exit 2). The paths script stops at the missing `tools/k3_take.sh` (exit 2, dash's line on stderr, F5). Both exit 2; neither takes a lock.

**F8. The AGENT argument is not checked (observed, trial 28F).** `sh tools/k3_share.sh testa/sub "x28"` shares `dev/k3-work/testa/sub` (it exists): the commit is authored `testa/sub`, its subject is `[testa/sub] x28`, and it contains only `sub/s.txt`. `own.txt`, changed in the same checkout, stays uncommitted. Any value that names an existing folder is accepted, including `..` segments (by reading).

**F9. Words typed by a caller are taken silently (observed, trials 19Funq and 14F).** Unquoted words after the agent: only the first is the message (`[testa] say`); `hi there` is dropped without a word. A file name given as the folder script's message becomes the commit subject (`[testa] nosuch.txt`); no file is read.

**F10. Identity: the folder commit and the paths commit are authored differently (observed, trials 26P, 26F, 29P, 29F).** The folder share is authored by the AGENT name; the paths share by `K3_WHO`, else the checkout's `user.name`. Without a `user.name`, the paths share fails with exit 6 and git's identity text on stderr (`fatal: empty ident name ... not allowed`); the folder share does not need it and succeeds. Without a `user.email`, neither script fails: git fills in an automatic address, so a missing e-mail is not an error here (my pre-trial expectation of exit 6 was wrong).

**F11. "left as it is" lines do not change the exit code (observed, trial 23P).** A file changed here and on main but not named: exit 0, stdout `left as it is, changed or missing here: change.txt`, then `ON MAIN`. The local change stays, the commit is made. A caller that looks only at the exit code misses the file.

**F12. The clash scope differs between the scripts (observed, trials 17Fclash, 17Pclash, 23P).** The folder script stops (exit 8, nothing pushed) for any file of its folder changed here and on main. The paths script stops only for the named paths; an unnamed file changed both ways is left with the F11 line and exit 0.

**F13. A refused push prints nothing (observed, trials 16F, 33F).** `git push` runs with `2>/dev/null`. The only visible sign is the retry, and in the end the STOP text (F4).

**F14. Leftover temp files are never cleaned (observed, trials 15F and 15P).** After a killed run, `k3-share.<pid>` files remain and later runs ignore them. Two such leftovers are in the checkout's `.git` now (`k3-share.1578869`, `k3-share.1768964`); they were not touched.

**F15. Concurrent sharers are serialised by the lock (observed, trials 03F and 03P).** Both shares succeed with one commit each. The commit order is the order in which the lock was taken (in 03F testc's commit came first; in 03P testa's came first), not the order in which the runs started.

**F16. A reset failure after the push (by reading only).** Exit 9 comes after the push. Main then has the commit while the checkout's HEAD still points at the old commit. Not trialled.

**F17. The manifest check reads the whole manifest (by reading only).** Each share that names a `docs/spec` path runs the Python over all 2362 entries of the real manifest, not only the named files. Timing was not measured.

**F18. Windows (by reading only).** Not trialled: the lock by `mkdir` (atomic on NTFS), `.venv/lmx-dev/Scripts/python.exe` (present in the checkout, executable), Git Bash's `python3` (`/c/OSGeo4W/bin/python3`, Python 3.9.5, used only without the venv), the `$(pwd)` root argument (`/c/...`, converted by Git Bash for a native Python), and the dash-versus-bash behaviour of F5 and F7.

## 10. The team's own test (`tools/k3_tests/test_k3_share.sh`)

Run in WSL (dash, git 2.34.1) with the checkout's own `tools` copied into each trial clone, through the WSL room:

- folder mode: `10 passed, 0 failed (folder mode)`;
- paths mode: `15 passed, 0 failed (paths mode)`, including the docs/spec manifest case (stale: refused; after `fix`: goes).

The logs are `/tmp/share-trial-helper/suite-folder.txt` and `suite-paths.txt` (WSL scratch). The suite covers a file changed on main and here (stop, nothing pushed), a `-PATH` of a file main changed (stop, main keeps its version), the lock released on every exit, and a CRLF-only edit (kept and named). It uses canonical paths only, so it cannot show the spelling problems of F1 and F2, and it does not test a refusing or moving remote beyond the stop cases. It agrees with every row of SITUATIONS.tsv that it covers.

## 11. Trial notes

- Row 04 was first run with the hook of 8.3(b) without the `env -u` line. Main did not move. The run was repeated with the fixed hook; only the repeated runs are used in the table.
- One of my check commands ran the paths script (trial 29mail) with its working directory in the real checkout rather than in a trial clone. The script stopped at the path check (REFUSED, exit 2) before any lock, fetch or write. I then checked the checkout: no lock, its `.git` holds the same two leftover temp files as before, and nothing of mine was committed, pushed or written there. The check was repeated in a trial clone (29P, 29F).
- Nothing was committed, pushed, reset, stashed or rebased in the checkout. The share folder holds only `CATALOGUE.md` and `SITUATIONS.tsv`.
## Addendum, 26 December 2026: the plain-path rule and the folder share (Opus's questions)

- F1 and F2 of `tools/k3_share_paths.sh` are closed on main by one rule, before the lock: a PATH must be a plain name from the root of the checkout, otherwise `REFUSED, nothing is done: P is not a plain path from the root of the checkout (dev/k3-work/<agent>/file)` and exit 2. The refused spellings are the script's `case` patterns: `/*`, `?:*`, `./*`, `../*`, `*/./*`, `*/../*`, `*/..`, `*/.`, `.`, `..`, `*//*` and a backslash; a leading `-` (deletion) is cut first. The share program applies the same rule with the same words and the same exit code (see the rows P-PL in SITUATIONS.tsv).
- `tools/k3_share.sh` (the whole folder) does not have the F1 mechanism: it takes no PATH arguments. The folder is `dev/k3-work/AGENT`, and the names come from git (`git add -A -- D`, `git diff --name-only HEAD O -- D`), so no agent spelling is looked up in a tree. Two things in it remain open, for the owner:
  (a) AGENT is not checked (line 9: `D=dev/k3-work/$A`). `.` and `..` pass `[ -d "$D" ]` and widen the folder, so `add -A` takes the whole `dev/k3-work` (or `dev`), and a `/` in AGENT moves the folder (F8). Suggested: refuse AGENT unless it is one name of letters, digits, `-` and `_`.
  (b) git prints a name with a double quote, a backslash or a control character in quotes. Then `git rev-parse -q --verify "$O:$f"` (line 28) does not find it, and the clash check (lines 27–31) misses it: a change made here and on main to such a name is reverted by `add -A` with exit 0 (the same effect as F1, for these names only). Suggested: `git diff -z` and `ls-tree -z` for the names, so no name is quoted.
  Neither is changed here; the scripts are the owner's.
