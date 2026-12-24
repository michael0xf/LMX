# helper, 24 December 2026: share 0, the hand-made program-only text. The start cuts the text of a product into the first `kernel_end` items
# (the kernel's) and the rest (the program's): an item is a line plus the lines under it that begin with a space, a tab, a line break or
# `)` (kernel/splice.lm2: text_count_start_to_size_t_item, and the line is the text up to and including its line break). This cuts the same
# way and writes the text behind the kernel's items. Usage: cut.py SRC_LMX KERNEL_END DST_LMX
import sys

src, n, dst = sys.argv[1], int(sys.argv[2]), sys.argv[3]
text = open(src, "rb").read()
count = len(text)


def line_end(at):
    while at < count and text[at] != 10:
        at += 1
    if at < count:
        at += 1
    return at


split = 0
item = 0
while item < n and split < count:
    at = line_end(split)
    while at < count and text[at] in (32, 9, 10, 13, 41):
        at = line_end(at)
    split = at
    item += 1
open(dst, "wb").write(text[split:])
print("kernel items", item, "of", n, "split", split, "count", count, "program bytes", count - split)
