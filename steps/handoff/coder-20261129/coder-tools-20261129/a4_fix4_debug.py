# Working tool of coder: why the end marker of the bullet is not found (a scratch).
import io
import sys

repo = sys.argv[1]
text = io.open(repo + "/from_coder.md", encoding="utf-8", newline="").read()
a = text.find(u"- **Не входит в подготовку:**")
print(repr(text[a:a + 330]))
