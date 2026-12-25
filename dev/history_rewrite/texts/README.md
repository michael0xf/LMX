# The cleaning of 25 December 2026: preparation (mac-opus)

The author, 25 December: «Готовь очистку»; «историю индексов хорошо бы сделать (как и бинарники) чтобы она вообще не хранилась и на gitlab тоже и вообще везде и на сайтах»; «кроме мер по бинарникам и индексам (для всех репозиториев) надо любой ценой сократить github, даже ценой истории, история хранится на gitlab».
**The word for the replacement is given**: «не надо у меня ничего спрашивать, делайте вечером как будете готовы» (25 December, to the table below and to the promise to ask about GitHub, GitLab and Bitbucket each). It covers these three and these losses; another loss, or a check that fails, stops the work and is told to the author. The plan is `HISTORY_REWRITE_PLAN_2026-12.md`, the tool `../rewrite.py`, as in December.

| Repository | All its history | of it old .gz of the index | What is prepared |
| --- | --- | --- | --- |
| GitHub LMX | 2526 MiB (S 2cf205cb8), 7125 commits from 1 December | 1748 MiB | old binaries go, history before 15 December goes |
| GitLab lmx | 3.8 GiB, 107 commits «Sync the LMX mirror» | 3265 MiB | old binaries go; the text history of GitHub is put there first, as a branch of its own |
| Bitbucket site | 206 MiB | 75 MiB | one commit for each publication |
| LastContact, GitHub and GitLab | 179 and 140 MiB | none | nothing |

**GitLab does not hold the history of GitHub today**: it is the mirror. So the order is: the archive and its restoring, the text history to GitLab, and only then the cut on GitHub.

- `inventory_lean.py`: the inventory of ../rewrite.py for a computer with little memory: 140237 blobs, 3983 old binaries, 48 of them stay (47 ZIP and one ELF under names that are no archive's; 9 MiB).
- `trial.py`: the rewriting with any day of the cut, by ../rewrite.py and its checks.
- `fast.py`: the same commits by the same rules in three minutes, for the hour of the stop. **On S 2cf205cb8 with the cut at 15 December both gave the same N, 84eb8bc7a45cbdf6db54636f7d2fa2a12d02a471, the same map of 4540 commits and the same 2228 old binaries**: December's tool in 1 h 35 min, the fast one in 3 min (25 December, 14:35).

## The trials of 25 December

| What | S | N | Left | Commits | Time |
| --- | --- | --- | --- | --- | --- |
| GitHub, cut at 15 December 03:00 UTC, old binaries gone (fast.py) | 2cf205cb8 | 84eb8bc7a45c | 490 MiB of 2526 | 4540 of 7126 | 3 min |
| GitLab, the mirror's main, old binaries gone (fast.py) | 9c3b3da00 | 8f2c454ffb7a | 571 MiB of 3.8 GiB | 107 of 107 | 4 min |
| the whole text history for GitLab: main and GitHub's refs/pull/1 to 3 (fast.py) | 2cf205cb8 | 81f45022eb55 | 808 MiB of 2.77 GiB | 12113 of 12113 | 5 min |

GitHub's refs/pull/1 to 3 hold 474 MiB that no branch holds and that nobody can push away. December's receipt says that the size in GitHub's API does not count them: the branches alone were 478 MB, all refs 796 MB, the API gave 481 MB. The journals of October and November are reachable through them; on GitLab they become branches archive/pull-1 to -3.
The archive of this Mac: /Users/mtk0xf/nyahska_planet/history-backups/2026-12-25/. The second is opus's on Windows.

**Every repository stays public** (the author, 25 December: «следите за тем что все репозитории public»): asked without signing in, before the replacement and after it: GitHub LMX and LastContact, GitLab lmx and lastcontact, Bitbucket mtkravchenko.bitbucket.io; by the API, by the page, and by `git ls-remote` with no credentials.

The sites above all («и сайты особенно»), and if one of these is found closed, it is made public at once, without asking («нет, сразу делайте public»); the author is told afterwards which. `sh dev/history_rewrite/texts/public_check.sh` asks everything in half a minute: five repositories, the three sites of LMX with their books, their search by the sums of its files, and the two sites of LastContact. 25 December, soon after 13:00: all 28 ok.

The Bitbucket repository holds more than LMX: the author's own pages, books and pictures lie at its root. When it becomes one commit, every file of its last tree stays byte for byte; only the 7 commits before go. It and GitLab's mirror are archived whole before, as GitHub is.

**What goes beside the .gz**, each by its path in `OTHER-BINARIES.tsv`. From GitHub's main 37 blobs of 34 names: `bin/l1trans.exe`, 31 pictures of docs/core_catalog/reading/art (animals, jumpers), 2 of docs/com.mtk.map/mixamanager. None is in today's main. All stay in the two archives.

**refs/pull/1 to 3 stay on GitHub** and keep October to December reachable there: they cannot be pushed away.

**The chain after the cut, tried with writing in a separate tree of the candidate (14:35-14:50):** relink.py 183 files, 15 877 links and pins (11 min; mac-haiku makes it quicker); redata.py: 16 296 names in html/source-files.json and 45 392 in implementations.json.gz, none left outside the new history (18 s); resum.py: five holders of sums, at rest after one turn (160 s). 190 files in all. Then --check-method-help and --check-examples pass, verify_documentation.py passes, and the list of sources, made anew, keeps every pin. The 40-digit names that stay in the pages belong to other people's repositories.

## The order of the evening

1. Opus's letter: all share and stop; the mirrors' pass has ended. `public_check.sh`.
2. S = main of GitHub. The archives fetch it (Mac, Windows), `git fsck --full`, one checkout of S from each, the tree equal. GitLab's mirror and the Bitbucket repository are archived whole too.
3. GitLab: history/main moved to the rewritten S; a fresh full clone of history/*: fsck, the count of commits, three trees of old dates against GitHub's.
4. GitHub: `fast.py` with the cut; the candidate goes to GitLab as the branch candidate/github-main, which I delete afterwards; opus accepts from there, with the map and the word on trial.py against fast.py (the tree, the map, fsck, a fresh clone); `git push --atomic --force-with-lease=refs/heads/main:<S> <N>:refs/heads/main`.
5. The map of old to new is published beside. ONE ordinary commit: `relink.py` (mac-haiku), then `redata.py` (html/source-files.json, implementations.json.gz), then `resum.py` (the sums of the changed pages in four files of the catalogue). Then the index of the site, by opus.
6. GitLab's main, with a lease; the Bitbucket site as one commit, with a lease.
7. `public_check.sh`; fresh clones; sizes. The checkouts move to N with their uncommitted work kept; opus calls the end of the stop.

**Done, 25 December, 13:29-13:33: the history is on GitLab**, as the new branches history/main (81f45022eb55) and history/pull-1 to -3: up in under 3 minutes. Fetched back with no credentials in one minute, 849 MiB: fsck clean, 12113 commits, all those of the map. Six old days (30 September, 15 October, 15 November, 5, 10 and 20 December) compared with GitHub's own commits by `compare.py`: every file but the old binaries equal, author, times and message equal.
