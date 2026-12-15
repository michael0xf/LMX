# Working tool of coder: check that every SHA-256 written in a witness exists among the files given (a hash typed by
# hand may be wrong).   python -I witness_hashes.py WITNESS FILE [FILE ...]
import hashlib
import io
import re
import sys

witness = io.open(sys.argv[1], encoding="utf-8").read()
known = {}
for path in sys.argv[2:]:
    with open(path, "rb") as handle:
        known[hashlib.file_digest(handle, "sha256").hexdigest()] = path
found = re.findall(r"`([0-9a-f]{64})`", witness)
bad = [h for h in found if h not in known]
print("hashes in the witness: %d | known files: %d | not among them: %d" % (len(found), len(known), len(bad)))
for h in bad:
    print("  NOT FOUND %s" % h)
for h in found:
    if h in known:
        print("  ok %s  %s" % (h[:16], known[h][-60:]))
sys.exit(1 if bad else 0)
