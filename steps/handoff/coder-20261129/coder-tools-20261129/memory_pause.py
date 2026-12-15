# Working tool of coder: the memory note of the P0/MIX slice and its line in MEMORY.md are brought to the state of the
# pause (02:51 SP 29 Nov 2026). Every text must be found exactly once; a refusal writes nothing.
#   python -I memory_pause.py MEMORY_DIR
import io
import sys

root = sys.argv[1].rstrip("/")
NOTE = root + "/p0mix-priority-slice-20261128.md"
INDEX = root + "/MEMORY.md"
NOTE_PAIRS = [
    (
        u"= HEAD = origin/main at the pause)",
        u"= my last commit; at the pause HEAD = origin/main = dde74faa5 = the commit of Sol of 02:44 SP, 8 files under tools/lmx_dev/native/ only)",
    ),
    (
        u"the pause at 03:00 SP 29 Nov; П1.2 design saved, waits",
        u"PAUSED at 02:51 SP 29 Nov (the author in the session at about 02:41 SP: the pause need not be exactly at 03:00 — finish the current step first; all crons deleted); "
        u"the A4 patch REGENERATED at 02:43 SP (the one written at 01:59 lacked the two corrections of the dry copy; +262 = 241 + 21 by numstat; verified byte for byte on a copy of the files of HEAD); "
        u"П1.2 design saved, waits",
    ),
    (
        u"The pause: 03:00 SP 29 Nov — at 02:38 SP the state was sent to Sol (Request ID CODER-PAUSE-STATE-20261129, with the question whether the A4 design and the ten commands are confirmed for the first candidate coder-p0a401) and to helper; "
        u"at 03:00: delete the crons still listed (`994e87e6`, `9a5f3d05`, `d079321f`; `14f13d66` fired at 02:21 and is gone), then `pause_mark.py REPO done HH:MM 02:38` marks the lines about the crons in from_coder.md "
        u"(`prepare 02:38` was run at 02:38; the foreign untracked `tools/lmx_dev/native/` is named there as not mine).",
        u"PAUSED at 02:51 SP 29 Nov: at 02:38 SP the state was sent to Sol (Request ID CODER-PAUSE-STATE-20261129, with the question whether the A4 design and the ten commands are confirmed for the first candidate coder-p0a401) and to helper; "
        u"at about 02:41 SP the author typed in the session «пауза ровно с 3 часов не обязательна -- в приоритете довести текущий шаг до конца», so the three crons still listed (`994e87e6`, `9a5f3d05`, `d079321f`; `14f13d66` had fired at 02:21) were deleted at 02:41 SP, "
        u"the current step was finished (the A4 hand-over verified: see the A4 paragraph and its lessons), and `pause_mark.py REPO done 02:51 02:39` + `pause_item0.py REPO` marked from_coder.md (the pause taken, the author's words verbatim, the head read from git); CronList empty, no lock, no process of mine, the lmx-dev window closed.",
    ),
    (
        u"`patch/a4-dry.patch` (3 hunks, +255, applies cleanly to the tree at 907c9760d; base copies in `patch/base/`: l2_graph_tool `edf109129e39e527…`, suite `de5b042dec5634c3…`; dry tool module `97d61f7a…`);",
        u"`patch/a4-dry.patch` (REGENERATED at 02:43 SP by `a4_patch_make.sh REPO`: 3 hunks, +262 = 241 + 21, 0 removed, read from `git apply --numstat`; sha256 `850845e5…`; clean on the tree at 907c9760d and at dde74faa5; verified BEFORE it was installed: applied to a scratch copy of the two files of HEAD it reproduces both dry copies byte for byte — receipt `p0mix-a4/probe/patch-check/make/`. "
        u"The patch written at 01:59:33 was STALE: it lacked the two corrections saved in the dry copy at 02:00:23 (the closing `---` of the last block of `lm_graph_check_parts_file`, the guard `if: whole != 0` before `lm_p0_document_destroy(whole)`), it added 258 lines, and the hand-over said «+255» by a miscount — found at 02:41 SP by the scratch apply; kept as `a4-dry.stale-0159.patch`, never apply it. "
        u"Base copies in `patch/base/`: l2_graph_tool `edf109129e39e527…`, suite `de5b042dec5634c3…`, equal to the tree; dry tool module `25cf594b…`, dry suite `2d4ae8be…`; the scratch stage `stage-p0a2-fu-scratch` holds the CORRECTED copy, so the object-level check of 02:04–02:07 stands for it, and its generated C holds the guard);",
    ),
    (
        u"`prepared/` (7 sources, 18 prints, `entries.json`; graphs = the base's whole `check` print);",
        u"`prepared/` (7 sources, 18 prints, `entries.json`; graphs = the base's whole `check` print). VERIFIED against the base set coder-p0a2f02 without a build: "
        u"the last (model) lines of the 13 `graph` prints equal the counts of the published reader (`p0 FILE parts HOW` on the same fixtures: `parts`, `need-more`, `readings`, `equal`; 13 of 13; `a4_model_check.sh`, receipt `p0mix-a4/probe/model-check/model-check.out`); "
        u"all 18 prints equal the outputs of the base tool — the graph part of a `graph` print is the BEFORE dump of plain `check` (empty for the refused fixture), a `parts … boundaries` print is the print of the `p0` mode without the early-path lines (18 of 18; `a4_prepared_check.py REPO`, receipt `p0mix-a4/probe/prepared-check/prepared-check.out`); "
        u"the applier rehearsed on an export of the corpus from HEAD (`a4_apply_check.py REPO TREE`: 25 files, 18 entries, 697 → 715, a second run adds 0, the entries before A4 unchanged; `p0mix-a4/probe/apply-rehearsal/`); "
        u"the inputs of the recipe checked at 02:40 SP (the producers of the base exist, `stage-p0a4-01` and `p0mix-a4/a4-01` absent, the manifest lists both modules once, `d7_stage.py` refuses an existing stage);",
    ),
    (
        u"**Lessons of A3 (28 Nov night):**",
        u"**Lessons of the A4 hand-over (29 Nov, 02:26–02:51 SP):** a patch made from a dry copy is verified by applying it to a scratch copy of the base files and comparing the result with the dry copy byte for byte, and its numbers are read from `git apply --numstat`: "
        u"the patch written at 01:59:33 stayed stale when the dry copy was corrected at 02:00:23 (the corrections reached the object-level check through the scratch stage, not the patch), and the hand-over quoted a miscount. "
        u"The direct stdout of the Graph tool run from a shell holds the BEFORE and AFTER dumps and the lines of the early path (`l2_eternal_driver: …`, `FAIL [`), while the prints of the suite hold only the print of the tool (the BEFORE dump for `check`): compare after taking the section / dropping those lines, CR folded. "
        u"A receipt produced by a wrong invocation is not a check (a path doubled by a prefix; a checker comparing a section with the whole output reported 18 «different»): read the first differing line before concluding anything. "
        u"A witness generator counts what the rule gives: the corpus by its sources is read with the expectations BEFORE the slice (642 sources × 3 = 1926), not with the file after it. "
        u"`token_check.py` saw only the keys written as `values[\"…\"]`; since 02:34 SP a key of the first dictionary counts too. "
        u"When the author moves the time of the pause mid-turn, finish the current step, delete the crons that would demand the old time, and quote the author's words verbatim. "
        u"In the shared checkout HEAD moved by the commit of another session during the wrap-up (Sol, 02:44 SP): read HEAD from git before writing it into a hand-over, and assert what that commit touches.\n\n"
        u"**Lessons of A3 (28 Nov night):**",
    ),
]
INDEX_PAIRS = [
    (
        u"= HEAD = origin/main at the pause; the hand-over from_coder.md rewritten 01:57; working tools copied to build2/coder-grammar-20261127/coder-tools-20261129/)**; the PAUSE at 03:00 SP 29 Nov (delete the four crons); NEXT after the pause = A4 from its section in from_coder.md (`p0mix-a4/HANDOVER-A4.md`: pinned base bb5a088b6, `patch/a4-dry.patch`, `prepared/` cases, the ten commands), UNBUILT by Sol's order SOL-CODER-P0MIX-A4-HANDOVER-ORDER-20261129;",
        u"= my last commit; at the pause HEAD = origin/main = dde74faa5 = Sol's commit of 02:44 SP under tools/lmx_dev/native/ only; the hand-over from_coder.md final at 02:51; working tools copied to build2/coder-grammar-20261127/coder-tools-20261129/, 621 files)**; **PAUSED at 02:51 SP 29 Nov** (the author at about 02:41 SP: the pause need not be exactly at 03:00, finish the current step first; all crons deleted); NEXT after the pause = A4 from its section in from_coder.md (`p0mix-a4/HANDOVER-A4.md`: pinned base bb5a088b6, `patch/a4-dry.patch` REGENERATED 02:43 SP — the one of 01:59 was stale, +262 —, `prepared/` cases verified against the base set, the ten commands = the starting recipe confirmed by SOL-CODER-A4-HANDOVER-ACK-20261129), UNBUILT by Sol's order SOL-CODER-P0MIX-A4-HANDOVER-ORDER-20261129;",
    ),
    (
        u"- the rules of A2, the steps of a publication, the follow-up published and closed, the A4 dry preparation (unbuilt, with its ten commands), the lessons inside",
        u"- the rules of A2, the steps of a publication, the follow-up published and closed, the A4 dry preparation (unbuilt, with its ten commands; its stale patch found and regenerated), the lessons inside",
    ),
]
for path, pairs in ((NOTE, NOTE_PAIRS), (INDEX, INDEX_PAIRS)):
    text = io.open(path, encoding="utf-8", newline="").read()
    for old, new in pairs:
        if text.count(old) != 1:
            raise SystemExit("MEMORY-PAUSE-REFUSED: %s: the text is found %d times: %r" % (path[-34:], text.count(old), old[:70]))
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("written %s (%d replacements)" % (path[-34:], len(pairs)))
