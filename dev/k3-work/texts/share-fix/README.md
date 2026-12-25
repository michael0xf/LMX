# tools/k3_share.sh took other people's changes back (24 December 2026)

The script lays the whole folder of the agent, as it is on the disk, over the fresh main. A file of that folder that somebody else has changed on main since the checkout's HEAD was therefore put back to its old form, a file they removed returned, a file they added disappeared, all without a word. So 85abe11cd put an old counts.lm2 over the author's patch two minutes after it.

`k3_share.sh` here is the mended script, for tools/: what is untouched here keeps the form of main; what is changed on both sides stops the share, exit 8, with the list, and nothing is pushed.

`sh try.sh SCRIPT` tries a script on repositories of its own: the old one fails six of seven cases, the mended one passes all.

`python3 -B lost.py [SINCE]` lists the shares that gave a file the form it had just before a change made under another name. Since 18 December, 37:

| kind | how many | what it is |
|---|---|---|
| an edit undone | 1, repaired (9e99499de) | the author's counts.lm2, by 85abe11cd |
| a removal undone | 1, repaired | a file of helper |
| an added file gone | 35, of them 32 stand so | files of the agents' own folders, added by a commit under the name kravchenko (a merge, or a commit past the script) and cleared later; those looked at were cleared by their own agent. No loss seen |

It sees only a change taken back whole and at the next step; a file in which both sides had changed something would not be listed.
