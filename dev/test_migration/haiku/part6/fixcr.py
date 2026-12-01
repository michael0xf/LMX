from pathlib import Path
p = Path("attempts/g8/decision.tsv")
b = p.read_bytes()
cr = bytes([13])
bs_r = bytes([92, 114])
print("CR before", b.count(cr))
b = b.replace(cr, bs_r)
p.write_bytes(b)
print("CR after", p.read_bytes().count(cr))
