# Working tool of coder: the tokens of a witness text against the tokens its generator produces (a draft generator
# cannot be run before its candidate exists; this check catches a token that would be left or never used). Since 29 Nov
# 02:34 SP a key of the first dictionary of values counts as produced too (before, seven keys of a4_witness.py were
# reported as not produced).
#   python -I token_check.py TEXT GENERATOR
import io
import re
import sys

text = io.open(sys.argv[1], encoding="utf-8").read()
gen = io.open(sys.argv[2], encoding="utf-8").read()
used = set(re.findall(r"@@[A-Z_]+@@", text))
# A token is produced when it is written through `values["..."]` or stands as a key of the first dictionary of values.
given = set(re.findall(r'values\["(@@[A-Z_]+@@)"\]', gen)) | set(re.findall(r'^\s*"(@@[A-Z_]+@@)":', gen, re.M))
print("tokens in the text: %d | produced by the generator: %d" % (len(used), len(given)))
print("in the text, not produced (the generator would refuse: tokens are left): %s" % sorted(used - given))
print("produced, not used: %s" % sorted(given - used))
