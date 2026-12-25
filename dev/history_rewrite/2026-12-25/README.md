# The cleaning of 25 December 2026: the receipt

By the author's order of the day («Готовь очистку»; «любой ценой сократить github, даже ценой истории, история хранится на gitlab»; «делайте вечером как будете готовы»). How: `../texts/README.md`.

| What | Before | After |
| --- | --- | --- |
| GitHub main | 68151ab6686b9bb77713d708be1f62b86cceb6e7, 7231 commits | b3779d61374cc577839b953c13140cbf3e52ae86, 4645 commits from 15 December 03:00 UTC on; the same tree |
| objects of GitHub's main | 2.5 GiB | 493 MiB |
| GitLab main, the mirror | f10d8523524e21a42ff0dec6d7db7fb920decf85, 108 commits, 3.9 GiB | ce15bdea184971ef334eb102ecf630bdb0ca194f, the same 108 commits, the same tree; 7489 old binaries gone; 585 MiB |
| Bitbucket, the site | 33970d3a63e0fbcd99f7a0c41277422311ad03b3, 8 commits, 289 MiB | d87aaebefcd2b7497ba5f392b5850d46146249af, one commit, the same tree; 150 MiB in a fresh clone |
| GitLab history/main and history/pull-1 to -3 | not there | the whole text history from 19 September on, 12218 commits, 811 MiB; history/main e6e57953867370603a2783c22dbf761b9b50c50f |

`map-github.tsv`: old commit, new commit, a line each (sha256 80d719825ec3eb408d4342654aaf46a1379a7432b5394e3c06eb40747c875c7d). A commit that is not in it was cut away: it is on GitLab under another name, with the same author, times and message.
Gone from the snapshots that stay: 2652 old versions of binaries, nearly all .gz of the search index and of the catalogue; the others by path in `../texts/OTHER-BINARIES.tsv`.
Accepted by opus (N from GitLab against an own archive of the old GitHub), 16:09; main replaced 16:11, with a lease on the old head. GitHub's refs/pull/1 to 3 stay and hold October to 5 December.
Archives of the old state, two of each repository: on the Mac and on Windows, history-backups/2026-12-25.

Bitbucket replaced 17:23, GitLab's main 17:37 (its protection against a forced push was opened by the author's hand); both heads were fetched into the archives of both machines before, and accepted by opus. A stranger's fresh clones: GitHub 548 MiB, GitLab's main 589, Bitbucket 150. GitHub's own count: 503 MiB at 17:32. public_check.sh: 28 of 28 before, after GitHub, and after all three.
