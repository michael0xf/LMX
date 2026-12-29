#!/usr/bin/env python3
# apply_actor_reader.py TREE (over refs/opus/233M): slice 1 of path A. A text read into a builder's own arena takes the ACTOR's operators as an argument of the
# Reader (233M asks the current Thread inside the Reader), and the builder's arena takes the actor's conversion and common tables as a made actor does
# (`inherited`): in a builder's arena they were the canonical ones, so `admits` did not see the routes the actor registered.
import pathlib
import sys

tree = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel"


def change(name, pairs):
    path = tree / name
    raw = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new, count in pairs:
        assert text.count(old) == count, (name, old[:60], text.count(old))
        text = text.replace(old, new)
    path.write_bytes(text.replace("\n", newline).encode("utf-8"))


change("layout.lm2", [(
    "            arena :@KernelArena, scratch :@KernelArena\n            open :@ReadList\n",
    "            arena :@KernelArena, scratch :@KernelArena\n            # the arena of the actor that reads: its operators are those of the text (`arena` may be a builder's own)\n            actor :@KernelArena\n            open :@ReadList\n",
    1,
)])

change("reader.lm2", [
    (
        """            read:
                return: Reader\\arena_source_count_list\\read(arena source count 0)
        ---
        arena_source_count_list:
            arena :@KernelArena
            const: source :@char
            count :size_t
            given :@OperationList
            return: @P0Document
""",
        """            read:
                return: Reader\\arena_source_count_list_actor\\read(arena source count 0 Reader\\arena_to_ref_KernelArena\\reading(arena))
        ---
        arena_source_count_actor:
            arena :@KernelArena
            const: source :@char
            count :size_t
            actor :@KernelArena
            return: @P0Document
            # a text read into an arena that is not the reading actor's own, a builder's
            read:
                return: Reader\\arena_source_count_list_actor\\read(arena source count 0 actor)
        ---
        arena_to_ref_KernelArena:
            arena :@KernelArena
            return: @KernelArena
            # the arena of the actor that reads: the running Thread's, else the one given
            reading:
                current :@KernelLmx Thread\\ref_lmx\\current()
                if: current != 0
                    mine :@KernelArena Thread\\item_to_ref_KernelArena\\arena(current)
                    if: mine != 0 && mine\\root != 0
                        return: mine
                return: arena
        ---
        arena_source_count_list_actor:
            arena :@KernelArena
            const: source :@char
            count :size_t
            given :@OperationList
            actor :@KernelArena
            return: @P0Document
""",
        1,
    ),
    ("                state\\arena := arena\n", "                state\\arena := arena\n                state\\actor := actor\n", 1),
    (
        """                built :@KernelArena state\\arena
                actor :@KernelArena state\\arena
                current :@KernelLmx Thread\\ref_lmx\\current()
                if: current != 0
                    mine :@KernelArena Thread\\item_to_ref_KernelArena\\arena(current)
                    if: mine != 0 && mine\\root != 0
                        actor := mine
                roots :@KernelRootFields (cast: (@KernelRootFields) actor\\root\\storage)
""",
        """                built :@KernelArena state\\arena
                actor :@KernelArena state\\actor
                if: actor = 0 || actor\\root = 0
                    actor := state\\arena
                roots :@KernelRootFields (cast: (@KernelRootFields) actor\\root\\storage)
""",
        1,
    ),
    ("Reader\\arena_source_count_list\\read(arena bracket inner + 2U state\\template)", "Reader\\arena_source_count_list_actor\\read(arena bracket inner + 2U state\\template state\\actor)", 1),
    ("Reader\\arena_source_count_list\\read(arena text + at past - at state\\template)", "Reader\\arena_source_count_list_actor\\read(arena text + at past - at state\\template state\\actor)", 1),
    ("Reader\\arena_source_count_list\\read(arena body inner state\\template)", "Reader\\arena_source_count_list_actor\\read(arena body inner state\\template state\\actor)", 1),
    ("Reader\\arena_source_count_list\\read(state\\arena quoted_value + from count state\\template)", "Reader\\arena_source_count_list_actor\\read(state\\arena quoted_value + from count state\\template state\\actor)", 1),
    ("Reader\\arena_source_count_list\\read(state\\arena text + from count state\\template)", "Reader\\arena_source_count_list_actor\\read(state\\arena text + from count state\\template state\\actor)", 1),
])

change("builder.lm2", [(
    "                document :@P0Document Reader\\arena_source_count\\read(builder bytes count)\n",
    """                # the reading actor's operators and tables: in the builder's arena they are the canonical ones
                actor :@KernelArena Reader\\arena_to_ref_KernelArena\\reading(arena)
                if: ConversionTable\\arena_child_to_int\\inherited(actor builder) != 0
                    Arena\\arena\\release(builder)
                    return: 1
                document :@P0Document Reader\\arena_source_count_actor\\read(builder bytes count actor)
""",
    1,
)])

change("l1_graph.lm2", [(
    "                document :@P0Document Reader\\arena_source_count\\read(builder bytes count)\n",
    """                actor :@KernelArena Reader\\arena_to_ref_KernelArena\\reading(arena)
                if: ConversionTable\\arena_child_to_int\\inherited(actor builder) != 0
                    Arena\\arena\\release(builder)
                    return: 0
                document :@P0Document Reader\\arena_source_count_actor\\read(builder bytes count actor)
""",
    1,
)])

print("applied actor_reader: the Reader takes the actor; the builder's arena takes its conversion and common tables")
