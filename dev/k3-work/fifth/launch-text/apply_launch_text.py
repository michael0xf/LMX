# apply_launch_text.py KERNEL_FOLDER (slice 1 of LAUNCH-AND-EXIT-ARE-MESSAGES-20261227.md, over j227c): the words of a command line after the program's name, joined by one
# blank, are one LMX document; `text`, and `parameters` or `refused` (line, column, words), lie beside `mainArgs` and `environment` in the launch record
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:80], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
edit("layout.lm2", [
(r"""        ExecutorSettingsFields:
            mainArgs :@KernelLmx, environment :@KernelLmx
""", r"""        ExecutorSettingsFields:
            # text, and parameters or refused: the words of the command line after the program's name are one LMX document (kernel/stub.lm2)
            mainArgs :@KernelLmx, environment :@KernelLmx, text :@KernelLmx, parameters :@KernelLmx, refused :@KernelLmx
        ExecutorRefusedFields:
            line :@int, column :@int, words :@KernelLmx
"""),
])
edit("stub.lm2", [
(r"""                NativeRows\arena\completed(arena)
                arena\program_graph := root
""", r"""                NativeRows\arena\completed(arena)
                arena\program_graph := root
                if: Stub\arena_record_to_int\parameters(arena record) != 0
                    Thread\item_to_int\leave(thread)
                    Ownership\arena\release(arena)
                    Ownership\arena\release(canonical)
                    return: 0
"""),
(r"""        finish:
            thread :@KernelLmx
            result :int
            return: int
            run:
""", r"""        arena_record_to_int:
            arena :@KernelArena
            record :@KernelLmx
            return: int
            # THE PARAMETERS OF THE COMMAND LINE ARE LMX (docs/DECISIONS.md#launch-and-exit-are-messages; dev/k3-actors/fable/LAUNCH-AND-EXIT-ARE-MESSAGES-20261227.md,
            # sections 1 and 5): the words after the program's name, joined by one blank in their order, are one document, read by the one reader. `text` holds its bytes,
            # `parameters` the graph of the document, or `refused` the reader's line, column and words; a refused text does not stop the start. A start with no word reads
            # nothing. 0 done, 1 where memory is short
            parameters:
                settings :@ExecutorSettingsFields (cast: (@ExecutorSettingsFields) record\storage)
                arguments :@KernelLmx settings\mainArgs
                words :@@ (cast: (@@) arguments\storage)
                total :size_t 0U
                at :size_t 1U
                while: at < length(arguments)
                    total := total + length((cast: (@KernelLmx) words[at]))
                    if: at > 1U
                        total := total + 1U
                    at := at + 1U
                buffer :@char (cast: (@char) Memory\count_size\allocate(total + 1U 1U))
                if: buffer = 0
                    return: 1
                used :size_t 0U
                at := 1U
                while: at < length(arguments)
                    word :@KernelLmx (cast: (@KernelLmx) words[at])
                    if: at > 1U
                        buffer[used] := ' '
                        used := used + 1U
                    if: length(word) != 0U
                        Memory\destination_source_count\copy(buffer + used word\storage length(word))
                    used := used + length(word)
                    at := at + 1U
                settings\text := ExecutorMail\arena_parent_bytes_count\create(arena record buffer total)
                failed :int (cast: (int) (settings\text = 0))
                if: failed = 0 && total = 0U
                    settings\parameters := Graph\arena_parent_count\create(arena record 0U)
                    failed := (cast: (int) (settings\parameters = 0))
                if: failed = 0 && total != 0U
                    refusal :@P0Document 0
                    graph :@KernelLmx L1Graph\arena_bytes_count_refusal\read(arena buffer total @refusal)
                    if: graph != 0
                        graph\parent := record
                        settings\parameters := graph
                    else:
                        if: refusal = 0
                            failed := 1
                        else:
                            settings\refused := Stub\arena_record_refusal_to_ref_lmx\refused(arena record refusal)
                            failed := (cast: (int) (settings\refused = 0))
                            Document\document\close(refusal)
                Memory\address\free(buffer)
                return: failed
        ---
        arena_record_refusal_to_ref_lmx:
            arena :@KernelArena
            record :@KernelLmx
            refusal :@P0Document
            return: @KernelLmx
            # the record of a refused text: {line, column, words}
            refused:
                made :@KernelLmx RuntimeRecords\arena_parent_count\create_shape(arena record sizeof(ExecutorRefusedFields) / sizeof(@))
                if: made = 0
                    return: 0
                fields :@ExecutorRefusedFields (cast: (@ExecutorRefusedFields) made\storage)
                fields\line := RuntimeRecords\arena_value_to_ref_int\make(arena (cast: (int) refusal\line))
                fields\column := RuntimeRecords\arena_value_to_ref_int\make(arena (cast: (int) refusal\column))
                said :@char refusal\message
                if: said = 0
                    said := ""
                fields\words := ExecutorMail\arena_parent_bytes_count\create(arena made said Memory\text\measure(said))
                if: fields\line = 0 || fields\column = 0 || fields\words = 0
                    return: 0
                return: made
        ---
        finish:
            thread :@KernelLmx
            result :int
            return: int
            run:
"""),
])
print("ok the words of the command line are a document")
