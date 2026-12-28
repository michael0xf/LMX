#!/usr/bin/env python3
# For 231 (opus after fable_pc, 28 December; no actor of the kernel is uncloneable): a second parser of a context stands beside the first. `start` returns the
# parser's address and writes the context's cell `roots\parser` only when it is empty: the cell is the context's DEFAULT parser, not the name of the only one.
# The exchange with a parser named by its address is a method of its own (the context's asks the default). A reply with the awaited number from a Thread that was
# not asked is refused with words. usage: python3 -I apply_231_parser.py TREE (over 229 or 230)
import pathlib
import sys

root = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel"


def patch(name, pairs):
    path = root / name
    data = path.read_bytes()
    nl = "\r\n" if b"\r\n" in data else "\n"
    text = data.decode("utf-8").replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    path.write_bytes(text.replace("\n", nl).encode("utf-8"))


patch("parser_service.lm2", [
    ("""        arena_thread:
            arena :@KernelArena
            thread :@KernelLmx
            return: int
            # the parser of arena's context, a child of thread on its own lane from now on
            start:
                own :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                if: own = 0
                    return: 1
""", """        arena_thread:
            arena :@KernelArena
            thread :@KernelLmx
            return: @KernelLmx
            # a parser of arena's context, a child of thread on its own lane from now on: its address, or 0 where it could not be made. The context's cell names
            # its DEFAULT parser, the one sys\\fromLmx of the context asks: the first one made. A later one is an ordinary actor, asked by who holds its address
            start:
                own :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                if: own = 0
                    return: 0
"""),
    ("""                if: service = 0
                    Ownership\\arena\\release(own)
                    return: 1
                if: Calls\\arena_graph_body\\put(own graph @(ParserService\\arena_lexical_result\\serve)) != 0 || Thread\\arena_parent_child\\add(arena thread service) != Thread\\status\\ok
                    ThreadMail\\arena_item\\close(own service)
                    Ownership\\arena\\release(own)
                    return: 1
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                (roots\\parser)@ := service
                schedule :@KernelLmx Thread\\item_to_ref_lmx\\schedule(service)
                if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0
                    return: 1
                return: RunningLane\\arena_schedule\\start(own schedule)
""", """                if: service = 0
                    Ownership\\arena\\release(own)
                    return: 0
                if: Calls\\arena_graph_body\\put(own graph @(ParserService\\arena_lexical_result\\serve)) != 0 || Thread\\arena_parent_child\\add(arena thread service) != Thread\\status\\ok
                    ThreadMail\\arena_item\\close(own service)
                    Ownership\\arena\\release(own)
                    return: 0
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                if: (roots\\parser)@ = 0
                    (roots\\parser)@ := service
                schedule :@KernelLmx Thread\\item_to_ref_lmx\\schedule(service)
                if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0
                    return: 0
                if: RunningLane\\arena_schedule\\start(own schedule) != 0
                    return: 0
                return: service
"""),
    ("""            # the reply of the service for one request, attached to arena, or 0: the operand is the text, or the graph, copied into the letter's arena by the one copier
            exchanged:
                asker :@KernelLmx Thread\\ref_lmx\\current()
                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(asker)
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                service :@KernelLmx (cast: (@KernelLmx) (roots\\parser)@)
                if: fields = 0 || service = 0
                    return: 0
""", """            # the reply of the context's default parser for one request, attached to arena, or 0
            exchanged:
                roots :@KernelRootFields (cast: (@KernelRootFields) arena\\root\\storage)
                return: ParserService\\arena_service_text_graph_count_kind\\asked_of(arena (cast: (@KernelLmx) (roots\\parser)@) text graph count kind)
        ---
        arena_service_text_graph_count_kind:
            arena :@KernelArena
            service :@KernelLmx
            const: text :@char
            graph :@KernelLmx
            count :size_t
            kind :int
            return: @KernelLmx
            # the reply of the parser at the address service for one request, attached to arena, or 0: the operand is the text, or the graph, copied into the
            # letter's arena by the one copier
            asked_of:
                asker :@KernelLmx Thread\\ref_lmx\\current()
                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(asker)
                if: fields = 0 || service = 0
                    return: 0
"""),
    ("""                        if: payload != 0 && Post\\arena_cursor\\take(arena cursor) != 0
                            slots :@@ (cast: (@@) payload\\storage)
                            if: ((cast: (@size_t) slots[ParserService\\reply_fields\\number]))@ = number
                                reply := payload
                            ---
                        continue
""", """                        if: payload != 0 && Post\\arena_cursor\\take(arena cursor) != 0
                            slots :@@ (cast: (@@) payload\\storage)
                            if: ((cast: (@size_t) slots[ParserService\\reply_fields\\number]))@ = number
                                reply := payload
                            ---
                        if: payload = 0 && ParserService\\arena_letter_asker_number\\foreign(arena letter asker number) != 0
                            Platform\\text\\line("an answer with the awaited number came from a Thread that was not asked, and is refused")
                        continue
"""),
    ("""        letter_asker_service:
            @KernelLmx: letter asker service
            return: @KernelLmx
""", """        arena_letter_asker_number:
            arena :@KernelArena
            @KernelLmx: letter asker
            number :size_t
            return: int
            # 1 where letter is a reply to asker that carries this number, by the form of a service's reply: asked of a letter that is not the awaited one
            foreign:
                if: Deliver\\letter\\read(letter) != asker
                    return: 0
                message :@MessageFields Message\\item_to_ref_MessageFields\\fields(letter)
                @KernelLmx:
                    envelope := (cast: (@KernelLmx) (message\\graph)@)
                    payload := (cast: (@KernelLmx) Records\\owner_index_to_ref\\read(envelope Deliver\\envelope_fields\\payload))
                if: payload = 0 || length(payload) < ParserService\\reply_fields\\read_count
                    return: 0
                if: Deliver\\record_to_ref_lmx\\thread((cast: (@byte) Records\\owner_index_to_ref\\read(payload ParserService\\reply_fields\\parser))) = 0
                    return: 0
                counted :@byte (cast: (@byte) Records\\owner_index_to_ref\\read(payload ParserService\\reply_fields\\number))
                if: counted = 0 || Records\\value\\type_of(counted) != Types\\arena_to_ref_lmx\\size(arena)
                    return: 0
                return: (cast: (int) (((cast: (@size_t) counted))@ = number))
        ---
        letter_asker_service:
            @KernelLmx: letter asker service
            return: @KernelLmx
"""),
])

patch("executor.lm2", [
    ("""                if: ParserService\\arena_thread\\start(arena thread) != 0
""", """                if: ParserService\\arena_thread\\start(arena thread) = 0
"""),
])
# its row: two parsers of one context (the test by haiku, 28 December)
tree = pathlib.Path(sys.argv[1])
table = tree / "tools/lmx_dev/acceptance_cases.tsv"
row = pathlib.Path(__file__).resolve().parent / "rows-231/parser_twice.lm2"
if table.exists():
    (tree / "lmx-dev/kernel-3/tests/parser_twice.lm2").write_bytes(row.read_bytes())
    b = table.read_bytes()
    end = b"\r\n" if b"\r\n" in b else b"\n"
    if not b.endswith(end):
        b += end
    assert not any(line.startswith(b"parser_twice\t") for line in b.split(end)), "parser_twice is in the table"
    table.write_bytes(b + b"\t".join([b"parser_twice", b"parser_twice.lm2", b"ParserTwiceCheck\\run", b"0", b"two parsers of one context"]) + end)
print("applied 231 parser")
