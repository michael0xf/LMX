# tools/k3_share.sh took other people's changes back (24 December 2026)

The script lays the whole folder of the agent, as it is on the disk, over the fresh main. A file of that folder that somebody else has changed on main since the checkout's HEAD was therefore put back to its old form, a file they removed returned, a file they added disappeared, all without a word. So 85abe11cd put an old counts.lm2 over the author's patch two minutes after it.

`k3_share.sh` here is the mended script, for tools/: what is untouched here keeps the form of main; what is changed on both sides stops the share, exit 8, with the list, and nothing is pushed.

`sh try.sh SCRIPT` tries a script on repositories of its own: the old one fails six of seven cases, the mended one passes all.

`python3 -B lost.py [SINCE]` lists the shares that took a change of another back. Since 18 December: 37 files; every one that still stands so is a REMOVAL undone (a file the lead had laid into the kernel and taken out of the agent's folder came back). They do no harm in the kernel, but an old overlay file may be laid a second time: each agent clears their own.
