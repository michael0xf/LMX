#!/usr/bin/env python3
"""Task -13 (Request CODER-HELPER-CORPUS-MIGRATION-20261204-13): the K4 migration of the 37 wide-set
programs onto the sonnet s5 overlay (dev/pointer_forms/sonnet/s5/tests/graph/), plus the 65 RED-CHANGED
refusal-print drift rows.

Rules of the run (coder's order, 4 Dec 2026):
- the texts are the STAGE copies (base stage + overlays), byte-exact; selfbuild is not a source;
- the anchors are parsed from dev/pointer_forms/helper/p2911/migration-k4/migration-k4.patch (the
  wording prepared for the K4 classes), applied to the stage texts (17 stage texts differ from the
  selfbuild ones the patch was cut against);
- the .expected is the GRAPH-AFTER dump of the linux-s5-09 receipt rows, hash-verified against the
  row verdicts; refusal classes keep the graph before effects because nothing ran;
- two rewrites (declared_model_missing, declsel_b10direct) change their texts, so their receipts cannot
  source the expectations: the script runs the stage tool once on each migrated text (light, read-only)
  and records the observation;
- no build, no commits, selfbuild/tests/graph untouched.

Run inside WSL: python3 -I /mnt/c/.../run_migration13.py
"""
import hashlib
import os
import re
import subprocess

STAGE = "/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/tests/graph"
BASE = "/opt/apps/LMX/build2/opus-lw/linux-s5-09"
PARTS = [BASE + "/graph-part%d/graph-rows" % p for p in (1, 2, 3, 4)]
GRAPH_EXE = "/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/opus-linux-s5-09-graph02/graph_trans-prod.exe"
REPO = "/mnt/c/Nyasha_Planet/LMX"
OUT = REPO + "/dev/pointer_forms/sonnet/s5/tests/graph"
PATCH = REPO + "/dev/pointer_forms/helper/p2911/migration-k4/migration-k4.patch"
SIDE = REPO + "/dev/pointer_forms/helper/p2911/migration-k4/selfbuild/tests/graph"
TSV = REPO + "/steps/witnesses/wsl-acceptance-20261204/wide-s5i03-to-linux-s5-09.tsv"
LISTS = [REPO + "/dev/acceptance/a4-wide/graph-full-%d.tsv" % p for p in (1, 2, 3, 4)]
RUNDIR = "/tmp/mig13-runs"

CHOICE = [
    "c6_call_argument", "c6_call_result_type", "c6_decl_folded", "c6_effect_after_selection",
    "c6_effect_in_expression", "c6_expr_type_selects", "c6_sub_argument", "declsel_b01",
    "declsel_b11", "declsel_b12", "declsel_g02", "declsel_g03", "declsel_t11", "declsel_t12",
    "select_required_hidden", "select_sub_two_decls", "struct_root_declares",
]
OPENING = ["select_opened_one", "select_opened_two", "declsel_t02b", "declsel_t03"]
PRINT = [
    "declsel_b04", "declarg_a16_ordinary_call_stays_call", "fn_named_supply", "named_arguments",
    "nested_expressions", "node_structure_given", "own_publication", "k1_data_producer",
    "select_form_before_effect", "reference_number_refused", "declsel_g01",
]
FIVE = ["whole_empty", "declared_model_missing", "construction_shape_controls",
        "declsel_b10direct", "declaration_site_overlap"]
K37 = [(n, "выбор цели") for n in CHOICE] + [(n, "раскрытие актуала") for n in OPENING] \
    + [(n, "форма печати") for n in PRINT] + [
    ("whole_empty", "подача чужих данных"),
    ("declared_model_missing", "снятая форма указателя"),
    ("construction_shape_controls", "запись в CODE-позиции"),
    ("declsel_b10direct", "снятый ресивер"),
    ("declaration_site_overlap", "повтор переменной"),
]

# The K4 answer the table requires per class (None = no run answer applies).
K4_ANSWER = {}
for n in CHOICE:
    K4_ANSWER[n] = "3"
for n in OPENING:
    K4_ANSWER[n] = "4"
K4_ANSWER["whole_empty"] = "5"
K4_ANSWER["construction_shape_controls"] = None
K4_ANSWER["declaration_site_overlap"] = "2 (construction; `graph: build answered 2`, no dump)"
K4_ANSWER["declared_model_missing"] = None
K4_ANSWER["declsel_b10direct"] = None


def parse_patch(path):
    """name -> dict(anchor=[lines], remove=[lines], replace=[(old,new)], anchor_remove=[lines])."""
    blocks = {}
    cur = None
    in_anchor = False
    pending_add = []
    pending_del = []
    for raw in open(path, encoding="utf-8").read().splitlines():
        if raw.startswith("--- a/"):
            if cur is not None:
                finish_block(blocks[cur], pending_del, pending_add)
            base = raw.split("/")[-1]
            cur = base.rsplit(".", 1)[0]
            blocks[cur] = {"anchor": [], "remove": [], "replace": [], "anchor_remove": []}
            pending_add = []
            pending_del = []
            in_anchor = False
            continue
        if cur is None or raw.startswith("+++") or raw.startswith("@@"):
            in_anchor = False
            continue
        if raw.startswith("+"):
            line = raw[1:]
            if line.startswith("# Migration (K4, coder 4 Dec 2026): "):
                in_anchor = True
                blocks[cur]["anchor"].append(line)
            elif in_anchor and line.startswith("# "):
                blocks[cur]["anchor"].append(line)
            else:
                in_anchor = False
                pending_add.append(line)
        elif raw.startswith("-"):
            in_anchor = False
            line = raw[1:]
            pending_del.append(line)
            blocks[cur]["remove"].append(line)
    if cur is not None:
        finish_block(blocks[cur], pending_del, pending_add)
    return blocks


def finish_block(blk, dels, adds):
    """Pair the adjacent -/+ lines of a rewrite when their counts match; otherwise the caller's
    specific rule owns the rewrite (declsel_b10direct: the selfbuild comma spelling differs from
    the stage semicolon one). The description-line removals the anchor replaces in place stay in
    anchor_remove."""
    if len(dels) == len(adds):
        blk["replace"] = [(o, n) for o, n in zip(dels, adds) if o != n]
        blk["anchor_remove"] = [l for l in blk["remove"] if l not in [o for o, _ in blk["replace"]]]
    else:
        blk["replace"] = []
        blk["anchor_remove"] = [l for l in blk["remove"] if l in (dels[:3])]


def pair_up(dels, adds):
    """Adjacent -/+ pairs of equal count, in order (the two rewrites)."""
    out = []
    if len(dels) == len(adds):
        for old, new in zip(dels, adds):
            out.append((old, new))
    return out


def insert_anchor(text, anchor_lines, remove_lines):
    """Insert the anchor after the leading description block; where the patch removed description
    lines, they are dropped and the anchor takes their position. Returns (bytes, notes)."""
    lines = text.split(b"\n")
    notes = []
    anchor = [l.encode("utf-8") for l in anchor_lines]
    if remove_lines:
        pos = None
        for rem in remove_lines:
            needle = rem.encode("utf-8")
            hits = [i for i, l in enumerate(lines) if l == needle]
            if len(hits) > 1:
                notes.append("remove-line ambiguous (%d hits): %s" % (len(hits), rem[:60]))
                continue
            if len(hits) == 0:
                # the line belongs to the selfbuild text (the stage text drifted from it);
                # the anchor falls back to the leading-description-block position
                continue
            if pos is None or hits[0] < pos:
                pos = hits[0]
            lines.remove(needle)
        if pos is not None:
            lines[pos:pos] = anchor
            return b"\n".join(lines), notes
    pos = 0
    while pos < len(lines) and lines[pos].startswith(b"#"):
        pos += 1
    lines[pos:pos] = anchor
    return b"\n".join(lines), notes


def apply_replaces(text, replaces):
    """Byte-exact paired line replacements; a missed pair is reported, not fitted."""
    lines = text.split(b"\n")
    notes = []
    for old, new in replaces:
        needle = old.encode("utf-8")
        hits = [i for i, l in enumerate(lines) if l == needle]
        if len(hits) == 1:
            lines[hits[0]] = new.encode("utf-8")
        else:
            notes.append("replace-line not applied (%d hits): %s" % (len(hits), old[:70]))
    return b"\n".join(lines), notes


B10_FNCALL = re.compile(rb"^    shared\\Observed\\seen := fncall\(Self\\return[,;] Self\\code\)$")
B10_NEW = b"    shared\\Observed\\seen := call(@(Self\\code))"


def find_row(name):
    for p in PARTS:
        d = p + "/" + name
        if os.path.isfile(d + "/interp.log"):
            return p, d
    return None, None


AFTER_RE = re.compile(rb"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", re.S)
BEFORE_RE = re.compile(rb"GRAPH-BEFORE-BEGIN\n(.*?)GRAPH-BEFORE-END\n", re.S)
ANSWER_RE = re.compile(rb"graph: (\w+) answered (\d+)")


def sections(data):
    a = AFTER_RE.search(data)
    b = BEFORE_RE.search(data)
    return (a.group(1) if a else None), (b.group(1) if b else None)


def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]


def fresh_run(name, ext, text):
    os.makedirs(RUNDIR, exist_ok=True)
    src = "%s/%s.%s" % (RUNDIR, name, ext)
    with open(src, "wb") as f:
        f.write(text)
    try:
        r = subprocess.run([GRAPH_EXE, "0", "entry", "0", "--", "run", src, "1"],
                           capture_output=True, timeout=600)
    except subprocess.TimeoutExpired:
        return {"out": "", "after": None, "answers": [], "rc": "TIMEOUT"}
    data = r.stdout + b"\n" + r.stderr
    after, _ = sections(data)
    return {
        "out": data.decode("utf-8", "replace"),
        "after": after,
        "answers": ["%s %s" % (m.group(1).decode(), m.group(2).decode()) for m in ANSWER_RE.finditer(data)],
        "rc": r.returncode,
    }


def main():
    blocks = parse_patch(PATCH)
    red = []
    new_verdict = {}
    mode = None
    for raw in open(TSV, encoding="utf-8").read().splitlines():
        if raw.startswith("RED-CHANGED\t"):
            f = raw.split("\t")
            red.append(f[2])
            mode = "new"
        elif raw.startswith("WORSENED\t") or raw.startswith("IMPROVED\t") or raw.startswith("CHANGED\t"):
            mode = None
        elif raw.startswith("\tNEW ") and mode == "new":
            new_verdict[red[-1]] = raw.strip()
        elif raw.startswith("\tOLD "):
            mode = None if mode == "new" else mode
        elif not raw.strip():
            pass
    pins = {}
    for lp in LISTS:
        for i, raw in enumerate(open(lp, encoding="utf-8").read().splitlines()):
            if i == 0 or not raw.strip():
                continue
            f = raw.split("\t")
            pins[f[0]] = f[3]

    rows = []
    os.makedirs(OUT, exist_ok=True)
    for name, cls in K37 + [(n, "RED-CHANGED (refusal-print drift)") for n in red]:
        rec = {"name": name, "cls": cls, "flags": []}
        ext = "lm3"
        if not os.path.isfile(STAGE + "/" + name + ".lm3") and os.path.isfile(STAGE + "/" + name + ".lm2"):
            ext = "lm2"
        rec["ext"] = ext
        stage_path = "%s/%s.%s" % (STAGE, name, ext)
        rec["stage_path"] = stage_path
        if not os.path.isfile(stage_path):
            rec["flags"].append("STAGE TEXT MISSING")
            rows.append(rec)
            continue
        with open(stage_path, "rb") as f:
            stage_text = f.read()

        in37 = any(name == k for k, _ in K37)
        text = stage_text
        if in37:
            blk = blocks.get(name)
            if not blk or not blk["anchor"]:
                rec["flags"].append("NO PATCH ANCHOR")
            else:
                text, notes = insert_anchor(text, blk["anchor"], blk["anchor_remove"])
                rec["flags"].extend(notes)
            if name == "declared_model_missing":
                pairs = blk["replace"] or [("@: held FactModel FactValue", "@FactModel: held @FactValue")]
                text, notes = apply_replaces(text, pairs)
                rec["flags"].extend(notes)
            if name == "declsel_b10direct":
                lines = text.split(b"\n")
                hits = [i for i, l in enumerate(lines) if B10_FNCALL.match(l)]
                if len(hits) == 1:
                    lines[hits[0]] = B10_NEW
                else:
                    rec["flags"].append("fncall line not found (%d hits)" % len(hits))
                text = b"\n".join(lines)
            side = SIDE + "/" + name + "." + ext
            if os.path.isfile(side):
                with open(side, "rb") as f:
                    want = f.read().replace(b"\r\n", b"\n")
                same = want == text
                rec["side_copy"] = "equal" if same else "differs (stage/selfbuild text drift)"
                if not same:
                    ws = want.split(b"\n")
                    ts = text.split(b"\n")
                    for i, (a, b) in enumerate(zip(ws, ts)):
                        if a != b:
                            rec["flags"].append("side-copy first diff line %d: side=%s mine=%s"
                                                % (i + 1, a[:60].decode("utf-8", "replace"),
                                                   b[:60].decode("utf-8", "replace")))
                            break
        rec["text_edited"] = (text != stage_text)

        part, d = find_row(name)
        rec["receipt_dir"] = d
        after = None
        before = None
        answers = []
        verdict = ""
        if d:
            with open(d + "/interp.log", "rb") as f:
                data = f.read()
            after, before = sections(data)
            answers = ["%s %s" % (m.group(1).decode(), m.group(2).decode()) for m in ANSWER_RE.finditer(data)]
            vp = part + "/" + name + ".verdict"
            if os.path.isfile(vp):
                verdict = open(vp, encoding="utf-8", errors="replace").read().strip()
                vh = re.search(r"interp:([0-9a-f]{16})", verdict)
                if after is not None and vh:
                    rec["hash_ok"] = (sha16(after) == vh.group(1))
                    if not rec["hash_ok"]:
                        rec["flags"].append("AFTER hash mismatch vs verdict")
                rec["verdict"] = verdict
            rec["answer"] = "; ".join(answers) if answers else "-"
            rec["before_eq_after"] = (after == before) if (after is not None and before is not None) else None
        else:
            rec["flags"].append("NO RECEIPT ROW")

        exp_src = ""
        if after is not None:
            expected = after
            exp_src = "receipt GRAPH-AFTER (%s)" % part
        else:
            ep = stage_path.rsplit(".", 1)[0] + ".expected"
            if os.path.isfile(ep):
                with open(ep, "rb") as f:
                    expected = f.read()
                exp_src = "stage .expected kept (no dump in receipt)"
                rec["flags"].append("NO DUMP in receipt (construction refusal?)")
            else:
                expected = None
                exp_src = "-"
                rec["flags"].append("NO DUMP and no stage .expected")

        if in37 and name in ("declared_model_missing", "declsel_b10direct"):
            fr = fresh_run(name, ext, text)
            rec["fresh_rc"] = fr["rc"]
            rec["fresh_answers"] = "; ".join(fr["answers"]) if fr["answers"] else "-"
            if fr["after"] is not None:
                expected = fr["after"]
                exp_src = "fresh stage-tool run on the MIGRATED text (GRAPH-AFTER)"
            else:
                rec["flags"].append("fresh run produced no dump")
            with open(RUNDIR + "/%s.%s.out" % (name, ext), "w", encoding="utf-8") as f:
                f.write(fr["out"])

        if cls.startswith("RED-CHANGED") and name in new_verdict:
            rec["tsv_new"] = new_verdict[name]
        if name in pins:
            rec["pin"] = pins[name]

        rec["expected_source"] = exp_src
        if expected is not None:
            with open("%s/%s.%s" % (OUT, name, ext), "wb") as f:
                f.write(text)
            with open("%s/%s.expected" % (OUT, name), "wb") as f:
                f.write(expected)
            rec["written"] = "yes"
        else:
            rec["written"] = "NO"
        rows.append(rec)

    with open("/tmp/mig13-summary.tsv", "w", encoding="utf-8") as f:
        cols = ["name", "cls", "ext", "text_edited", "receipt_dir", "answer", "hash_ok",
                "before_eq_after", "expected_source", "pin", "fresh_rc", "fresh_answers",
                "side_copy", "written", "verdict", "tsv_new", "flags"]
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r.get(c, "")) for c in cols) + "\n")

    n37 = sum(1 for r in rows if any(r["name"] == k for k, _ in K37))
    n65 = len(red)
    written = sum(1 for r in rows if r.get("written") == "yes")
    flagged = sum(1 for r in rows if r.get("flags"))
    print("rows in scope: %d (37 K4 + %d RED-CHANGED = %d)" % (n37 + n65, n65, n37 + n65))
    print("files written: %d; rows flagged: %d" % (written, flagged))
    for r in rows:
        if r.get("flags"):
            print("FLAG %s: %s" % (r["name"], "; ".join(r["flags"])))


if __name__ == "__main__":
    main()
