# Working tool of coder: the names a part of L2 declares (locals and parameters) against the words of the language
# a program cannot bind (lmx_language_words.lm2 holds them as string literals).
#   python -I word_check.py WORDS_LM2 PART [PART ...]
import io
import re
import sys

DECL = re.compile(r"^\s*(?:[A-Za-z0-9_]+:\s+)+([A-Za-z_][A-Za-z0-9_]*)(?:\s+[^\s(][^\n]*)?$")
PARAM = re.compile(r"(?:const:\s+)?\(?[A-Za-z_][A-Za-z0-9_.]*@{1,2}?\)?:\s*([A-Za-z_][A-Za-z0-9_]*)")


def words(path):
    text = io.open(path, encoding="utf-8").read()
    found = set()
    for literal in re.findall(r'"([^"]+)"', text):
        for word in literal.split():
            if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", word):
                found.add(word)
    return found


def main():
    language = words(sys.argv[1])
    print("words of the language: %d" % len(language))
    for part in sys.argv[2:]:
        names = set()
        with io.open(part, encoding="utf-8") as handle:
            for line in handle:
                stripped = line.strip()
                if stripped.startswith("#"):
                    continue
                hit = DECL.match(line)
                if hit and not stripped.startswith(("fn:", "sub:", "struct:", "end:")):
                    names.add(hit.group(1))
                if stripped.startswith(("fn:", "sub:")):
                    head = stripped.split(")")[0]
                    for name in PARAM.findall(head):
                        names.add(name)
        bad = sorted(name for name in names if name in language)
        print("%s: names %d | words of the language among them: %s" % (part.replace("\\", "/").split("/")[-1], len(names), bad))


if __name__ == "__main__":
    main()
