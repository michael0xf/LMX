# The LM3 judge of tools/lm3: check of the outputs (helper, 27 December 2026)

Scheduled task: check the judge of tools/lm3, read its summary and its outputs, report the results on both trees, the fix result and the times; remove the
218 export by its literal path and report the MiB freed to haiku; share tools/lm3 and this report.

## What was read

- /tmp/lm3-tools/judge/summary.txt and every lm3-*.out, .err, .code, .sec and py-*.out, .err, .code, .sec of the same folder (WSL).
- Copy of summary.txt: dev/k3-work/helper/lm3-judge-summary-20261225.txt.
- The judge: tools/lm3/judge.sh (its trees: clean = docs/spec of HEAD, stale = the same with one line more in ARRAY_EXPRESSIONS.en.md).
- Date of the outputs: 25 December 2026, 21:18–21:20 (not run again today). tools/lm3 changed after that (commit 57db703f1, 27 December 09:51,
  tools/lm3/build.sh), so these results describe the runner as it stood on 25 December. A new run needs a product built from the current HEAD.

## Results

| check | python (tools/docs_spec_manifest.py) | LM3 runner | time python | time LM3 |
| --- | --- | --- | --- | --- |
| clean tree, check | 0 stale (exit 0) | 0 stale (last line 0) | 0.484 s | 27.633 s |
| stale tree, check | 1 stale: ARRAY_EXPRESSIONS.en.md (exit 1) | 1 stale (last line 1) | 0.611 s | 30.301 s |
| stale tree, fix (manifest bytes) | written (exit 0) | written (last line 0) | 1.335 s | 79.538 s |

- Both trees: the two implementations agree on the value (0 on clean, 1 on stale).
- Fix: the manifest written by the Python tool and the one written by the LM3 runner are IDENTICAL bytes (cmp).
- The LM3 process exit code is 0 in all three checks; its value is read from its last output line, as the judge reads it. On the stale tree the Python
  exit is 1 and the LM3 process exit is 0: the runner's own exit does not carry the value of its root. That is the root-exit point of item 3, not a
  disagreement in the check.
- Times: LM3 is about 55–60 times slower than Python on each check (27.6 s against 0.48 s; 30.3 s against 0.61 s; 79.5 s against 1.34 s for the fix).

## The 218 export

- /tmp/k3-helper-lm3-218-20261225-218 does not exist (checked on 27 December, 19:08). Nothing was removed; MiB freed: 0.
- Five files of the same prefix, /tmp/k3-helper-lm3-218-20261225-218.* (driver, extra, trial-build, trial2-build, trial3-build logs, 80 KiB together), are on
  finder's list OLD-RUNS-helper.txt (62134bd39). They are not removed yet: this report is the LM3 report they wait for. finder has no open question on them
  (its message of 27 December). They go when this report has been sent and no process holds them.

## Share

- tools/lm3: no file differs from HEAD (git status, 27 December), so there is nothing new to share from tools/lm3 itself.
- This report and the summary copy are shared with k3_share_paths.sh.
