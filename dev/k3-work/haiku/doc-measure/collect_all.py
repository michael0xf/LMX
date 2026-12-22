"""Haiku: the ```lmx blocks of every html/**/*.en.md page that holds them, except the grammar and the semantics (their table is
DOC-EXAMPLES-20261222.md). The same checker as check_doc_examples answers them: tools/lmx_dev/doc_examples.check, which takes the machine
slot of the service. Read-only: nothing under html/ is changed, and no block is changed.

Usage (repository venv):  .venv/lmx-dev/Scripts/python.exe -I -B collect_all.py RAW_JSON TABLE_MD
RAW_JSON goes to scratch (the raw answers); TABLE_MD is the table, written in the author's language of the report.
"""
import json
import pathlib
import re
import sys
import time

ROOT = pathlib.Path("C:/Nyasha_Planet/LMX")
RAW, TABLE = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import doc_examples, native_syntax  # noqa: E402

SKIP = {"html/LMX_grammar.en.md", "html/LMX_semantics.en.md"}
NOT_WRITTEN_PREFIX = "form not written yet: "
ERROR_WORD = re.compile(r"\b(error|errors|invalid|refuse[sd]?|reject\w*|illegal|not allowed|must not|not valid)\b", re.I)
MARKER = re.compile(r"\b(Python|JavaScript|TypeScript|C\+\+|Java|Rust|Haskell|Ruby|Lua|Perl|PHP|legacy|deprecated|obsolete|"
                    r"old notation|older notation|previous notation|lm1|L1)\b")


def pages():
    """The pages with ```lmx blocks, the largest first: (bytes, relative name, blocks)."""
    found = []
    for path in ROOT.joinpath("html").rglob("*.en.md"):
        rel = path.relative_to(ROOT).as_posix()
        if rel in SKIP:
            continue
        text = path.read_text(encoding="utf-8-sig")
        count = sum(1 for b in doc_examples.blocks(text, rel) if b["language"] == "lmx" and b["closed"])
        if count:
            found.append((path.stat().st_size, rel, count))
    return sorted(found, reverse=True)


def collect(names):
    """Every window of the checker over the named pages, in their order; a window the machine does not give now is retried."""
    items, meta, offset, retries = [], [], 0, 0
    while True:
        answer = doc_examples.check(ROOT, names, offset, 1000)
        if answer.get("execution") != "completed":
            retries += 1
            meta.append({"offset": offset, "execution": answer.get("execution"), "reason": answer.get("reason")})
            if retries > 30:
                raise SystemExit("the machine did not give a slot for an hour: " + str(answer.get("reason")))
            time.sleep(120)
            continue
        items.extend(answer["items"])
        meta.append({"offset": offset, "total": answer["total"], "count": len(answer["items"]), "slot": answer.get("slot"),
                     "nativeSyntax": answer.get("nativeSyntax"), "unclosed": len(answer.get("unclosedFences", []))})
        if answer.get("nextOffset") is None:
            return items, meta
        offset = answer["nextOffset"]


def listed_messages():
    """The messages of the rows of tests/not-written.lm2, that is the first value of each row."""
    text = (ROOT / "lmx-dev/kernel-3/tests/not-written.lm2").read_text(encoding="utf-8")
    return set(re.findall(r'\("([^"]+)" "', text))


def prior_sentence(lines, line):
    """The last sentence of the nearest paragraph above the block (the block's fence is line - 1)."""
    i = line - 2
    while i >= 0 and (not lines[i].strip() or lines[i].lstrip().startswith("```")):
        i -= 1
    para = []
    while i >= 0 and lines[i].strip() and not lines[i].lstrip().startswith(("#", "```", "|", "<a ")):
        para.insert(0, lines[i].strip())
        i -= 1
    text = " ".join(para)
    return re.split(r"(?<=[.:!?])\s+", text)[-1] if text else ""


def page_opening(lines):
    """The title and the opening paragraph of a page, in the page's own words (fences, lists, tables and markup left out)."""
    title = next((ln[2:].strip() for ln in lines if ln.startswith("# ")), "")
    para, fenced = [], False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            fenced = not fenced
            if para:
                break
            continue
        if fenced or not ln.strip() or ln.startswith(("#", "<", "|", "-", "*", ">", "[")):
            if para:
                break
            continue
        para.append(ln.strip())
        if len(" ".join(para)) > 260:
            break
    return title, " ".join(para)[:260]


def marker_mentions(lines):
    """The lines outside fences that use a marker word of another language or an old notation, anywhere in the page."""
    found, fenced = [], False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced and MARKER.search(ln):
            found.append(" ".join(ln.split()))
    return found


def cell(text, width=120):
    text = " ".join(str(text).split()).replace("|", "\\|")
    return text if len(text) <= width else text[: width - 1] + "…"


def main():
    listing = pages()
    names = [rel for _, rel, _ in listing]
    items, meta = collect(names)
    RAW.parent.mkdir(parents=True, exist_ok=True)
    RAW.write_text(json.dumps({"pages": listing, "meta": meta, "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")

    listed = listed_messages()
    cache = {}

    def lines_of(rel):
        if rel not in cache:
            cache[rel] = (ROOT / rel).read_text(encoding="utf-8-sig").splitlines()
        return cache[rel]

    blocks = []
    for item in items:
        if item["language"] != "lmx":
            continue
        rel, line = item["file"], item["line"]
        lines = lines_of(rel)
        first = lines[line - 1] if 0 < line <= len(lines) else ""
        diag = item["diagnostics"][0] if item["diagnostics"] else {}
        place = f'{diag["line"]}:{diag["column"]}' if "line" in diag else ""
        status, message, kind = item["status"], "", ""
        if status == "accepted":
            answer = "accepted"
        elif status == "refused":
            answer, kind = "refused", "refused"
            message = diag.get("message", item.get("reason", ""))
        elif item.get("notWritten"):
            kind = "not written yet"
            message = diag.get("message", "")
            body = message[len(NOT_WRITTEN_PREFIX):] if message.startswith(NOT_WRITTEN_PREFIX) else message
            answer = "not written yet, listed" if body in listed else "not written yet, NOT listed"
        else:
            answer, kind = "unavailable", "unavailable"
            message = item.get("reason", "")
        prior = meant = ""
        if answer != "accepted":
            prior = prior_sentence(lines, line)
            meant = "yes (an error word in the sentence before)" if ERROR_WORD.search(prior) else "no"
        blocks.append({"file": rel, "line": line, "first": first, "answer": answer, "place": place, "message": message,
                       "kind": kind, "meant": meant, "prior": prior})

    per_page = {}
    for b in blocks:
        per_page.setdefault(b["file"], []).append(b)
    total = len(blocks)
    count = {k: sum(1 for b in blocks if b["answer"] == k) for k in
             ("accepted", "not written yet, listed", "not written yet, NOT listed", "refused", "unavailable")}

    out = []
    out.append("# DOC-EXAMPLES-ALL-20261222")
    out.append("")
    out.append("Haiku, 22 December 2026. The ```lmx blocks of every `html/**/*.en.md` page that holds them, except "
               "`html/LMX_grammar.en.md` and `html/LMX_semantics.en.md`, which are in `DOC-EXAMPLES-20261222.md`. "
               "The same checker as `check_doc_examples` answers every block (`tools/lmx_dev/doc_examples.check`, the native "
               "kernel-3 parser). Nothing is changed: no page and no block. The state of the checker: "
               f"{meta[0].get('nativeSyntax', {}).get('state', '?')}, binary sha256 "
               f"{str(meta[0].get('nativeSyntax', {}).get('binarySha256', '?'))[:12]}, source commit "
               f"{meta[0].get('nativeSyntax', {}).get('sourceCommit', '?')}, built "
               f"{meta[0].get('nativeSyntax', {}).get('builtAt', '?')}.")
    out.append("")
    out.append("«Not written yet, listed» means the message is a row of `lmx-dev/kernel-3/tests/not-written.lm2`; "
               "«NOT listed» is a message that the list does not hold. «Meant as an error» is judged by the sentence before "
               "the block: yes where it holds an error word, else no. The last column is the page's own first line that names "
               "another language or an old notation, if there is one.")
    out.append("")
    out.append(f"Pages: {len(listing)}; blocks: {total}; accepted {count['accepted']}; not written yet, listed "
               f"{count['not written yet, listed']}; not written yet, NOT listed {count['not written yet, NOT listed']}; "
               f"refused {count['refused']}; unavailable {count['unavailable']}.")
    out.append("")
    named = [rel for _, rel, _ in listing if MARKER.search(" ".join(page_opening(lines_of(rel))))]
    out.append("Pages whose title or opening paragraph names another language or an old notation: "
               + (", ".join(f"`{rel}`" for rel in named) if named else "none") + ".")
    out.append("")
    out.append("## 1. Pages (largest first)")
    out.append("")
    out.append("| page | bytes | blocks | accepted | not written, listed | not written, NOT listed | refused | body lines using a marker word | the page's title | the page's opening paragraph |")
    out.append("|---|---|---|---|---|---|---|---|---|---|")
    for size, rel, _ in listing:
        bl = per_page.get(rel, [])
        n = lambda answer: sum(1 for b in bl if b["answer"] == answer)  # noqa: E731
        title, opening = page_opening(lines_of(rel))
        mentions = len(marker_mentions(lines_of(rel)))
        out.append(f"| `{rel}` | {size} | {len(bl)} | {n('accepted')} | {n('not written yet, listed')} | "
                   f"{n('not written yet, NOT listed')} | {n('refused')} | {mentions} | {cell(title, 90)} | {cell(opening, 200)} |")
    out.append("")
    out.append("## 2. Refusals and forms not written yet, grouped by message")
    out.append("")
    out.append("| kind | message | blocks | pages | example (file:line) |")
    out.append("|---|---|---|---|---|")
    groups = {}
    for b in blocks:
        if b["answer"] in ("accepted", "unavailable"):
            continue
        groups.setdefault((b["kind"], b["message"]), []).append(b)
    for (kind, message), bl in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        pages_of = sorted({b["file"] for b in bl})
        example = f"`{bl[0]['file']}:{bl[0]['line']}`"
        out.append(f"| {kind} | {cell(message, 160)} | {len(bl)} | {len(pages_of)} | {example} |")
    out.append("")
    out.append("## 3. Every block, in page order (largest page first)")
    out.append("")
    out.append("| block (file:line of its first line) | first line | answer | place in the block | message | meant as an error | sentence before the block |")
    out.append("|---|---|---|---|---|---|---|")
    for size, rel, _ in listing:
        for b in per_page.get(rel, []):
            out.append(f"| `{rel}:{b['line']}` | `{cell(b['first'], 90)}` | {b['answer']} | {b['place']} | "
                       f"{cell(b['message'], 140)} | {b['meant']} | {cell(b['prior'], 160)} |")
    out.append("")
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    TABLE.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("pages", len(listing), "blocks", total, "accepted", count["accepted"], "listed", count["not written yet, listed"],
          "NOT listed", count["not written yet, NOT listed"], "refused", count["refused"], "unavailable", count["unavailable"])


if __name__ == "__main__":
    main()
