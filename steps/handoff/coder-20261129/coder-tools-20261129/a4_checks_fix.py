# Working tool of coder: three comments and one refusal message of a4_checks.sh still spoke of the follow-up (the script
# was received from fu_checks.sh): the expectations are those before A4, and it is A4 that changes no reading of a whole
# source. Only words change; no command. Every text must be found exactly once.
#   python -I a4_checks_fix.py
import io
import sys

path = sys.argv[1]
PAIRS = [
    (
        u"#   3 the corpus whole by its sources (the expectations before the follow-up), base against candidate\n",
        u"#   3 the corpus whole by its sources (the expectations before A4), base against candidate\n",
    ),
    (
        u"# No shift is allowed: the follow-up changes no reading of a whole source.\n",
        u"# No shift is allowed: A4 changes no reading of a whole source (plain `check` is unchanged).\n",
    ),
    (
        u'the expectations before the follow-up ($BC)',
        u'the expectations before A4 ($BC)',
    ),
]
text = io.open(path, encoding="utf-8", newline="").read()
for old, new in PAIRS:
    if text.count(old) != 1:
        raise SystemExit("A4-CHECKS-FIX-REFUSED: the text is found %d times: %r" % (text.count(old), old[:60]))
    text = text.replace(old, new)
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("written %s" % path[-40:])
