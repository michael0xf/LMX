"""Assign each author-set record to the port step (P0-SCOPE, steps 2 to 5) it needs.

usage: python -I -B steps_map.py REPO_ROOT

Reads tracked inputs only: tests/parser/current/expectations.json and its sources, author-set/index.tsv and
author-set/reference.txt (the comparison, and the former message of each refused source), parser-port/definitions.tsv
and parser-port/diagnostics-calls.tsv (the definition that emits each former diagnostic, with its step). Writes
steps.tsv beside this script and prints the counts and the records that no rule places.

The rules (lead's decisions of 7 December; steps.tsv column reason):

- A record that expects a tree is at the latest step of the constructs in its source (CONSTRUCT_STEP).
- A record that differs or is V is at the latest of the step that resolves its cause (CAUSE_STEP) and the latest step
  of its constructs (the latest-step rule of the lead, 8 December). When that step is later than the cause step, the
  grounding says which step resolves the cause.
- A refusal record is at the later of two steps (rule R):
  (a) the step of the definition that emits its expected diagnostic: the former call sites with the code and the
      former message (diagnostics-calls.tsv). One call site gives its step. Several call sites: when they give the same
      final step (see b), the choice does not matter; otherwise the construct at the error position chooses the call
      site: an error inside disabled text (a `%` item and its vertical body, grammar 2.7) chooses the definition that
      reads disabled text (DISABLED_READERS); an error in enabled text chooses the other one;
  (b) the latest step of the constructs that stand strictly before the error position. Constructs after the position
      do not count, because the parse stops there.
  The record is at max(a, b). A refusal that no rule places is listed as unclear with its reason.
- A record that is not a P0 tree is placed by its output mode (MIX at step 5, GRAPH at step 6). PARTS and WAIT (reading
  in parts) are step 3, or the latest step of the constructs of their source when that is later (Opus, 7 December).
- A record at step 4 whose source has a ( or [ form that closes on a later line is step 5: a nested document, which
  parse_group and parse_nested read (P0-SCOPE 3.3, step 5). A form that is never closed does not count; its refusal
  stays at step 4 (rule R).
- A refusal at the opener of an unclosed form is placed by rule R, and its note gives the step with the constructs to
  the end of the source: the former parse read that form to the end, so the premise of rule R does not hold for it.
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
    "A": (4, "lm_p0_parse_fields_until_with_layout (step 4, rewritten): sets LM_P0_FRAME_ASSIGN; := is an atom "
             "(PORT decision 1)"),
    "B": (4, "3.4 type_head, type_base_follows (step 4): a bare @ is read as the head @ with its body"),
    "P": (4, "lm_p0_lower_types* (deleted, step -): the former lowering is not ported; the written head @ and int stay"),
    "R": (3, "lm_p0_trailer_role (step 3, rewritten): trailer roles removed, end and return are ordinary nodes"),
    "V13A": (3, "D107 lm_p0_parse_stream_step (step 3, rewritten): a level decrease needs no tail cutter"),
    "V13B": (3, "D083 lm_p0_stream_apply_item_event (step 3, rewritten): the tail-cutter target rule is dropped"),
    "C": (4, "3.7 separators (step 4): a comma separates expressions; the author decides the grouping"),
    "D": (4, "3.1 depth_designator (step 4): `.(E)` is a field of its own (the author's decision of 8 December); the "
             "former P0 gave the depth to the following call and the group as a sibling field"),
}

LISTED_MODES = {"MIX": 5, "GRAPH-BEFORE-BEGIN": 6, "GRAPH-PARTS": 6}

# The definitions that read the text of a disabled item: lm_p0_disabled_state_accept_event (step 5) calls the
# validator for item events of a disabled item, and the disabled marker branch (former p0_parser.lm2 line 7057) calls it
# for the header text. Their names are the call-site names of diagnostics-calls.tsv.
DISABLED_READERS = {"lm_p0_validate_disabled_item_text", "lm_p0_disabled_state_accept_event",
                    "lm_p0_disabled_scan_run"}


def scan_constructs(text):
    """Return the constructs of a source as (kind, line, column) occurrences; lines and columns are 1-based.

    Mix marks belong to double-quoted strings only (grammar 2.8.3); a character literal in single quotes and an exact
    identifier in backquotes are content (records 105 and 117).
    """
    lines = text.split("\n")
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line) + 1)

    def at(index):
        line = max(k for k in range(len(starts)) if starts[k] <= index)
        return line + 1, index - starts[line] + 1

    occ = []
    nonblank = [k for k, line in enumerate(lines) if line.strip()]
    if len(nonblank) >= 2:
        for k in range(nonblank[0] + 1, nonblank[-1]):
            if not lines[k].strip():
                occ.append(("blank", k + 1, 1))
    for k, line in enumerate(lines, 1):
        if not line.strip():
            continue
        first = len(line) - len(line.lstrip(" \t")) + 1
        if line[0] in " \t":
            occ.append(("indent", k, 1))
        if re.match(r"[ \t]*-{3,80}(?=[ \t#]|$)", line):
            occ.append(("dash_fence", k, first))
        if re.match(r"[ \t]*\.+[ \t]*(#.*)?$", line):
            occ.append(("level_dot", k, first))
        if re.match(r"[ \t]*(end|until|return)(?=[ \t:]|$)", line):
            occ.append(("closure_word", k, first))
        if re.match(r"={3,80}[ \t]*$", line):
            occ.append(("block_text", k, 1))
        if re.match(r"\*{3,80}[ \t]*$", line):
            occ.append(("raw_comment", k, 1))
        if line.lstrip(" \t").startswith("%"):
            occ.append(("disabled", k, first))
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
            occ.append(("comment", *at(i)))
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c in "\"'":
            run = 1
            while i + run < n and text[i + run] == c:
                run += 1
            if run >= 3:
                occ.append(("raw_quote", *at(i)))
                end = n
                k = i + run
                while True:
                    k = text.find(c * run, k)
                    if k < 0:
                        break
                    if (k == 0 or text[k - 1] != c) and (k + run >= n or text[k + run] != c):
                        end = k + run
                        break
                    k += run
                for m in (range(i + run, end - run if end < n else n) if c == '"' else ()):
                    if text[m] in "{}":
                        occ.append(("mix", *at(m)))
                i = end
                line_start = False
                continue
            occ.append(("quote", *at(i)))
            j = i + 1
            while j < n and text[j] != c and text[j] != "\n":
                if text[j] == "\\":
                    j += 1
                j += 1
            for m in (range(i, min(j + 1, n)) if c == '"' else ()):
                if text[m] in "{}":
                    occ.append(("mix", *at(m)))
            i = j + 1
            line_start = False
            continue
        if c == "`":
            j = text.find("`", i + 1)
            nl = text.find("\n", i + 1)
            if j < 0 or (0 <= nl < j):
                j = i
            occ.append(("backquote", *at(i)))
            i = j + 1
            line_start = False
            continue
        if c in "{}":
            occ.append(("mix", *at(i)))
        elif c == "%":
            if not line_start:
                occ.append(("operator", *at(i)))
        elif c == ":":
            occ.append(("colon", *at(i)))
        elif c in "()":
            occ.append(("paren", *at(i)))
        elif c in "[]":
            occ.append(("bracket", *at(i)))
        elif c in ",;":
            occ.append(("separator", *at(i)))
        elif c == "@":
            occ.append(("at", *at(i)))
        elif c == "?":
            occ.append(("question", *at(i)))
        elif c == "\\":
            occ.append(("backslash", *at(i)))
        elif c == ".":
            prev = text[i - 1] if i > 0 else " "
            nxt = text[i + 1] if i + 1 < n else " "
            if nxt == "(":
                occ.append(("depth", *at(i)))
            elif (prev.isalpha() or prev == "_") and (nxt.isalpha() or nxt == "_"):
                occ.append(("dot", *at(i)))
        elif c in "+*/<>=!&|^~":
            occ.append(("operator", *at(i)))
        elif c == "-":
            prev = text[i - 1] if i > 0 else " "
            nxt = text[i + 1] if i + 1 < n else " "
            if nxt == " " or prev.isalnum() or prev in ")]_":
                occ.append(("operator", *at(i)))
        line_start = False
        i += 1
    return occ


def disabled_lines(lines):
    """The lines of disabled items: a `%` after indentation, its vertical body (more indented lines), and blank lines
    inside that span (grammar 2.7)."""
    found = set()
    open_indent = None
    for k, line in enumerate(lines, 1):
        if not line.strip():
            if open_indent is not None:
                found.add(k)
            continue
        indent = len(line) - len(line.lstrip(" \t"))
        if open_indent is not None and indent <= open_indent:
            open_indent = None
        if open_indent is None and line.lstrip(" \t").startswith("%"):
            open_indent = indent
        if open_indent is not None:
            found.add(k)
    return found


def closed_multiline_form(text):
    """Whether a ( or [ form of a source closes on a later line. Strings, character constants and # comments are skipped.
    A form that is never closed does not count: its refusal stays at step 4."""
    stack = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "#":
            while i < n and text[i] not in "\r\n":
                i += 1
            continue
        if c in "\"'" and text[i:i + 3] == c * 3:
            run = 3
            while i + run < n and text[i + run] == c:
                run += 1
            end = text.find(c * run, i + run)
            i = n if end < 0 else end + run
            continue
        if c in "\"'`":
            i += 1
            while i < n and text[i] not in "\r\n":
                if text[i] == "\\" and c != "`":
                    i += 2
                    continue
                if text[i] == c:
                    i += 1
                    break
                i += 1
            continue
        if c in "([{":
            stack.append((c, i))
        elif c in ")]}" and stack:
            opener, start = stack.pop()
            if opener + c in ("()", "[]") and "\n" in text[start:i]:
                return True
        i += 1
    return False


def step_of_kind(kind):
    return CONSTRUCT_STEP[kind][0] if kind in CONSTRUCT_STEP else 2


def latest_step(occ):
    return max(((step_of_kind(k), k) for k, _, _ in occ), default=(2, ""))


def latest_before(occ, line, column):
    """The latest construct strictly before (line, column). Constructs after the position do not count."""
    return max(((step_of_kind(k), k) for k, l, c in occ if (l, c) < (line, column)), default=(2, ""))


def norm_message(text):
    return re.sub(r"%[-+ #0]*\d*(\.\d+)?(hh|h|ll|l|z|j|t|L)?[a-zA-Z]|\d+", "N", text)


def place_refusal(calls, code, message, line, column, occ, text_lines, disabled):
    """Rule R for one refusal: returns (step or None, detail, premise note)."""
    if message is None:
        cands = [c for c in calls if c["code"] == code]
        scope = f"code {code} (the former message is not in the reference set)"
    else:
        cands = [c for c in calls if c["code"] == code and norm_message(c["message"]) == norm_message(message)]
        scope = f"code {code} with this former message"
    if not cands:
        return None, f"no former call site for {scope}", ""
    if any(c["step"] == "-" for c in cands):
        return None, "the emitting former definition is deleted (step -)", ""
    lb, lb_kind = latest_before(occ, line, column)
    names = "; ".join(f"{c['id']} {c['definition']} (step {c['step']})" for c in cands)
    finals = sorted({max(int(c["step"]), lb) for c in cands})
    if len(finals) == 1:
        chosen = cands
        how = f"every call site of {scope} gives the same final step"
    else:
        in_disabled = line in disabled
        where = "disabled text" if in_disabled else "enabled text"
        chosen = [c for c in cands if (c["definition"] in DISABLED_READERS) == in_disabled]
        if len(chosen) != 1:
            return None, f"{names}: final steps {finals}; the error is in {where} and does not choose one", ""
        how = f"the error is in {where}, which chooses {chosen[0]['definition']}"
    call_step = max(int(c["step"]) for c in chosen)
    final = max(call_step, lb)
    detail = (f"{how} ({names}); latest construct before the error: step {lb}"
              + (f" ({lb_kind})" if lb_kind else "") + f"; rule R gives {final}")
    char = text_lines[line - 1][column - 1] if 1 <= line <= len(text_lines) and 1 <= column <= len(text_lines[line - 1]) else ""
    note = ""
    if char and char in "([{" and message and re.search(r"unclosed", message):
        alt = max(call_step, max((step_of_kind(k) for k, _, _ in occ), default=2))
        note = (f"premise doubtful: the error is at the opener {char!r} of an unclosed form, which the former parse read "
                f"to the end of the source; with the constructs to the end the step would be {alt}")
    return final, detail, note


# Records the lead moved by hand, with the step, the grounding and the reason written to steps.tsv (8 December).
LEAD_STEP_MOVES = {
    103: ("5",
          "3.3 parse_group, parse_nested: the group ( closes on line 3 of its source, but a } inside it is lost, so the "
          "closed-form rule does not count it; the source is a nested document",
          "a lost brace inside a multi-line group: the group closes on a later line (lead's decision, 8 December)"),
    267: ("4",
          "3.2 find_colon (the colon of a short form): a colon needs a head, and a depth Frame `.(0)` cannot head another "
          "Frame (docs/spec/OPERATOR_DEPTH.en.md section 1)",
          "line 6 `a .(0): f()`: a colon with no head is refused, code 6 at the colon (Opus, 8 December); the former P0 "
          "printed `:=` from the deleted depth code, so the former definition is deleted"),
    425: ("4",
          "5.7 and BRACKET_SUBPARSER section 2: `[+ -]` has no compact configuration after `+`, so it is an ordinary square "
          "group, which the step-4 parser reads as a Structure; the depth modifier is a field (grammar 5.6)",
          "ordinary square group after the depth field (Opus, 8 December; record 425 is not a compact operation)"),
}


def main(root):
    base = root / "lmx-dev/redesign/haiku/parser-port"
    author = base / "author-set"
    calls = list(csv.DictReader((base / "diagnostics-calls.tsv").open(encoding="utf-8"), delimiter="\t"))
    # The blank-line message is written by c.snprintf, not by lm_p0_set_diagnostic: p0_parser.lm2:6597 inside
    # lm_p0_stream_apply_blank (definitions.tsv: step 3, group 3.2). The other snprintf (line 1086) is the setter.
    calls.append({"id": "S001", "code": "5", "definition": "lm_p0_stream_apply_blank", "step": "3",
                  "label": "carried", "group": "3.2", "line": "6597",
                  "message": "blank line inside an unclosed form (the opening delimiter is at %zu:%zu)"})
    expect_text = (root / "tests/parser/current/expectations.json").read_text(encoding="utf-8")
    records = json.loads(expect_text)
    path_lines = [k + 1 for k, line in enumerate(expect_text.splitlines()) if re.match(r'\s*"path":', line)]
    index = {int(r[1]): r for r in
             (l.split("\t") for l in (author / "index.tsv").read_text(encoding="utf-8").splitlines()[1:])}
    reference = (author / "reference.txt").read_text(encoding="utf-8")
    former_message = {}
    for block in re.split(r"^=== ", reference, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        m = re.search(r"^P0 parse error (\d+) at (\d+):(\d+): (.*)$", body, re.M)
        if m:
            former_message[head.split(" | ")[0]] = m.group(4)
    cache = {}

    def source_of(path):
        if path not in cache:
            text = (root / path).read_text(encoding="utf-8", errors="replace")
            lines = text.split("\n")
            cache[path] = (scan_constructs(text), lines, disabled_lines(lines))
        return cache[path]

    rows, counts, unclear, premise = [], {}, [], []
    for number, record in enumerate(records):
        path = record["path"]
        row = index.get(number)
        comparison = row[4] if row else "outside-set"
        labels = row[5] if row else ""
        kind = row[3] if row else ""
        occ, text_lines, disabled = source_of(path) if (root / path).exists() else ([], [], set())
        latest, latest_kind = latest_step(occ)
        constructs = ",".join(sorted({k for k, _, _ in occ}))
        grounding, reason = "", ""
        if comparison == "outside-set" and record["exit"] != 1:
            step, reason = "unclear", "outside tests/parser/current (imported path); not in the reference set"
        elif comparison == "not-p0" and kind in LISTED_MODES:
            step = str(LISTED_MODES[kind])
            reason = f"output mode {kind}, not a P0 tree"
        elif comparison in ("not-p0", "empty") and kind in ("PARTS", "WAIT"):
            # reading in parts is step 3 (STEP2-PLAN section 6, P0-SCOPE); a construct of the source may need a later step
            step = str(max(3, latest))
            grounding = (f"reading in parts is step 3 (STEP2-PLAN section 6); the latest construct of the source is step "
                         f"{latest}" + (f" ({latest_kind})" if latest_kind else ""))
            reason = f"output mode {kind}: reading in parts; the latest-step rule"
        elif comparison == "refused-ok" or (record["exit"] == 1 and "diagnostic" in record):
            m = re.match(r"^(\d+)@(\d+):(\d+)$", record.get("diagnostic", ""))
            if not m:
                step, reason = "unclear", "the expected diagnostic has no position"
            else:
                code, line, column = m.group(1), int(m.group(2)), int(m.group(3))
                placed, detail, note = place_refusal(calls, code, former_message.get(path), line, column, occ,
                                                     text_lines, disabled)
                if placed is None:
                    step, reason = "unclear", detail
                else:
                    step, grounding, reason = str(placed), detail, "refusal placed by rule R"
                    if note:
                        reason += "; " + note
                        premise.append((number, path.split("/")[-1], note))
        elif comparison in ("differs", "V"):
            causes = []
            if comparison == "V":
                causes.append("V13A" if "source level decrease" in former_message.get(path, "") else "V13B")
            else:
                causes = [label for label in labels.split("+") if label in ("A", "B", "P", "R", "C", "D")]
            steps_cause = [CAUSE_STEP[c][0] for c in causes if c in CAUSE_STEP]
            cause_step = max(steps_cause) if steps_cause else None
            # the latest-step rule of the lead (8 December): a record is at the latest step it needs
            step = str(max(cause_step, latest)) if cause_step is not None else "unclear"
            grounding = "; ".join(f"{c}: {CAUSE_STEP[c][1]}" for c in causes if c in CAUSE_STEP)
            if cause_step is not None and int(step) > cause_step:
                grounding = f"step {cause_step} resolves the cause ({'+'.join(causes)}); " + grounding
            reason = "cause " + "+".join(causes)
            if "C" in causes:
                reason += " (comma decided by the author on 8 December; the former P0 does not wrap the comma part)"
        elif comparison == "outside-set":
            step, reason = "unclear", "outside tests/parser/current (imported path); not in the reference set"
        else:  # equal
            step = str(latest)
            grounding = CONSTRUCT_STEP[latest_kind][1] if latest_kind else ""
        if step == "4" and closed_multiline_form("\n".join(text_lines)):
            step = "5"
            nested = ("3.3 parse_group, parse_nested: a ( or [ form closes on a later line, so the source is a nested "
                      "document")
            grounding = f"{nested}; {grounding}" if grounding else nested
            reason = "nested document: parse_group and parse_nested (P0-SCOPE 3.3, step 5)"
        if number in LEAD_STEP_MOVES:
            step, grounding, reason = LEAD_STEP_MOVES[number]
        if step == "unclear":
            unclear.append((path, number, reason))
        counts[(comparison, step)] = counts.get((comparison, step), 0) + 1
        rows.append([path, str(number), str(path_lines[number]), str(record["exit"]), comparison, kind, step,
                     str(latest), constructs, labels, grounding, reason])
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
    for path, number, reason in unclear:
        print(f"  UNCLEAR rec {number} {path.split('/')[-1]}: {reason}")
    print("premise doubtful:", len(premise))
    for number, name, note in premise:
        print(f"  PREMISE rec {number} {name}: {note}")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
