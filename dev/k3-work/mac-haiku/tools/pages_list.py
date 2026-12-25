# dev/k3-work/mac-haiku/tools/pages_list.py (mac-haiku, 24 December 2026): the list of what the site check opens, read from one commit
# of main. Each row: the kind of resource, its path under the site root (the same path on GitHub Pages, GitLab Pages and Bitbucket Pages),
# and the byte size and sha256 that git holds for that path at the commit. Picture references are read from the Markdown of each document
# and resolved against the document's folder, as the reader resolves them; a picture that the commit does not hold is listed as missing.
#
#   python3 -B dev/k3-work/mac-haiku/tools/pages_list.py <commit> <out TSV> [repo dir | svg base commit]
#
# Kinds: doc (a Markdown document the reader shows), static (a page opened as it is), image (a picture of a document), svg-new (every
# .svg the commit adds, checked by size on each site), anchor (an id the page must hold), reader (a page the reader opens, by its address).
import csv, hashlib, re, subprocess, sys

DOCS = [
    # id, reader address (under the site root), document path at the commit, anchors the reader must reach
    ("grammar_en", "html/read.html?doc=grammar&lang=en", "html/LMX_grammar.en.md", ["mix"]),
    ("grammar_ru", "html/read.html?doc=grammar&lang=ru", "html/LMX_grammar.ru.md", ["mix"]),
    ("semantics_en", "html/read.html?doc=semantics&lang=en", "html/LMX_semantics.en.md", ["mix", "grouping-and-evaluation"]),
    ("semantics_ru", "html/read.html?doc=semantics&lang=ru", "html/LMX_semantics.ru.md", ["mix", "grouping-and-evaluation"]),
    ("guide_en", "html/read.html?doc=guide&lang=en", "html/LMX_semantics_guide.en.md", []),
    ("guide_ru", "html/read.html?doc=guide&lang=ru", "html/LMX_semantics_guide.ru.md", []),
    ("operators_basic_en", "html/read.html?doc=html/operators/basic.en.md&lang=en", "html/operators/basic.en.md", ["operator-swap"]),
    ("operators_basic_ru", "html/read.html?doc=html/operators/basic.ru.md&lang=ru", "html/operators/basic.ru.md", ["operator-swap"]),
    ("pixels_en", "html/read.html?doc=html/reading/pixels.en.md&lang=en", "html/reading/pixels.en.md", ["reading-content"]),
    ("pixels_ru", "html/read.html?doc=html/reading/pixels.ru.md&lang=ru", "html/reading/pixels.ru.md", ["reading-content"]),
    ("video_frames_en", "html/read.html?doc=html/reading/video-frames.en.md&lang=en", "html/reading/video-frames.en.md", ["reading-content"]),
    ("video_frames_ru", "html/read.html?doc=html/reading/video-frames.ru.md&lang=ru", "html/reading/video-frames.ru.md", ["reading-content"]),
    ("arrays_lists_en", "html/read.html?doc=html/reading/arrays-lists.en.md&lang=en", "html/reading/arrays-lists.en.md", ["reading-content"]),
    ("arrays_lists_ru", "html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru", "html/reading/arrays-lists.ru.md", ["reading-content"]),
    ("textbook_ru", "html/read.html?doc=html/textbook/textbook.ru.md&lang=ru", "html/textbook/textbook.ru.md", []),
    ("commander_en", "html/read.html?doc=commander&lang=en", "html/commander.en.md", []),
    ("commander_ru", "html/read.html?doc=commander&lang=ru", "html/commander.ru.md", []),
]
STATIC = [("operators_page", "html/operators.html")]
IMAGE = re.compile(r'!\[[^\]]*\]\(([^)\s]+)')
IMG_TAG = re.compile(r'<img[^>]*\ssrc="([^"]+)"', re.I)


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, check=True).stdout


def resolve(doc_path, ref):
    """the path of a picture under the site root, resolved against the folder of the document"""
    ref = ref.split("#")[0].split("?")[0]
    base = doc_path.rsplit("/", 1)[0].split("/")
    parts = base + ref.split("/")
    out = []
    for p in parts:
        if p in ("", "."):
            continue
        if p == "..":
            if out:
                out.pop()
            continue
        out.append(p)
    return "/".join(out)


def main(argv):
    rev, out_path = argv[0], argv[1]
    repo = argv[2] if len(argv) > 2 else "/Users/mtk0xf/nyahska_planet/git/LMX"
    tree = set(git(repo, "ls-tree", "-r", "--name-only", rev).decode().split("\n"))
    rows = []

    def expect(path):
        data = git(repo, "cat-file", "blob", f"{rev}:{path}")
        return len(data), hashlib.sha256(data).hexdigest()

    for ident, address, doc, anchors in DOCS:
        size, sha = expect(doc)
        rows.append([ident, "doc", doc, address, size, sha, ""])
        text = git(repo, "show", f"{rev}:{doc}").decode("utf-8")
        for anchor in anchors:
            found = re.search(r'id="%s"|\{#%s\}|name="%s"' % (anchor, anchor, anchor), text) is not None
            rows.append([f"{ident}#{anchor}", "anchor", doc, f"{address}#{anchor}", "", "", "found" if found else "NOT IN THE SOURCE"])
        seen = set()
        for ref in IMAGE.findall(text) + IMG_TAG.findall(text):
            if ref.startswith(("http://", "https://", "data:")) or ref in seen:
                continue
            seen.add(ref)
            path = resolve(doc, ref)
            if path in tree:
                size, sha = expect(path)
                rows.append([f"{ident}:{ref}", "image", path, "", size, sha, ""])
            else:
                rows.append([f"{ident}:{ref}", "image", path, "", "", "", "MISSING IN THE COMMIT"])
    for ident, path in STATIC:
        size, sha = expect(path)
        rows.append([ident, "static", path, path, size, sha, ""])
    # the .svg files the commit adds, by size on each site
    svg_base = argv[3] if len(argv) > 3 else f"{rev}^"
    added = git(repo, "diff", "--name-only", "--diff-filter=A", svg_base, rev).decode().split("\n")
    for path in sorted(p for p in added if p.endswith(".svg")):
        size, sha = expect(path)
        rows.append([path, "svg-new", path, path, size, sha, ""])
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["id", "kind", "path", "address", "bytes", "sha256", "note"])
        for r in rows:
            w.writerow(r)
    kinds = {}
    for r in rows:
        kinds[r[1]] = kinds.get(r[1], 0) + 1
    missing = [r for r in rows if "MISSING" in r[6] or "NOT IN" in r[6]]
    print(f"{rev[:9]}: {len(rows)} rows {kinds}; missing or unfound: {len(missing)}")
    for r in missing:
        print("  ", r[0], r[2], r[6])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
