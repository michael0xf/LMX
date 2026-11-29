"""DOCS25: the remaining links of the packet written for the author's layout (`spec/` and `doc_examples/` siblings,
the review notes beside `spec/`), repaired for the layout of the project, in the four documents and in the generator
template that writes two of them.

    python docs25_links.py
"""
import io

REPO = "C:/Nyasha_Planet/LMX/"
OLD_NEW = [
    ("](../../REVIEW_NOTES_2026-11-24.md)", "](../REVIEW_NOTES.md#author-review-20261124)"),
    ("](../../doc_examples/README.md)", "](../../../tests/doc_examples/README.md)"),
]
FILES = [
    "docs/spec/patterns/EXPANSION_2026-11-24.md",
    "docs/spec/patterns/README.md",
    "docs/spec/patterns/VALIDATION.md",
    "docs/spec/patterns/tools/refresh_validation_report.py",
]


def main():
    for rel in FILES:
        raw = io.open(REPO + rel, "rb").read()
        text = raw.decode("utf-8")
        count = 0
        for old, new in OLD_NEW:
            count += text.count(old)
            text = text.replace(old, new)
        if count == 0:
            raise SystemExit("nothing to replace in " + rel)
        io.open(REPO + rel, "wb").write(text.encode("utf-8"))
        print("%-60s %d links repaired" % (rel, count))


if __name__ == "__main__":
    main()
