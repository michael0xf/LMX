# apply_emit_storage.py TREE (after apply_s1): Astra's emit-storage.patch (lmx-dev/review/astra/apps233, ef6018db9) as a step, and her small test as a row. The bytes of
# an Array may begin at offset 1 of a fresh chunk, before the word of a record fits: the two `pointed` of Emit ask the owner of the storage first, so that such an
# address is not taken for one that is not the builder's (a text became `@uchar`). Where emit.lm2 holds the mend already, only the row is laid.
import io, os, shutil, sys

tree = sys.argv[1]
name = os.path.join(tree, "lmx-dev", "kernel-3", "kernel", "emit.lm2")
raw = io.open(name, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")
pairs = (
    ("""                if: value = 0 || Arena\\arena_address\\held_value(emit\\from value) = 0
                    return: 0
                region :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held(emit\\from value)
""", """                if: value = 0
                    return: 0
                # Array storage can begin at byte 1 of a fresh chunk, before a record prefix fits.
                region :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held(emit\\from value)
                if: region = 0 && Arena\\arena_address\\held_value(emit\\from value) = 0
                    return: 0
"""),
    ("""                if: value = 0 || Arena\\arena_address\\held_value(emit\\from value) = 0
                    return: value
                region :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held(emit\\from value)
""", """                if: value = 0
                    return: value
                # Array storage can begin at byte 1 of a fresh chunk, before a record prefix fits.
                region :@KernelOwned Arena\\arena_address_to_ref_KernelOwned\\held(emit\\from value)
                if: region = 0 && Arena\\arena_address\\held_value(emit\\from value) = 0
                    return: value
"""),
)
done = text.count("Array storage can begin at byte 1")
if done == 0:
    for old, new in pairs:
        assert text.count(old) == 1, (text.count(old), old)
        text = text.replace(old, new)
    io.open(name, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))
else:
    assert done == 2, done
here = os.path.dirname(os.path.abspath(__file__))
shutil.copy(os.path.join(here, "tests", "emit_storage.lm2"), os.path.join(tree, "lmx-dev", "kernel-3", "tests", "emit_storage.lm2"))
table = os.path.join(tree, "tools", "lmx_dev", "acceptance_cases.tsv")
if os.path.exists(table):
    rows = io.open(table, encoding="utf-8", newline="").read()
    if "\nemit_storage\t" not in "\n" + rows:
        end = "\r\n" if "\r\n" in rows else "\n"
        row = "emit_storage\temit_storage.lm2\tEmitStorage\\run\t0\tEmit keeps a pointer to the first two bytes and to the end of Array storage that begins a chunk"
        io.open(table, "a", encoding="utf-8", newline="").write(("" if rows.endswith("\n") else end) + row + end)
print("applied emit storage: an address inside Array storage asks its owner first" + (" (emit.lm2 held it already)" if done else ""))
