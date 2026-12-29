"""read_uses.py FILE LINE NAME [MAX] (haiku, 28 December 2026): prints every line of the method that holds the variable NAME, from
the call's line on, to the end of the method (the first later line whose indentation is at or below the call's method header, or
`---`), up to MAX lines. Reads graph3p from git objects; nothing is written.
"""
import re
import subprocess
import sys

REF = "refs/opus/graph3p"
PREFIX = "lmx-dev/kernel-3/"


def main():
    path, start, name = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 200
    full = path if "/" in path else "kernel/" + path
    lines = subprocess.run(["git", "show", f"{REF}:{PREFIX}{full}"], capture_output=True,
                           cwd="C:/Nyasha_Planet/LMX").stdout.decode("utf-8", errors="replace").split("\n")
    # the method header: the nearest line above the call with less indentation that ends with ':'
    call_indent = len(lines[start - 1]) - len(lines[start - 1].lstrip())
    header = start - 1
    while header > 0:
        text = lines[header - 1]
        if text.strip() and not text.lstrip().startswith("#") and text.rstrip().endswith(":") \
           and (len(text) - len(text.lstrip())) < call_indent:
            break
        header -= 1
    header_indent = len(lines[header - 1]) - len(lines[header - 1].lstrip())
    print(f"method header at {path}:{header}: {lines[header - 1].strip()[:100]}")
    shown = 0
    pat = re.compile(r"\b" + re.escape(name) + r"\b")
    for k in range(start - 1, len(lines)):
        text = lines[k]
        stripped = text.strip()
        if k > start - 1 and stripped.startswith("---") and (len(text) - len(text.lstrip())) <= header_indent + 4:
            print(f"   end of the method at {k + 1}")
            break
        if k > start - 1 and stripped and (len(text) - len(text.lstrip())) <= header_indent and not stripped.startswith("#"):
            print(f"   end of the method at {k + 1}")
            break
        if pat.search(text):
            print(f"   {k + 1}|{text[:165]}")
            shown += 1
            if shown >= limit:
                print("   ...")
                break


if __name__ == "__main__":
    main()
