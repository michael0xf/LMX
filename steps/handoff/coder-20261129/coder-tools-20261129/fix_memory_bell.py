"""Repair a memory note where an earlier insert turned the escape \\a of `g\\arena` into a BEL byte."""
import io
import sys

path = sys.argv[1]
data = io.open(path, "rb").read()
bad = data.count(b"\x07")
data = data.replace(b"g\x07rena", b"g\\arena")
io.open(path, "wb").write(data)
print("BEL bytes before %d, after %d" % (bad, data.count(b"\x07")))
