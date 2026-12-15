"""Count the occurrences of the lines of a text file in another (debugging aid of the candidate scripts).

    python find_text.py BIG_FILE PIECE_FILE
"""
import sys


def main():
    big = open(sys.argv[1], encoding="utf-8", newline="").read()
    piece = open(sys.argv[2], encoding="utf-8", newline="").read()
    print("big: %d bytes, CR count %d; piece: %d bytes, CR count %d" % (len(big), big.count("\r"), len(piece), piece.count("\r")))
    lines = piece.split("\n")
    for index, line in enumerate(lines):
        print("%2d %3d %s" % (index, big.count(line) if line.strip() else -1, line[:90]))


if __name__ == "__main__":
    main()
