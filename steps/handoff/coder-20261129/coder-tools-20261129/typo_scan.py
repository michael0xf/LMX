# Words that mix Cyrillic and Latin letters in one token (a typed «срезa» with a Latin last letter, and the like)
# in the text files given. Working tool of coder (2026-11-28).
#   python -I typo_scan.py FILE [FILE ...]
import io
import re
import sys

CYR = "Ѐ-ӿ"
LAT = "A-Za-z"
WORD = re.compile("[" + CYR + LAT + "]+")
MIXED = re.compile("(?=[" + CYR + "])(?=[" + LAT + "])|([" + CYR + "]+[" + LAT + "]|[" + LAT + "]+[" + CYR + "])")


def mixed(word):
    has_cyr = re.search("[" + CYR + "]", word) is not None
    has_lat = re.search("[" + LAT + "]", word) is not None
    return has_cyr and has_lat


def main():
    hits = 0
    for path in sys.argv[1:]:
        for number, line in enumerate(io.open(path, encoding="utf-8").read().split("\n"), 1):
            for word in WORD.findall(line):
                if mixed(word):
                    hits += 1
                    if hits <= 60:
                        print("%s:%d: %s" % (path, number, word))
    print("mixed-script words: %d" % hits)


if __name__ == "__main__":
    main()
