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

**Every repository stays public** (the author, 25 December: «следите за тем что все репозитории public»): asked without signing in, before the replacement and after it: GitHub LMX and LastContact, GitLab lmx and lastcontact, Bitbucket mtkravchenko.bitbucket.io; by the API, by the page, and by `git ls-remote` with no credentials.

The sites above all («и сайты особенно»), and if one of these is found closed, it is made public at once, without asking («нет, сразу делайте public»); the author is told afterwards which. `sh dev/history_rewrite/texts/public_check.sh` asks everything in half a minute: five repositories, the three sites of LMX with their books, their search by the sums of its files, and the two sites of LastContact. 25 December, 13:10: all 28 ok.

The Bitbucket repository holds more than LMX: the author's own pages, books and pictures lie at its root. When it becomes one commit, every file of its last tree stays byte for byte; only the 7 commits before go. It and GitLab's mirror are archived whole before, as GitHub is.
