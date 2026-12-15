"""Part 2 cards (tests/parser) from evidence-parser.tsv: class C for the two intentional negatives of the audit, class D for
the other current function and subroutine sources (legacy wrapper and internal lowering), class E for the imported and
previous-l1 candidates (history candidates; the evidence column names the reader). No text is prepared (rules D, E).
Writes part2/cards-part2.tsv (LF, UTF-8). cards.tsv is not changed here (Sonnet merges after publication).
Reads the base commit 2b3f59f0a with `git show` only.
Usage: python -I -B build_part2_cards.py
"""
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
HERE = Path(__file__).resolve().parent


def gbytes(path):
    return subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def header_forms(text):
    names = []
    for i, line in enumerate(text.split("\n"), 1):
        m = re.match(r"^\s*(fn|sub):\s*(\S+)", line)
        if m:
            names.append(f"{m.group(1)} {i} ({m.group(2)})")
    return "; ".join(names) if names else "—"


def expectation_of(path, exp_map):
    e = exp_map.get(path)
    if not e:
        return "—"
    parts = [f"exit {e['exit']}"]
    if e.get("diagnostic"):
        parts.append(f"diagnostic {e['diagnostic']}")
    if e.get("stdout_exact"):
        parts.append("stdout_exact")
    return "; ".join(parts)


def main():
    rows = list(csv.DictReader((HERE / "evidence-parser.tsv").open(encoding="utf-8"), delimiter="\t"))
    exp = json.loads(gbytes("tests/parser/current/expectations.json").decode("utf-8"))
    exp_map = {e["path"]: e for e in exp}
    # -26: rule 40 (current expectations still reference some previous-l1 goldens) and rule 41 (table for the 20 lowering controls)
    referenced = {e["path"] for e in exp} | {str(e.get("stdout_file", "")).replace("\\", "/") for e in exp if e.get("stdout_file")}

    def referenced_by_current(p):
        rel = p.split("/", 3)[-1]
        return p in referenced or any(s.endswith(rel) for s in referenced if s)

    r41 = {row["path"]: row for row in csv.DictReader((HERE / "rule41-lowering.tsv").open(encoding="utf-8"), delimiter="	")}
    VERDICT = {"R": "контракт в docs/spec есть, замена в DATA", "L": "контракт в docs/spec не найден после поиска",
               "R+L": "часть с контрактом — замена в DATA, часть без контракта — места поиска"}
    manifest_names = {}
    prov = json.loads(gbytes("provenance/parser-tests.json").decode("utf-8"))
    man = [r for r in prov["files"] if any(o["stage"] == "03-l1" and o["path"] == "tests/l1/legacy_p0_manifest.txt" for o in r["origins"])]
    manifest_text = gbytes(man[0]["path"]).decode("utf-8-sig").splitlines()
    for line in manifest_text:
        if line.strip() and not line.startswith("#"):
            parts = line.split(maxsplit=2)
            manifest_names[parts[0].replace("\\", "/")] = parts[1]
    cards = []
    for r in rows:
        p = r["path"]
        tree = r["tree"]
        data = gbytes(p) if tree != "previous-l1" or p.endswith((".lmx", ".lm2", ".lm1")) else gbytes(p)
        text = data.decode("utf-8", errors="replace")
        if tree == "current":
            if r["audit_category"] == "intentional_negative_parser_or_lowering":
                cls = "C"
                question = "Q-P2-4: причина отказа сохраняется; текст не готовится (отрицательный тест разбора)"
                area = "—"
            else:
                cls = "D"
                if r["audit_category"] == "legacy_wrapper_parse_tree_positive":
                    question = "Q-P2-3: роль — история (дерево старой обёртки fn:, замены нет); решает Codex"
                elif r["audit_category"] == "old_message_parse_tree_positive":
                    question = "Q-P2-3: роль — история (дерево старого имени receiveMessage; правило 10 меняет текст, а не контрольное дерево D); решает Codex"
                else:
                    question = "Q-P2-3: роль — замена (внутреннее понижение старой формы); решает Codex"
                area = "—"
            registration = "tests/parser/current/expectations.json (запись path)"
            expected = expectation_of(p, exp_map)
        elif tree == "imported":
            cls = "E"
            rel = p.replace("tests/parser/imported/", "", 1)
            key = [k for k in manifest_names if k.endswith(p.split("/")[-1])]
            if r["manifest_03_l1"] == "yes":
                registration = "tools/run_parser.py --profile historical: манифест 03-l1 (читается)"
                question = "Q-P2-2: история или живой профиль historical; решает Codex"
                expected = "exit из манифеста 03-l1"
            else:
                registration = "не читается ни одной командой и манифестом 03-l1"
                question = "Q-P2-2: кандидат в историю; свидетельств чтения нет"
                expected = "—"
            area = "—"
        else:  # previous-l1
            cls = "E"
            if r["run_parser_readers"].startswith("tools/run_parser.py"):
                registration = "tools/run_parser.py --profile previous-l1 (divergences.json stdout_file)"
                question = "Q-P2-2: история или живой профиль previous-l1; решает Codex"
            else:
                registration = "не читается run_parser previous-l1 (нет в divergences.json)"
                question = "Q-P2-2: кандидат в историю; свидетельств чтения нет"
            expected = "—"
            area = "—"
        if cls == "E":
            question = ("правило 40: активная ссылка current — сохранить" if referenced_by_current(p) else
                        "правило 40: история; профиль historical и previous-l1 не gate (gate — parser-suite и parser-bounds на current/expectations.json)")
        elif cls == "D" and p in r41:
            row41 = r41[p]
            label = "замена в DATA" if row41["verdict"] in ("R", "R+L") else "места поиска"
            question = ("правило 41: " + VERDICT[row41["verdict"]] + "; контракт: " + row41["contract"]
                        + "; " + label + ": " + row41["record"])
        elif cls == "D" and r["audit_category"] == "legacy_wrapper_parse_tree_positive":
            question = "правило 41: историческое свидетельство (дерево снятой обёртки fn:); замена не нужна"
        forms = header_forms(text) if p.endswith((".lmx", ".lm2", ".lm1")) else "—"
        cards.append({
            "path": p,
            "base_sha256": sha(data),
            "registration": registration,
            "expected": expected,
            "forms": forms,
            "class": cls,
            "area_names": area,
            "question": question,
            "batch": "p2",
        })
    cols = ["path", "base_sha256", "registration", "expected", "forms", "class", "area_names", "question", "batch"]
    with (HERE / "cards-part2.tsv").open("w", encoding="utf-8", newline="\n") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(cards)
    counts = {}
    for c in cards:
        counts[c["class"]] = counts.get(c["class"], 0) + 1
    print("cards", len(cards), counts)


if __name__ == "__main__":
    main()
