# Working tool of coder: exact edits of the memory note of the slice after the wide checks of A2 were published.
#   python -I memory_fix_a2b.py MEMORY_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding="utf-8").read()
done = [False, False, False]
a = "wide checks running since 20:11; next: A3"
b = "wide checks CLOSED by accfe751d (all parts equal the base); next: A3"
if text.count(a) == 1:
    text = text.replace(a, b)
    done[0] = True
a = "**Wide checks STARTED 20:11:39 SP 28 Nov** (`seq05.sh` on the copy `stage-p0a2-05-wide`, pure stage `stage-p0a2-05-pure`; ACC `p0mix-a2/a2-05/accept`; log `p0mix-a2/a2-05/seq05.out`; base rows `p0mix-a1/a1-02/accept/graph`, base full `p0mix-a1/a1-02/accept/full/`; expected end ≈21:20); their record is a separate documentation commit that also adds Sol's three named observations to the witness."
b = ("**Wide checks CLOSED by `accfe751d` (21:18 SP; ran 20:11:39–21:16:31 on the copy `stage-p0a2-05-wide` and the pure stage `stage-p0a2-05-pure`; ACC `p0mix-a2/a2-05/accept/`): all parts equal the base coder-p0a102 — full list 237/48 (1643 verdict lines and 48 failure rows equal as multisets), self-tests 17/0, graph set 665/665 (502 green both), bootstrap quick 0 failures, G1 = G2 (SAME ×5, EXE-SAME ×3, inputs 372 = 372). The same commit added Sol's three named observations to the witness. The section is written by `a2_witness_wide.py REPO` (reads the receipts, refuses when one is not the base's); verify a witness's hashes against `git show <commit>:<path>` copies, not the working tree (`p0mix-a2/a2-05/committed/`).**")
if text.count(a) == 1:
    text = text.replace(a, b)
    done[1] = True
a = "its permit + one syntax check wait for the lock."
b = "admitted under a five-minute permit: one syntax check passed (run 20261128-211658-89d237286758, six pins verified, 261 stage files unchanged), window closed."
if text.count(a) == 1:
    text = text.replace(a, b)
    done[2] = True
if done != [True, True, True]:
    raise SystemExit("MEMORY-REFUSED: %r" % done)
io.open(path, "w", encoding="utf-8", newline="\n").write(text)
print("memory note edited: %r" % done)
