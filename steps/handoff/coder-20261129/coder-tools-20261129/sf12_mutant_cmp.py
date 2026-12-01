"""Compare the verdicts of a mutant with the verdicts of the candidate row by row.

    python sf12_mutant_cmp.py LIST.tsv CANDIDATE_ROOT MUTANT_ROOT [NAME]

CANDIDATE_ROOT and MUTANT_ROOT hold <name>.verdict in the format of sf12_regress.py / rows_set.py. A row catches the
mutant when the mutant's result is worse: the tool exit 0 becomes not 0, or a mode's PASS becomes FAIL. Rows that are
red on the candidate catch it when a mode that passed there fails, or the interpreter's answer or an AFTER block
changes. Prints: the rows that catch (with the mode verdicts and answers of both), the rows that changed otherwise,
and the counts.
"""
import io
import os
import sys


def load(root, name):
    path = "%s/%s.verdict" % (root, name)
    if not os.path.isfile(path):
        return None
    return io.open(path, encoding="utf-8").read().strip().split(" | ")


def modes(part):
    return dict(piece.split("=") for piece in part.split())


def answers(part):
    return dict(piece.split(":", 1) for piece in part.split())


def reverdict(list_path, root, new_root):
    """Write the verdicts of a regression run of sf12_regress.py again in the format of rows_set.py: the tool exit and
    the mode verdicts are read from its verdict file, the answers and the AFTER blocks from the logs."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import rows_set
    os.makedirs(new_root, exist_ok=True)
    count = 0
    for line in io.open(list_path, encoding="utf-8").read().splitlines()[1:]:
        if not line.strip():
            continue
        name = line.split("\t")[0]
        old = load(root, name)
        if old is None or len(old) < 4:
            continue
        texts = dict((mode, rows_set.read("%s/%s/%s" % (root, name, part))) for mode, part in rows_set.PARTS)
        text = "exit %s | %s | %s | %s" % (
            old[0][len("exit "):], old[1], " ".join("%s:%s" % (mode, rows_set.answer(texts[mode])) for mode, _ in rows_set.PARTS),
            " ".join("%s:%s" % (mode, rows_set.after(texts[mode])) for mode, _ in rows_set.PARTS))
        with io.open("%s/%s.verdict" % (new_root, name), "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        count += 1
    print("verdicts written again: %d into %s" % (count, new_root))


def worse(c, m):
    """(caught, note) for one row: the mutant's verdict against the candidate's."""
    if c is None or m is None:
        return (False, "not run on %s" % ("the candidate" if c is None else "the mutant"))
    mc, mm = modes(c[1]), modes(m[1])
    failed_new = [mode for mode in mc if mc[mode] == "PASS" and mm.get(mode) != "PASS"]
    if failed_new or (c[0] == "exit 0" and m[0] != "exit 0"):
        return (True, "PASS lost in %s" % " ".join(failed_new))
    ac, am = answers(c[2]), answers(m[2])
    fc, fm = answers(c[3]), answers(m[3])
    changed = [mode for mode in ac if ac[mode] != am.get(mode) or fc[mode] != fm.get(mode)]
    if changed:
        return (True, "answer or AFTER changed in %s: %s -> %s" % (
            " ".join(changed), " ".join(ac[mode] for mode in changed), " ".join(am.get(mode, "?") for mode in changed)))
    return (False, "")


def main():
    rows = [line.split("\t") for line in io.open(sys.argv[1], encoding="utf-8").read().splitlines()[1:] if line.strip()]
    cand_root, mut_root = sys.argv[2], sys.argv[3]
    if mut_root == "reverdict":
        reverdict(sys.argv[1], cand_root, sys.argv[4])
        return
    title = sys.argv[4] if len(sys.argv) > 4 else "mutant"
    caught, same, not_run = [], 0, []
    for name, kind, source, pin, entry in rows:
        c, m = load(cand_root, name), load(mut_root, name)
        if c is None or m is None:
            not_run.append(name)
            continue
        hit, note = worse(c, m)
        if hit:
            caught.append((name, pin, c[1], m[1], note))
        else:
            same += 1
    print("%s: rows %d, catch it %d, same %d, not run %d %s" % (title, len(rows), len(caught), same, len(not_run), not_run))
    for name, pin, cmodes, mmodes, note in caught:
        print("  %-44s pin %-7s %s -> %s | %s" % (name, pin, cmodes, mmodes, note))


if __name__ == "__main__":
    main()
