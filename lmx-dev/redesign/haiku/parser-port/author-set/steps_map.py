"""Assign each author-set record to the port step (P0-SCOPE, steps 2 to 5) it needs.

usage: python -I -B steps_map.py REPO_ROOT

Reads tracked inputs only: tests/parser/current/expectations.json and its sources, author-set/index.tsv and
author-set/reference.txt (comparison, and the former diagnostic of each refused source), parser-port/definitions.tsv
(the step of each P0-SCOPE definition) and parser-port/diagnostics-calls.tsv (the definition that raises each former
diagnostic). Writes steps.tsv beside this script and prints the counts.

A record needs the latest step of the constructs in its source (CONSTRUCT_STEP); each construct is grounded in the
definitions named there. A refused record is at the step of the former call that raises its diagnostic (a call that
needs a `%` item or a mix mark is only a candidate when the source has one). A record that differs, or is V, is at
the step that resolves its cause (CAUSE_STEP), grounded in the former definitions named there.
"""
import csv
import json
import pathlib
import re
import sys

CONSTRUCT_STEP = {
    "mix": (5, "3.3 parse_nested, mark_document_fields; 3.5 scan_brace_mark_unchecked, scan_string_marks"),
    "disabled": (5, "3.5 disabled_scan_run, disabled_state_accept_event"),
    "colon": (4, "3.2 find_colon, scan_head"),
    "paren": (4, "3.3 find_matching_paren"),
    "bracket": (4, "3.4 index_content, type_head"),
    "separator": (4, "3.7 group_segments, segment_standalone"),
    "at": (4, "3.4 type_head, append_prefix_group"),
    "question": (4, "3.2 source_has_question, check_conditionals_structure"),
    "depth": (4, "3.1 depth_designator"),
    "dot": (4, "3.1 dot_operator_at"),
    "operator": (4, "3.1 head_ends_operator"),
    "backslash": (4, "PORT.md step 2 decision 4 (attached path p\\field); read by the step 4 heads"),
    "backquote": (4, "3.1 scan_quoted, require_quoted_token_boundary"),
    "quote": (4, "3.1 scan_quoted, scan_python_string (value)"),
    "raw_quote": (4, "3.1 scan_python_string (value); find_python_string_end, quote_run (step 3 skip)"),
    "block_text": (3, "3.1 match_block_string_fence_line, scan_block_string_event"),
    "comment": (3, "3.5 trim_trailing_line_comment"),
    "raw_comment": (3, "3.5 scan_raw_comment_block"),
    "dash_fence": (3, "3.2 dash_fence_status, validate_dash_fence_line"),
    "level_dot": (3, "3.2 level_dot_at"),
    "indent": (3, "3.2 indent_stack_push, stream_apply_event"),
    "blank": (3, "3.2 stream_apply_blank, blank_after_open_pair"),
    "closure_word": (3, "3.8 trailer_role (rewritten); end, until and return are ordinary heads"),
}

CAUSE_STEP = {
    "A": (4, "lm_p0_parse_fields_until_with_layout (step 4, rewritten): sets LM_P0_FRAME_ASSIGN; := is an atom (PORT decision 1)"),
    "B": (4, "3.4 type_head, type_base_follows (step 4): a bare @ is read as the head @ with its body"),
    "P": (4, "lm_p0_lower_types* (deleted, step -): the former lowering is not ported; the written head @ and int stay"),
    "R": (3, "lm_p0_trailer_role (step 3, rewritten): trailer roles removed, end and return are ordinary nodes"),
    "V13A": (3, "D107 lm_p0_parse_stream_step (step 3, rewritten): level decrease needs no tail cutter"),
    "V13B": (3, "D083 lm_p0_stream_apply_item_event (step 3, rewritten): tail-cutter target rule dropped"),
    "C": (4, "3.7 separators (step 4): a comma separates expressions; the author decides the grouping"),
}

LISTED_MODES = {"MIX": 5, "GRAPH-BEFORE-BEGIN": 6, "GRAPH-PARTS": 6}


def scan_constructs(text):
    found = set()
    lines = text.split("\n")
    nonblank = [k for k, line in enumerate(lines) if line.strip()]
    if len(nonblank) >= 2 and any(not lines[k].strip() for k in range(nonblank[0] + 1, nonblank[-1])):
        found.add("blank")
    for line in lines:
        if not line.strip():
            continue
        if line[0] in " \t":
            found.add("indent")
        if re.match(r"[ \t]*-{3,80}(?=[ \t#]|$)", line):
            found.add("dash_fence")
        if re.match(r"[ \t]*\.+[ \t]*(#.*)?$", line):
            found.add("level_dot")
        if re.match(r"[ \t]*(end|until|return)(?=[ \t:]|$)", line):
            found.add("closure_word")
        if re.match(r"={3,80}[ \t]*$", line):
            found.add("block_text")
        if re.match(r"\*{3,80}[ \t]*$", line):
            found.add("raw_comment")
    n = len(text)
    i = 0
    line_start = True
    while i < n:
        c = text[i]
        if c == "\n":
            line_start = True
            i += 1
            continue
        if c in " \t":
            i += 1
            continue
        if c == "#":
            found.add("comment")
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == '"':
            run = 1
            while i + run < n and text[i + run] == '"':
                run += 1
            if run >= 3:
                k = i + run
                end = n
                while True:
                    k = text.find('"' * run, k)
                    if k < 0:
                        break
                    if (k == 0 or text[k - 1] != '"') and (k + run >= n or text[k + run] != '"'):
                        end = k + run
                        break
                    k += run
                body = text[i + run:end - run if end < n else n]
                found.add("raw_quote")
                if "{" in body or "}" in body:
                    found.add("mix")
                i = end
                line_start = False
                continue
            j = i + 1
            while j < n and text[j] != '"' and text[j] != "\n":
                if text[j] == "\\":
                    j += 1
                j += 1
            found.add("quote")
            if "{" in text[i:j] or "}" in text[i:j]:
                found.add("mix")
            i = j + 1
            line_start = False
            continue
        if c == "'":
            j = i + 1
            while j < n and text[j] != "'" and text[j] != "\n":
                j += 1
            found.add("quote")
            i = j + 1
            line_start = False
            continue
        if c == "`":
            j = text.find("`", i + 1)
            nl = text.find("\n", i + 1)
            if j < 0 or (0 <= nl < j):
                j = i
            found.add("backquote")
            i = j + 1
            line_start = False
            continue
        if c in "{}":
            found.add("mix")
        elif c == "%":
            found.add("disabled" if line_start else "operator")
        elif c == ":":
            found.add("colon")
        elif c == "(" or c == ")":
            found.add("paren")
        elif c == "[" or c == "]":
            found.add("bracket")
        elif c == "," or c == ";":
            found.add("separator")
        elif c == "@":
            found.add("at")
        elif c == "?":
            found.add("question")
        elif c == "\\":
            found.add("backslash")
        elif c == ".":
            prev = text[i - 1] if i > 0 else " "
            nxt = text[i + 1] if i + 1 < n else " "
            if nxt == "(":
                found.add("depth")
            elif (prev.isalpha() or prev == "_") and (nxt.isalpha() or nxt == "_"):
                found.add("dot")
        elif c in "+*/<>=!&|^~":
            found.add("operator")
        elif c == "-":
            prev = text[i - 1] if i > 0 else " "
            nxt = text[i + 1] if i + 1 < n else " "
            if nxt == " " or prev.isalnum() or prev in ")]_":
                found.add("operator")
        line_start = False
        i += 1
    return found


def step_of(constructs):
    steps = [(CONSTRUCT_STEP[c][0], c) for c in constructs if c in CONSTRUCT_STEP]
    if not steps:
        return 2, ""
    best = max(steps)
    return best[0], best[1]


def norm_message(text):
    return re.sub(r"%[-+ #0]*\d*(\.\d+)?(hh|h|ll|l|z|j|t|L)?[a-zA-Z]|\d+", "N", text)


def main(root):
    base = root / "lmx-dev/redesign/haiku/parser-port"
    author = base / "author-set"
    defs = list(csv.DictReader((base / "definitions.tsv").open(encoding="utf-8"), delimiter="\t"))
    calls = list(csv.DictReader((base / "diagnostics-calls.tsv").open(encoding="utf-8"), delimiter="\t"))
    # The blank-line message is written by c.snprintf, not by lm_p0_set_diagnostic: p0_parser.lm2:6597 inside
    # lm_p0_stream_apply_blank (definitions.tsv: step 3, group 3.2). The other snprintf (line 1086) is the setter.
    calls.append({"id": "S001", "code": "5", "definition": "lm_p0_stream_apply_blank", "step": "3",
                  "label": "carried", "group": "3.2", "line": "6597",
                  "message": "blank line inside an unclosed form (the opening delimiter is at %zu:%zu)"})
    expect_text = (root / "tests/parser/current/expectations.json").read_text(encoding="utf-8")
    records = json.loads(expect_text)
    path_lines = [k + 1 for k, line in enumerate(expect_text.splitlines()) if re.match(r'\s*"path":', line)]
    index = {int(r[1]): r for r in (l.split("\t") for l in (author / "index.tsv").read_text(encoding="utf-8").splitlines()[1:])}
    reference = (author / "reference.txt").read_text(encoding="utf-8")
    former_diag = {}
    for block in re.split(r"^=== ", reference, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        m = re.search(r"^P0 parse error (\d+) at (\d+):(\d+): (.*)$", body, re.M)
        if m:
            former_diag[head.split(" | ")[0]] = (m.group(1), m.group(4))
    by_message = {}
    for c in calls:
        by_message.setdefault((c["code"], norm_message(c["message"])), []).append(c)
    sources = {}

    def source_constructs(path):
        if path not in sources:
            sources[path] = scan_constructs((root / path).read_text(encoding="utf-8", errors="replace"))
        return sources[path]

    rows, counts, unclear = [], {}, []
    for number, record in enumerate(records):
        path = record["path"]
        name = path.split("/")[-1]
        row = index.get(number)
        comparison = row[4] if row else "outside-set"
        labels = row[5] if row else ""
        kind = row[3] if row else ""
        constructs = source_constructs(path) if (root / path).exists() else set()
        latest, latest_by = step_of(constructs)
        grounding, reason = "", ""
        if comparison == "outside-set":
            step, reason = "unclear", "outside tests/parser/current (imported path); not in the reference set"
        elif comparison == "not-p0":
            if kind in LISTED_MODES:
                step = str(LISTED_MODES[kind])
                reason = f"output mode {kind}, not a P0 tree"
            else:
                step, reason = "unclear", f"output mode {kind}: reading in parts, STEPS section 3 question 5 is open"
        elif comparison == "refused-ok":
            code, message = former_diag.get(path, ("", ""))
            candidates = []
            for call in by_message.get((code, norm_message(message)), []):
                needs = {"disabled"} if "disabled" in call["definition"] else set()
                if "mix" in call["definition"] or "mark" in call["definition"]:
                    needs = {"mix"}
                if needs <= constructs:
                    candidates.append(call)
            steps_found = sorted({call["step"] for call in candidates})
            if len(steps_found) == 1:
                step = steps_found[0]
                grounding = "; ".join(f"{c['id']} {c['definition']} ({c['label']})" for c in candidates)
            elif not steps_found:
                step, reason = "unclear", f"no former call matches code {code} with this message"
            else:
                step = "unclear"
                reason = f"several former call sites with this message at steps {steps_found}"
            if step != "unclear" and latest > int(step):
                reason = f"refused at step {step}; the source also uses a step {latest} construct ({latest_by})"
                step = "unclear"
        elif comparison in ("differs", "V"):
            causes = []
            if comparison == "V":
                code, message = former_diag.get(path, ("", ""))
                key = "V13A" if "source level decrease" in message else "V13B"
                causes.append(key)
            else:
                for label in labels.split("+"):
                    if label in ("A", "B", "P", "R"):
                        causes.append(label)
                    if label == "C":
                        causes.append("C")
            steps_cause = [CAUSE_STEP[c][0] for c in causes if c in CAUSE_STEP]
            step = str(max(steps_cause)) if steps_cause else "unclear"
            grounding = "; ".join(f"{c}: {CAUSE_STEP[c][1]}" for c in causes if c in CAUSE_STEP)
            reason = "cause " + "+".join(causes)
            if "C" in causes:
                reason += " (comma record: waiting for the author)"
        else:  # equal
            step = str(latest)
            grounding = latest_by and CONSTRUCT_STEP[latest_by][1]
        if step == "unclear":
            unclear.append((path, number, reason))
        key = (comparison, step)
        counts[key] = counts.get(key, 0) + 1
        rows.append([path, str(number), str(path_lines[number]), str(record["exit"]), comparison, kind, step,
                     str(latest), ",".join(sorted(constructs)), labels, grounding, reason])
    out = author / "steps.tsv"
    with open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("path\trecord\texpectation_line\texit\tcomparison\tkind\tstep\tlatest_construct_step\t"
                     "constructs\tcauses\tgrounding\treason\n")
        for row in rows:
            handle.write("\t".join(row) + "\n")
    print("records:", len(rows))
    for key in sorted(counts):
        print(f"  {key[0]:12} step {key[1]:8} {counts[key]}")
    print("unclear:", len(unclear))


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
