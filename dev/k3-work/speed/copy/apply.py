# speed, 28 December, over 230 (be5e0b91d): a join of two arenas put EVERY name row of the receiver into its tables again. `joined` was given the head of the
# donor's chain, but by then append_chains had tied the receiver's chain to the donor's tail, so the walk ran on over the whole receiver: 865 000 rows a join where
# a made Thread hands a few hundred (100 Threads: 17 G of 26 G instructions). The walk stops at the head the receiver had. apply.py KERNEL_FOLDER
import sys
d = sys.argv[1] + "/"
def edit(name, a, b):
    p = d + name; s = open(p, encoding="utf-8", newline="").read(); nl = "\r\n" if "\r\n" in s else "\n"; s = s.replace("\r\n", "\n")
    assert s.count(a) == 1, (name, a[:80], s.count(a))
    open(p, "w", encoding="utf-8", newline="").write(s.replace(a, b).replace("\n", nl))
edit("ownership.lm2", """                destination_source\\append_chains(into\\names from\\names)
""", """                held_before :@KernelLmx (cast: (@KernelLmx) (into\\names)@)
                destination_source\\append_chains(into\\names from\\names)
""")
edit("ownership.lm2", """                Names\\arena_row_to_int\\joined(destination incoming)
""", """                # only the donor's rows: its chain now runs on into the receiver's, which begins at held_before
                taken_row :@KernelLmx incoming
                while: taken_row != 0 && taken_row != held_before
                    Names\\arena_row_to_int\\put(destination taken_row)
                    taken_fields :@KernelAssociationFields (cast: (@KernelAssociationFields) taken_row\\storage)
                    taken_row := (cast: (@KernelLmx) (taken_fields\\next)@)
""")
print("ok")
