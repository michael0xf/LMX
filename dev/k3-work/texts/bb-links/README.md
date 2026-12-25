# The Bitbucket site links to GitLab (24 December 2026)

The author: «Да, давайте так сделаем, пофиксите ссылки, а репозиторий lmx вообще удали с bb чтобы не путаться.»

Done: mtkravchenko.bitbucket.io, commit 4edf3aab over 426922d1: 900 files, 884 links to the repository lead to gitlab.com/michael0xf/lmx, 2128 links to an old commit lead to GitHub (they were 404). All 16 different addresses open. bitbucket.org/mtkravchenko/lmx is deleted, its page names GitLab.

Left for the new mirror script: five shards of the search index still hold the old address in their text; the rebuild of the index cures them.

`relink.py SITEREPO TIP PROJECTREPO PROJECTCOMMIT MESSAGE` makes such a commit without touching the working tree.
