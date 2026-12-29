#!/usr/bin/env python3
# apply_emit_mine.py TREE (over refs/opus/233M + apply_one_chunk): for a text appended, `Emit` asks of every record it meets whether it is the builder's, by the
# page index of the builder's arena (0.19 G of the start). The records of a long text are read into ONE chunk of the builder's arena (the reserve of
# apply_one_chunk), so most are answered by a range check; what lies outside it is asked of the index as before. A short text reserves nothing.
import pathlib
import sys

tree = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel"


def change(name, pairs):
    path = tree / name
    raw = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert text.count(old) == count, (name, old[:70], text.count(old))
        text = text.replace(old, new)
    path.write_bytes(text.replace("\n", newline).encode("utf-8"))


change("layout.lm2", [(
    "        KernelEmit:\n            from :@KernelArena, to :@KernelArena\n",
    "        KernelEmit:\n            from :@KernelArena, to :@KernelArena\n"
    "            # the used bytes of the builder's last chunk: a record in them is the builder's, asked of nobody\n"
    "            own_start :uintptr_t\n"
    "            own_room :size_t\n",
    1,
)])

change("emit.lm2", [
    (
        "                emit\\first := first\n",
        "                emit\\first := first\n"
        "                tail :@KernelChunk from\\last\n"
        "                if: tail != 0\n"
        "                    emit\\own_start := (cast: (uintptr_t) tail\\bytes)\n"
        "                    emit\\own_room := tail\\used\n",
        1,
    ),
    (
        "                if: emit\\behind != 0 && Arena\\arena_address\\held_value(emit\\from value) = 0\n",
        "                if: emit\\behind != 0 && (cast: (uintptr_t) value) - emit\\own_start >= emit\\own_room && Arena\\arena_address\\held_value(emit\\from value) = 0\n",
        1,
    ),
])

change("builder.lm2", [(
    "                builder\\system_end := arena\\system_end\n                builder\\kernel_end := arena\\kernel_end\n                builder\\door := arena\\door\n",
    "                builder\\system_end := arena\\system_end\n                builder\\kernel_end := arena\\kernel_end\n                builder\\door := arena\\door\n"
    "                # a long text's records in one chunk (a short one keeps the small chunk an arena begins with); a failure only means more chunks\n"
    "                if: count >= 65536U\n"
    "                    Arena\\arena_bytes_to_int\\reserve(builder 16U * count + Arena\\chunks\\system)\n",
    1,
)])

print("applied emit_mine: the builder's own records are told by a range check")
