"""Control bytes (the docs checker's rule: a byte below 32 other than TAB, LF and CR on a line) in the tracked text
files of a path, with the attribute of each file. Prints the totals and the distributions.

    python ctrl_scan.py PATH_PREFIX
"""
import collections
import subprocess
import sys

REPO = "C:/Nyasha_Planet/LMX"


def main():
    prefix = sys.argv[1]
    listing = subprocess.run(["git", "-C", REPO, "ls-files", "--eol", "-z", "--", prefix], capture_output=True, check=True).stdout
    by_byte = collections.Counter()
    by_dir = collections.Counter()
    by_ext = collections.Counter()
    files = collections.Counter()
    exempt = 0
    tracked = 0
    for rec in listing.split(b"\0"):
        if not rec:
            continue
        tracked += 1
        head, path = rec.split(b"\t", 1)
        fields = head.split()
        attrs = b" ".join(fields[2:]).decode()
        name = path.decode()
        if "-text" in attrs or fields[0].decode() in ("i/-text", "i/none"):
            exempt += 1
            continue
        data = open("%s/%s" % (REPO, name), "rb").read()
        parts = name.split("/")
        folder = "/".join(parts[1:4])
        ext = name.rsplit(".", 1)[-1] if "." in parts[-1] else "(none)"
        for line in data.split(b"\n"):
            for b in line:
                if b < 32 and b not in (9, 13):
                    by_byte[b] += 1
                    by_dir[folder] += 1
                    by_ext[ext] += 1
                    files[name] += 1
    total = sum(by_byte.values())
    print("tracked under %s: %d; exempt from the control rule: %d" % (prefix, tracked, exempt))
    print("control bytes by value: " + ", ".join("%d x %d" % (n, b) for b, n in sorted(by_byte.items())) + "; total %d in %d files" % (total, len(files)))
    print("by folder (top 12): " + "; ".join("%s %d" % (d, n) for d, n in by_dir.most_common(12)))
    print("by extension: " + "; ".join("%s %d" % (e, n) for e, n in by_ext.most_common(10)))
    print("by file (top 12):")
    for name, n in files.most_common(12):
        print("  %4d  %s" % (n, name.split("lmx_c99_compact/", 1)[-1]))


if __name__ == "__main__":
    main()
