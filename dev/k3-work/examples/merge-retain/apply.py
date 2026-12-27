#!/usr/bin/env python3
# merge of an `independent` branch (examples, 26 December 2026; opus, found by haiku): «A branch qualified both `independent` and `immutable` retains its original physical reference» (LMX_semantics
# 14.3.3): merge copied it and said nothing (astra s2560: 0, the book 1). Until the retention is written, merge refuses by words where it has copied a Structure that stands under `independent`.
# Over 224 (a705e6c4e). Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
texts = {}


def lay(name, old, new):
    if name not in texts:
        texts[name] = open(folder / name, newline="").read()
    text = texts[name]
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (name, old[:90], text.count(old))
    texts[name] = text.replace(old, new)


lay("graph_transfer.lm2", """        source_destination_graph_list:
""", """        # 1 where a Structure the map has copied (not one mapped for its references alone) stands under `independent`
        context_retained:
            context :@KernelLmx
            return: int
            copied:
                fields :@TransferFields (cast: (@TransferFields) context\\storage)
                source :@KernelArena (cast: (@KernelArena) (fields\\source)@)
                pairs :@KernelLmx (cast: (@KernelLmx) (fields\\pairs)@)
                index :size_t 0U
                while: index < length(pairs)
                    rows :@@ (cast: (@@) pairs\\storage)
                    row :@KernelLmx (cast: (@KernelLmx) rows[index])
                    pair :@TransferPairFields (cast: (@TransferPairFields) row\\storage)
                    description :@KernelLmx (cast: (@KernelLmx) (pair\\description)@)
                    if: description != 0 && (pair\\source)@ != (pair\\value)@
                        type_fields :@KernelTypeFields (cast: (@KernelTypeFields) description\\storage)
                        if: type_fields\\family = Types\\arena_to_ref_lmx\\structure(source)
                            above :@KernelLmx (cast: (@KernelLmx) (pair\\source)@)
                            while: above != 0
                                label :@KernelLmx Names\\arena_address\\lookup(source (cast: (@) above))
                                if: label != 0 && Printer\\arena_name_word\\equals(source label "independent") != 0
                                    return: 1
                                above := above\\parent
                    index += 1U
                return: 0
        ---
        source_destination_graph_list:
""")

lay("graph_transfer.lm2", """                    result := GraphTransfer\\context_merge\\merged(context sources why)
                    if: result != 0 && GraphTransfer\\env\\pointers(context) != 0
                        result := 0
                    ---
""", """                    result := GraphTransfer\\context_merge\\merged(context sources why)
                    if: result != 0 && GraphTransfer\\env\\pointers(context) != 0
                        result := 0
                    ---
                    if: result != 0 && GraphTransfer\\context_retained\\copied(context) != 0
                        why@ := 5
                        result := 0
                    ---
""")

lay("arrays.lm2", """                    Platform\\text\\abort("lmx: merge: the copy could not be made\\n")
                return: made
        ---
        duplicate_fields_owner_to_ref_lmx:""", """                    if: why = 5
                        Platform\\text\\abort("lmx: merge: a branch under `independent` was to be copied: the retention of an independent immutable branch is not written yet\\n")
                    Platform\\text\\abort("lmx: merge: the copy could not be made\\n")
                return: made
        ---
        duplicate_fields_owner_to_ref_lmx:""")

# one source goes the same way, so that the same is asked of it
lay("arrays.lm2", """                made :@KernelLmx GraphTransfer\\source_destination_graph_eternal_roots\\copy(arena arena source 0)
                if: made = 0
                    Platform\\text\\abort("lmx: merge: the copy could not be made\\n")
                return: made
        ---
        # the sources of one merge of several""", """                if: Records\\value\\type_of((cast: (@byte) source)) = Types\\arena_to_ref_lmx\\structure(arena)
                    one :@KernelLmx Graph\\arena_parent_count\\create(arena 0 1U)
                    if: one = 0
                        Platform\\text\\abort("lmx: merge: there is no memory for its sources\\n")
                    cells :@@ (cast: (@@) one\\storage)
                    cells[0] := (cast: (@) source)
                    return: Arrays\\merged_list_to_ref_lmx\\made(one)
                made :@KernelLmx GraphTransfer\\source_destination_graph_eternal_roots\\copy(arena arena source 0)
                if: made = 0
                    Platform\\text\\abort("lmx: merge: the copy could not be made\\n")
                return: made
        ---
        # the sources of one merge of several""")

for name, text in texts.items():
    open(folder / name, "w", newline="").write(text)
