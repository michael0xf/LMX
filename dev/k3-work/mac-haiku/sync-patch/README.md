# The case guard for tools/sync_lmx_mirrors.sh (mac-haiku, 26 December 2026)

For mac-opus, who owns `tools/`. Nothing here is applied to the mirrors or to `tools/`.

- `sync_case_guard.py`: the guard. Modes: `start MIRROR` (refuse if the mirror index already has staged paths),
  `rename MIRROR LIST` (before the copy: a path of the copy list that differs from a tracked path only by letter case
  is renamed in two steps through a temporary name), `check MIRROR SCOPE` (before the commit: every staged path is in
  SCOPE, or is a case-only rename; otherwise refuse and name the paths).
- `sync_lmx_mirrors.patch`: the diff against `tools/sync_lmx_mirrors.sh` (four hunks: the guard variable, `start` and
  `rename` before the copy, `check` before the commit, and `git commit -m` in place of `git commit --only`).
- `sync_lmx_mirrors.sh`: the same script with the patch applied (a copy, for reading).
- `trial_case_rename.sh`: what git and the copy do on this disk with a case-only rename (`--only` refuses it with
  "will not add file alias"; a plain commit takes it; a copy alone keeps the old name).
- `trial_guard.sh`: the guard in five cases (T1 refuse a staged path at start; T2 clean start; T3 two-step rename, copy,
  check with scope '.', plain commit gives R100; T4 refuse a stray path with scope html; T5 accept only the case rename
  outside scope html). The trials run only in build/mac-haiku/sync-trial and sync-trial2: no remote, no push.

Not verified: the whole sync script. It pushes to the real remotes, so it was not run; only the guard and the commit
forms were tried in trial repositories on this case-insensitive disk.

Behaviour changes to decide on: a dry run also renames by case (the copy already runs in a dry run); leftover staged
paths from a failed run now stop the next run until the mirror index is cleared; `--only` is gone for the GitLab commit.
