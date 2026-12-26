# judge222.py: CHECKS-222 from the 222 answers, judged against CHECKS-221 (mac's judge.py rules, the base is 221).
# usage: judge222.py <out.tsv> <chunk-report.txt> <chunk numbers ...>   (answers are read from answers/chunk-NN-st.tsv, -op.tsv and probes)
import csv, io, re, sys, os, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "C:/Nyasha_Planet/LMX"
def norm(t):
    for tail in (' L1Unit prints', ' every method is walked', ' · Tool L1Unit'):
        t = t.split(tail)[0]
    return re.sub(r'\s+', ' ', t).strip()
def same(a, b):
    a, b = norm(a), norm(b)
    n = min(len(a), len(b))
    return a == b or (n >= 60 and a[:n] == b[:n]) or (n >= 20 and (a.startswith(b) or b.startswith(a)))
# «not … yet» (Opus's rule, 26 Dec) and the exit-15 gap (`Tool 15`, «not written yet») both say the form is not ready
UNWRITTEN = re.compile(r'\bnot\b[^.;]*?\byet\b|not written|not interpreted|not yet|не написан|^Tool 15\b')
def judge(expected, t, i):
    # invalid C from the translator is «иначе» whatever the interpreter says (Opus, 26 Dec): the program must get an answer or a refusal in words, not a compiler error
    if norm(t).startswith('TinyCC'):
        return 'иначе'
    if re.fullmatch(r'-?\d+', expected):
        hit = [x == expected or x.startswith(expected + ' ') and not UNWRITTEN.search(x) for x in (norm(t), norm(i))]
        if all(hit):
            return 'так'
    if UNWRITTEN.search(t) or UNWRITTEN.search(i):
        return 'не написано'
    if expected.startswith('отказ') and any(re.fullmatch(r'-?\d+', norm(x)) for x in (t, i)):
        return 'иначе'          # a refusal is due and an answer is a number: the program runs where it must be refused
    if expected.startswith('отказ'):
        return '?'
    return 'иначе' if re.fullmatch(r'-?\d+', expected) else '?'
def refusal_like(x):
    x = norm(x)
    return x.startswith('Tool ') or x.startswith('нет ответа')
# the base: CHECKS-221 (mac's table, same programs)
before = {}
with open(f"{ROOT}/dev/k3-work/mac/CHECKS-221.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        before[r["program"]] = r
# the expectations and book texts changed after 221 (the books now hold the corrected programs; s0896 is settled at 5)
EXPECT_OVERRIDE = {"s3020/01a.lm2": "11", "s3020/01b.lm2": "10", "s0896/03b.lm2": "5"}
PROGRAM_FIXED = {"o-types0229/01a.lm2", "s3020/01a.lm2", "s3020/01b.lm2"}
# the 13 rows that Opus decided «так» in the 58-row table (otherwise README, «так (верно): 13 строк»): the verdict is the decision, not the 221 one
DECIDED_SO = {n + ".lm2": "так" for n in ["g0596/01b", "g0690/01a", "g0577/04b", "s0983/02b", "s2046/02b", "s1785/01b", "s1801/02b", "s1636/02b", "o-types0069/01a", "o-types0069/01b", "s0056/03a", "s2148/01b", "s2408/03a"]}
# Opus's decisions «иначе» (26 Dec): s2113/02b — the translator's fault (sys.capacity of [3]int must be refused by words, coder);
# s2113/03b — the interpreter's fault only (a[3] past the length, its refusal is due; on 223 ask again)
DECIDED_IN = {"s2113/02b.lm2": "иначе", "s2113/03b.lm2": "иначе",
              "s2327/01b.lm2": "иначе"}   # s2327/01b by analogy with s2113/02b (the translator builds sys.capacity of a fixed Array without refusal; to ask Opus)
# notes that a row carries for the lead (Opus, 26 Dec): the translator's refusal is right; the interpreter still needs the same words (for fifth)
NOTE_EXTRA = {
    "s2402/01b.lm2": "переводчик: отказ верный («the name selects no place»); интерпретатору нужно то же слово (список для fifth)",
    "s2113/02b.lm2": "решение Опуса: иначе — ошибка переводчика: sys.capacity у [3]int, отказ словами (LMX_semantics :2168; coder)",
    "s2113/03b.lm2": "решение Опуса: иначе — ошибка только интерпретатора: a[3] за длиной, отказ due (12.1.5); на 223 спросить снова",
    "s2113/02a.lm2": "иначе — дефект интерпретатора (the arena of the Thread, как у s0726); исправлено в 223 (Опус): спросить снова",
    "s2113/03a.lm2": "иначе — дефект интерпретатора (the arena of the Thread, как у s0726); исправлено в 223 (Опус): спросить снова",
    "s1941/01b.lm2": "иначе — неверный C TinyCC вместо отказа; слова отказа — в 223 (sonnet): спросить снова",
    "s2327/01b.lm2": "иначе по аналогии с s2113/02b — переводчик собрал sys.capacity фиксированного массива без отказа (LMX_semantics :2168); спросить Опуса",
    "s2327/01a.lm2": "иначе — дефект интерпретатора (the arena of the Thread, как у s2113/02a); переводчик даёт 1 верно; спросить снова на 223",
}
# the programs that step by name into the graph from sys.fromLmx (s2986, s3001, s3320, s3387; LMX_semantics :1540: once compiled,
# L2 performs no runtime name lookup). Opus's correction (26 Dec): the translator's outcome counts as «не написано», not as a right
# refusal; the interpreter's numbers of the base table stay expected. Invalid C where a refusal is due stays «иначе» (fifth's).
PAIR = {"s2986/01a.lm2": "2", "s2986/01b.lm2": "2", "s3001/01a.lm2": "7",
        "s3320/02a.lm2": "2", "s3320/02b.lm2": "1", "s3387/01a.lm2": "1", "s3387/01b.lm2": "0"}
def pair_judge(num, t, i):
    # the parts: the translator (a refusal in words counts as «не написано»; C or a TinyCC error is «иначе») and the interpreter
    # (the number is «так»; no number yet is «не написано»; another number is «иначе»). The worst part is the verdict.
    parts = ['не написано' if norm(t).startswith('Tool ') else 'иначе']
    if norm(i) == num or (norm(i).startswith(num + ' ') and not UNWRITTEN.search(i)):
        parts.append('так')
    elif norm(i).startswith('нет ответа') or UNWRITTEN.search(i):
        parts.append('не написано')
    else:
        parts.append('иначе')
    if 'иначе' in parts:
        return 'иначе'
    if 'не написано' in parts:
        return 'не написано'
    return 'так'
now = {}
for path in sorted(glob.glob(os.path.join(HERE, "answers", "chunk-*-st.tsv")) + glob.glob(os.path.join(HERE, "answers", "chunk-*-op.tsv"))):
    for line in open(path, encoding="utf-8", errors="replace").read().split("\n"):
        p = line.split("\t")
        if len(p) >= 3 and p[0].endswith(".lm2"):
            now[p[0]] = (p[1], p[2])
probes = os.path.join(HERE, "answers", "probes-st.tsv")
if os.path.exists(probes):
    for line in open(probes, encoding="utf-8", errors="replace").read().split("\n"):
        p = line.split("\t")
        if len(p) >= 3 and p[0] == "s0896/03b.lm2":
            now[p[0]] = (p[1], p[2])
out_rows = []
cats = {}
for name in sorted(before):
    b = before[name]
    exp221 = b["expected"]
    exp = EXPECT_OVERRIDE.get(name, exp221)
    if name in PAIR:
        exp = f"переводчик: не написано; интерпретатор: {PAIR[name]}"
    if name in now:
        tr, inn = now[name]
        unchanged = same(tr, b["translator"]) and same(inn, b["interpreter"])
        fresh = pair_judge(PAIR[name], tr, inn) if name in PAIR else judge(exp, tr, inn)
        # Opus's rule (26 Dec): an answer that says «not … yet» makes the verdict «не написано», whether the expectation is a refusal or not
        # a number's verdict is computed now (the 221 verdict of a number may be stale: the author's word 26 Dec); a refusal keeps its 221 verdict when the words cannot be checked
        v222 = b["verdict_221"] if (unchanged and exp == exp221 and fresh != "не написано" and not re.fullmatch(r'-?\d+', exp)) else fresh
        if name in DECIDED_SO:
            v222 = DECIDED_SO[name]
        if name in DECIDED_IN:
            v222 = DECIDED_IN[name]
        if not unchanged:
            if b["verdict_221"] != "так" and v222 == "так":
                cat = "стало верно"
            elif b["verdict_221"] == "так" and v222 != "так":
                cat = "перестало быть верно"
            elif v222 == "?" or (refusal_like(tr) and refusal_like(inn) and refusal_like(b["translator"]) and refusal_like(b["interpreter"])):
                cat = "другие слова отказа"
            else:
                cat = "прочее"
        else:
            # '?' from the judge is a refusal whose words it cannot check; the 221 verdict, given by the words, then stands
            if fresh == "не написано" and b["verdict_221"] != "не написано":
                cat = "не написано по правилу «not … yet» (ответы те же)"
            else:
                cat = "-" if (fresh == b["verdict_221"] or fresh == "?") else "вердикт 221 устарел (ответы те же)"
            if name in DECIDED_SO and b["verdict_221"] != DECIDED_SO[name]:
                cat = "так по решению (otherwise)"
        if name in DECIDED_IN and b["verdict_221"] != DECIDED_IN[name]:
            cat = "решение Опуса: " + DECIDED_IN[name]
        changed = "нет" if unchanged else "да"
    else:
        tr, inn, v222, cat, changed, fresh = "(ждёт)", "(ждёт)", "(ждёт)", "", "", "(ждёт)"
    note = []
    if name in PROGRAM_FIXED: note.append("программа исправлена в books/")
    if name in PAIR: note.append("пара: переводчик — «не написано» (поправка Opus 26 Дек.), интерпретатор — число (LMX_semantics :1540)")
    if name in NOTE_EXTRA: note.append(NOTE_EXTRA[name])
    if name in EXPECT_OVERRIDE and name == "s0896/03b.lm2": note.append("ожидание 5 (проба)")
    if name in EXPECT_OVERRIDE and name != "s0896/03b.lm2": note.append(f"ожидание {EXPECT_OVERRIDE[name]} по исправленной программе")
    out_rows.append([name, b["table"], exp221, exp, b["verdict_221"], v222, changed, cat, "; ".join(note),
                     b["translator"], b["interpreter"], tr, inn, fresh])
    if name in now:
        cats[cat] = cats.get(cat, 0) + 1
cols = ["program", "table", "expected_221", "expected_222", "verdict_221", "verdict_222", "answers_changed", "category", "note",
        "translator_221", "interpreter_221", "translator_222", "interpreter_222", "fresh_222"]
out = io.StringIO()
w = csv.writer(out, delimiter="\t", lineterminator="\n")
w.writerow(cols)
for r in out_rows:
    w.writerow(r)
open(sys.argv[1], "w", encoding="utf-8", newline="").write(out.getvalue())
answered = sum(1 for r in out_rows if r[5] != "(ждёт)")
print("answered", answered, "of", len(out_rows), "| categories", cats)
# the report of the chunks named on the command line
chunks = set(sys.argv[3:])
lines = []
for r in out_rows:
    if r[5] == "(ждёт)":
        continue
for chunk in sorted(chunks):
    names = set()
    for suffix in ("st", "op"):
        path = os.path.join(HERE, "answers", f"chunk-{chunk}-{suffix}.tsv")
        if os.path.exists(path):
            for line in open(path, encoding="utf-8", errors="replace").read().split("\n"):
                p = line.split("\t")
                if p and p[0].endswith(".lm2"):
                    names.add(p[0])
    lines.append(f"== chunk {chunk}: {len(names)} programs")
    for r in out_rows:
        if r[0] in names and r[7] in ("стало верно", "перестало быть верно", "другие слова отказа", "прочее", "вердикт 221 устарел (ответы те же)", "не написано по правилу «not … yet» (ответы те же)", "так по решению (otherwise)"):
            lines.append(f"{r[7]}\t{r[0]}\t221: {r[4]} (exp {r[2]})\t222: {r[5]} (exp {r[3]})\tTR {norm(r[11])[:90]}\tIN {norm(r[12])[:90]}\t{r[8]}")
open(sys.argv[2], "w", encoding="utf-8", newline="").write("\n".join(lines) + "\n")
print("report lines", len(lines))
