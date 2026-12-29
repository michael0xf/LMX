# speed, 29 December, for 233: type-at taken out whole (the reader's TYPE `@` and the two walk questions for `var@` put back: the behaviour of 232). revert.py KERNEL_FOLDER
import sys, re
d = sys.argv[1] + "/"
src = open(sys.argv[2], encoding="utf-8").read()   # speed/type-at/apply.py, read for its own texts
texts = []
def edit(name, a, b): texts.append((name, a, b))
exec(src.split('d = sys.argv[1] + "/"')[1].split("def edit")[0])
body = src[src.index('edit("reader.lm2"'):src.index('print("ok")')]
exec(body)
for name, a, b in texts:
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    if b:
        assert s.count(b) == 1, (name, b[:80], s.count(b)); s = s.replace(b, a)
    else:
        # a removed question: put it back before the line that followed it in 232
        old = a
        after = sys.argv[3] + "/" + name
        ref = open(after, encoding="utf-8", newline="").read().replace("\r\n", "\n")
        assert ref.count(old) == 1, (name, "ref", ref.count(old))
        tail = ref[ref.index(old) + len(old):].split("\n", 1)[0]
        prev = ref[:ref.index(old)].rstrip("\n").rsplit("\n", 1)[1]
        key = prev + "\n" + tail + "\n"
        assert s.count(key) == 1, (name, "key", s.count(key), key[:120]); s = s.replace(key, prev + "\n" + old + tail + "\n")
    open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok")
