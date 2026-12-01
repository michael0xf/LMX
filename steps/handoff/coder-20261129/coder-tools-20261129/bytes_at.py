# Print the bytes of a file from FROM to TO with their offsets, and the boundaries listing of the candidate graph.
#   python -I bytes_at.py FILE FROM TO
import sys

data = open(sys.argv[1], "rb").read()
a, b = int(sys.argv[2]), int(sys.argv[3])
for i in range(a, min(b, len(data))):
    c = data[i:i + 1]
    print("%5d %r %s" % (i, c, repr(data[i:i + 1].decode("latin1"))))
