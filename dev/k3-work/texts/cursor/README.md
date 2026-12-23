# The cursor of a box keeps the letter it showed (texts, 23 December 2026)

ThreadMail `select` asks a method of the program about each letter, with no lock held. The cursor kept only the NUMBER of the letter in the queue. Where the asked
method took an earlier letter out of the same box, the numbers moved: `take` gave another letter than the admitted one (mail_admit_takes: exit 9 before, 3 for 2).

- `PostCursorFields\shown`: the letter shown last. `take` gives that letter wherever it stands now, 0 where it has left the box; `next` goes on from where it stands.
- It rests on this: only the owner takes letters out of a box, the others add at its end (dev/k3-work/mac-finder/BOX-TAKERS.md, 19 ways, read through).
- Known and left: where the asked method takes the shown letter AND an earlier one and then refuses, `next` goes on from the old number and may pass over a letter.
- `apply.py` lays it over a kernel folder. Cases: tests/mail_admit.lm2, entries ends, posts, takes, skips.
