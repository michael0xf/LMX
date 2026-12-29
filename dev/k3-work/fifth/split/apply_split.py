# apply_split.py KERNELFOLDER: A TRIAL ONLY. With the environment variable LMX_SPLIT set, the start reads the kernel part of the text in pieces of whole root items
# (at least 256 KiB each), the first by `read`, every next one by `continued`; without it, as before. It tells whether a start that reads the text piece by piece
# gives the same graph (opus, 28 December: the size of a job of S1)
import io, os, sys

kernel = sys.argv[1]
path = os.path.join(kernel, "stub.lm2")
raw = io.open(path, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
old = """                    kernel :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(arena text split @refusal)
"""
new = """                    kernel :@KernelLmx 0
                    if: c.getenv("LMX_SPLIT") = 0
                        kernel := L1Graph\\arena_bytes_count_refusal\\read(arena text split @refusal)
                    else:
                        size_t: piece := 0U, taken := 0U
                        while: taken < split && taken < 262144U
                            taken := Splice\\text_count_start_to_size_t_item\\item(text split taken)
                        kernel := L1Graph\\arena_bytes_count_refusal\\read(arena text taken @refusal)
                        while: kernel != 0 && taken < split
                            piece := taken
                            while: piece < split && piece - taken < 262144U
                                piece := Splice\\text_count_start_to_size_t_item\\item(text split piece)
                            more_settled :size_t 0U
                            if: Builder\\arena_root_bytes_count_refusal\\continued(arena kernel text + taken piece - taken @refusal @more_settled) != 0
                                kernel := 0
                            taken := piece
"""
assert text.count(old) == 1, text.count(old)
text = text.replace(old, new)
io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
print("ok trial: the kernel part is read piece by piece with LMX_SPLIT")
