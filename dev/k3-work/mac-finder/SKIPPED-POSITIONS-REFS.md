# Пустые позиции: ссылки для пробы (mac-finder, 28 декабря 2026 года, коммит HEAD)
Только поиск, файлы не менялись. Пункты 1–3 — по списку от mac-haiku.
## 1. Вызовы sys.fromLmx и sys.toLmx в kernel и tests
Всего: 217 мест (kernel: 21, tests: 196).
**lmx-dev/kernel-3/kernel/l1_graph.lm2:125**
```
            text :@KernelLmx
            return: @KernelLmx
            # THE READING OF AN L1 TEXT: the clean graph that sys.fromLmx builds, as the Builder made it, with nothing rewritten. A single declaration is in it as the
            # one reading of the language gives it: a typed record where its TYPE is a system TYPE and its value a literal (`k :int 5`), and otherwise ONE cell, the
            # Structure named by the variable (the table, by its address) whose first cell is the head of the TYPE, `:T`, and then what it is given (`b :@Point 0` is
```
**lmx-dev/kernel-3/kernel/walk.lm2:9837**
```
            arena :@KernelArena
            return: int
            # whether the name is an operator of the language, `sys.name` (the module sys holds the methods a program adds to the language: sys.alignof, sys.changeParent, sys.fromLmx, sys.bindNatives)
            is:
                if: name = 0 || length(name) <= 4U
```
**lmx-dev/kernel-3/kernel/walk.lm2:22603**
```
                    out\sort := Operations\sorts\value
                    out\type := state\pathtype
                    # `sys.toLmx(@S)`: the text of S, an Array of char (LMX_semantics, Writing the current graph)
                    if: label != 0 && Walk\lmx_text_to_int\among(label "sys.toLmx") != 0
                        out\type := Types\arena_to_ref_lmx\characters(arena)
```
**lmx-dev/kernel-3/kernel/walk.lm2:22604**
```
                    out\type := state\pathtype
                    # `sys.toLmx(@S)`: the text of S, an Array of char (LMX_semantics, Writing the current graph)
                    if: label != 0 && Walk\lmx_text_to_int\among(label "sys.toLmx") != 0
                        out\type := Types\arena_to_ref_lmx\characters(arena)
                    # `sys.fromLmx(text)`: an ordinary LMX value, of no Model that a name tells: a place of any requirement takes it, as it takes `@`
```
**lmx-dev/kernel-3/kernel/walk.lm2:22606**
```
                    if: label != 0 && Walk\lmx_text_to_int\among(label "sys.toLmx") != 0
                        out\type := Types\arena_to_ref_lmx\characters(arena)
                    # `sys.fromLmx(text)`: an ordinary LMX value, of no Model that a name tells: a place of any requirement takes it, as it takes `@`
                    if: label != 0 && Walk\lmx_text_to_int\among(label "sys.fromLmx") != 0
                        out\type := Types\arena_to_ref_lmx\lmx_pointer(arena)
```
**lmx-dev/kernel-3/kernel/walk.lm2:22607**
```
                        out\type := Types\arena_to_ref_lmx\characters(arena)
                    # `sys.fromLmx(text)`: an ordinary LMX value, of no Model that a name tells: a place of any requirement takes it, as it takes `@`
                    if: label != 0 && Walk\lmx_text_to_int\among(label "sys.fromLmx") != 0
                        out\type := Types\arena_to_ref_lmx\lmx_pointer(arena)
                    state\rule := "the TYPE of a call is the result description of the group of its method (semantics, a callable: its actual parent supplies any result description)"
```
**lmx-dev/kernel-3/kernel/layout.lm2:641**
```
        SysCompileFields:
            l1 :@KernelLmx, errors :@KernelLmx, c :@KernelLmx, unwritten :@KernelLmx, tests :@KernelLmx
            # the text of the graph that was compiled, as sys.toLmx writes it, where the compilation wrote it to compare the kernel (kernel/splice.lm2); 0 elsewhere
            compared_text :@KernelLmx
            # not 0 where the product written starts by its own text: the tool keeps none of the kernel's items in the text beside it
```
**lmx-dev/kernel-3/kernel/layout.lm2:706**
```
            # not 0 where the Structure written is a view of the root's cells: the root that paths are written from and that the view's children have for parent
            of_root :@KernelLmx
            # 1 where the text written is that of a saved graph (sys.toLmx): a Structure nested elsewhere is then written as the mention of it
            saved :int
            # the room of the two chains of a path, made as deep as the deepest asked (writer.lm2 pathed)
```
**lmx-dev/kernel-3/kernel/printer.lm2:916**
```
                # writes where another reads; it serves that arena and the canonical one, which is never freed (another arena has no serial to tell it from one
                # opened later at its address). The reads of binds are of the arena whose cells are being read anyway, so they add no read across Threads.
                # An entry holds plain words, not references: the collector neither follows nor judges it, no transfer copies the table, sys.toLmx never sees it
                # a Thread's own arena is read by that Thread alone, so once it has its table it is used at one load; only for the canonical arena, which every
                # Thread reads, the running Thread is asked for, and the table is its arena's
```
**lmx-dev/kernel-3/kernel/interpreter.lm2:11841**
```
        # THE LISTS OF THE METHODS DROPPED: each method is read again at its next call. A run of the interpreter writes values and changes no cell of a method, so the
        # lists live as long as the run; where a call leaves the interpreter and its callee may change the graph (a native method that puts cells: graph_put,
        # sys.fromLmx laid into the tree), this is called after it
        state_heads_to_int:
            state :@InterpreterState
```
**lmx-dev/kernel-3/kernel/stub.lm2:255**
```
            program :@char
            return: @KernelLmx
            # the graph of the program from the text beside it, `program` the path of its binary: that text is what sys.toLmx
            # wrote of the graph that was translated, and it is read as sys.fromLmx reads — the Reader, then the Builder (the one method,
            # kernel/l1_graph.lm2: the start says why where the reader refuses, which the operator does not). The root of the graph; 0 where
```
**lmx-dev/kernel-3/kernel/stub.lm2:256**
```
            return: @KernelLmx
            # the graph of the program from the text beside it, `program` the path of its binary: that text is what sys.toLmx
            # wrote of the graph that was translated, and it is read as sys.fromLmx reads — the Reader, then the Builder (the one method,
            # kernel/l1_graph.lm2: the start says why where the reader refuses, which the operator does not). The root of the graph; 0 where
            # the text is not read or the reader refuses it: said on the output, and the program does not start
```
**lmx-dev/kernel-3/kernel/writer.lm2:136**
```
            text :@@KernelLmx
            place :@@KernelLmx
            # 1 where the graph written is a saved one (sys.toLmx)
            saved :int 0
            return: int
```
**lmx-dev/kernel-3/kernel/writer.lm2:144**
```
                text@ := 0
                place@ := 0
                # `sys.toLmx(@S)` prints S's graph (LMX_semantics :3006): its TYPEs and names are read by the arena the graph belongs to, the given arena takes the text alone. A graph of the
                # running program stands in the Thread's arena
                read :@KernelArena arena
```
**lmx-dev/kernel-3/kernel/writer.lm2:155**
```
                    # a graph that neither holds would be read by a wrong arena: no text is made, said by words
                    if: read = arena
                        c.fputs("sys.toLmx: the graph stands in neither the given arena nor the Thread's; no text is made\n" c.stderr)
                        return: Writer\failure\memory
                signs_count :size_t 0U
```
**lmx-dev/kernel-3/kernel/writer.lm2:168**
```
                # a reference that no writing can name (outside what is printed, or later in the text with no named Structure around both): refused by words, never dropped
                if: saved != 0 && failed = Writer\failure\target
                    c.fputs("sys.toLmx: a reference has a target that the text cannot name from its place; no text is made\n" c.stderr)
                Operations\list_to_int\release(list)
                # the list holds the table until it is released
```
**lmx-dev/kernel-3/kernel/writer.lm2:913**
```
                                    to_name :@KernelLmx Names\arena_address\lookup(arena (cast: (@) aim))
                                    if: from_name != 0 && to_name != 0
                                        c.fprintf(c.stderr "sys.toLmx: the cell %.*s points at %.*s, declared later, and no named Structure inside the printed one holds both: print the named Structure that holds them\n" (cast: (int) length(from_name)) (cast: (@char) from_name\storage) (cast: (int) length(to_name)) (cast: (@char) to_name\storage))
                                return: 1
                            start := 0U
```
**lmx-dev/kernel-3/kernel/tool.lm2:1993**
```
                    said := answer\compared_text
                    if: said = 0
                        said := sys.toLmx(home root)
                    # one line by both ways, the tool's own: how much of the text is the stored one, taken for the unchanged items, and how much was written
                    if: said != 0
```
**lmx-dev/kernel-3/kernel/tool.lm2:2047**
```
                        LowerOut\text_to_int\release(rows)
                # THE TEXT OF THE PROGRAM beside the C (the author, 20 December: the live graph is saved by toLmx and restored by fromLmx; the program is its graph and its
                # binary): what sys.toLmx answers of the graph that was translated, under the name of the product with the ending changed to `.lmx` (`lmx.c` gives `lmx.lmx`),
                # which is the name the stub reads beside the binary (Stub\program_bytes_count\name: the same rule). A graph that has no spelling is no program: the tool says so
                if: result = 0
```
**lmx-dev/kernel-3/kernel/tool.lm2:2057**
```
                        Memory\address\free(text_name)
                    if: text = 0 || named = 0
                        Platform\text\line("tool: the graph of the program has no spelling in the base grammar (sys.toLmx refused it), or memory is short: no text of the program is written")
                        result := 13
                    # a product that starts by its own text keeps none of the kernel's items: the text from the item kernel_end on
```
**lmx-dev/kernel-3/kernel/interpreter_debug.lm2:379**
```
                        return: 0
                    return: Printer\arena_record_part_to_ref_lmx\text(arena (cast: (@byte) cell@) Printer\part\value 0U)
                written :@KernelLmx sys.toLmx(arena (cast: (@KernelLmx) cell@))
                if: written = 0 || length(written) = 0U
                    return: 0
```
**lmx-dev/kernel-3/tests/launch_text.lm2:7**
```
# THE PARAMETERS OF A COMMAND LINE ARE LMX (dev/k3-actors/fable/LAUNCH-AND-EXIT-ARE-MESSAGES-20261227.md, slices 1 and 2). The cases are the lines of
# tests/launch_text/cases.txt. NAME.lmx is the one word the start is given (`join...`: its words are given apart, split at blanks), NAME.expect what the kernel
# makes of it: the graph of the text as sys.toLmx writes it, or `refused LINE COLUMN WORDS`. 0 where every case is so; else the number that are not, each printed
LaunchText:
    import: @layout
```
**lmx-dev/kernel-3/tests/launch_text.lm2:124**
```
                if: settings\parameters = 0
                    return: 6
                written :@KernelLmx sys.toLmx(arena settings\parameters)
                if: written = 0
                    return: 7
```
**lmx-dev/kernel-3/tests/step_find.lm2:1**
```
# the search of a step by name, asked of a graph that sys.fromLmx built: a field, then a field of it, by the names' addresses (LMX_semantics 9.1.4)
StepFind:
    import: @layout
```
**lmx-dev/kernel-3/tests/step_find.lm2:8**
```
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :[]char "a :int 1\nRow:\n    first :int 5\n    second :int 6"
        doc :@ sys.fromLmx(text)
        row :@@ Names\arena_structure_bytes_count\step(arena (cast: (@KernelLmx) doc) "Row" 3U)
        second :@@ Names\arena_structure_bytes_count\step(arena (cast: (@KernelLmx) row@) "second" 6U)
```
**lmx-dev/kernel-3/tests/shared_ref_3.lm2:6**
```
# The graph: Root holds Parent, which holds Child; Child's place owner is declared `:@Parent 0`.
# The program aims the places at run time, after the base text is read: Child\owner is aimed at Parent, the Structure that holds Child.
# The checks: sys.toLmx gives a text that is EXACTLY the expected text below; sys.fromLmx of it and sys.toLmx again give the same bytes;
# and the identity holds in the restored graph: Child's owner, after the restore, is the Parent that holds Child. Each failed check returns its own code (set-up 1 to 3, texts 4 to 7, set-up 8 to 10, identity 11 to 15).
# The expected text is the Writer's own markup, as mac-sonnet's run printed it for slice 1 (no trailing line break): a Structure is `name(` ... `)`,
```
**lmx-dev/kernel-3/tests/shared_ref_3.lm2:31**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/shared_ref_3.lm2:44**
```
        if: SharedRef3\aim\set(owner parentStruct) != 0
            return: 10
        text :@KernelLmx sys.toLmx(arena root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/shared_ref_3.lm2:50**
```
        if: length(text) != Memory\text\measure(expected) || Memory\left_right_count\compare((cast: (@char) text\storage) expected Memory\text\measure(expected)) != 0
            return: 5
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/shared_ref_3.lm2:53**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0 || length(text2) != length(text) || Memory\left_right_count\compare((cast: (@char) text2\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/refused_name_words.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/shared_ref_2.lm2:6**
```
# The graph: Root holds A and B, written in that order; A's place next is declared `:@B 0`, B's place next `:@A 0`.
# The program aims the places at run time, after the base text is read: the cycle is made at run time, after A and B are read: A\next is aimed at B, B\next at A.
# The checks: sys.toLmx gives a text that is EXACTLY the expected text below; sys.fromLmx of it and sys.toLmx again give the same bytes;
# and the identity holds in the restored graph: A's place reaches B, B's place reaches A, and following A's place and then the place next of B gives A again (A\next@\next@ is A). Each failed check returns its own code (set-up 1 to 3, texts 4 to 7, set-up 8 to 10, identity 11 to 15).
# The expected text is the Writer's own markup, as mac-sonnet's run printed it for slice 1 (no trailing line break): a Structure is `name(` ... `)`,
```
**lmx-dev/kernel-3/tests/shared_ref_2.lm2:34**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/shared_ref_2.lm2:50**
```
        if: SharedRef2\aim\set(aNext b) != 0 || SharedRef2\aim\set(bNext a) != 0
            return: 10
        text :@KernelLmx sys.toLmx(arena root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/shared_ref_2.lm2:56**
```
        if: length(text) != Memory\text\measure(expected) || Memory\left_right_count\compare((cast: (@char) text\storage) expected Memory\text\measure(expected)) != 0
            return: 5
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/shared_ref_2.lm2:59**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0 || length(text2) != length(text) || Memory\left_right_count\compare((cast: (@char) text2\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/root_call_translate.lm2:15**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/empty_value.lm2:16**
```
    filled :[]char
    taken :[]int
# the copy is asked of a Structure without `models`: an old fault of 222 keeps sys.toLmx from writing a copy that holds `models :[]Model []`
Plain:
    middle :[]char ""
```
**lmx-dev/kernel-3/tests/empty_value.lm2:45**
```
        Block\taken := none
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :@KernelLmx sys.toLmx(arena @Block)
        if: text = 0
            return: 1
```
**lmx-dev/kernel-3/tests/empty_value.lm2:64**
```
        if: type(Block\middle) != type(Block\unfilled)
            return: 9
        read :@KernelLmx sys.fromLmx(arena text)
        if: read = 0
            return: 10
```
**lmx-dev/kernel-3/tests/empty_value.lm2:67**
```
        if: read = 0
            return: 10
        again :@KernelLmx sys.toLmx(arena read)
        if: again = 0
            return: 11
```
**lmx-dev/kernel-3/tests/empty_value.lm2:75**
```
            return: 13
        copied :@KernelLmx copy(@Plain)
        twin :@KernelLmx sys.toLmx(arena copied)
        if: twin = 0
            return: 14
```
**lmx-dev/kernel-3/tests/sljit_c_wrappers.lm2:43**
```
        source :@char "include: \"<string.h>\"\ninclude: \"<stdlib.h>\"\nProbe:\n    texts:\n        first :@char\n        second :@char\n        return: int\n        length:\n            size :size_t c.strlen(first)\n            return: (cast: (int) size) * 100 + (cast: (int) c.strlen(second))\n        copied:\n            room :@char (cast: (@char) c.malloc(64U))\n            if: room = 0\n                return: -1\n            c.strcpy(room first)\n            c.strcat(room second)\n            size :int c.strlen(room)\n            c.free(room)\n            return: size\nProbe\\texts\\length(\"a\" \"a\")\nProbe\\texts\\copied(\"a\" \"a\")\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_c_wrappers.lm2:52**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 3
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 4
```
**lmx-dev/kernel-3/tests/l1_graph.lm2:169**
```
            if: text = 0
                return: 60
            root :@KernelLmx sys.fromLmx(arena text)
            if: root = 0 || L1Graph\slots\count(root) != 4U
                return: 61
```
**lmx-dev/kernel-3/tests/shared_ref_1.lm2:6**
```
# The graph: Root holds X (a Structure with v :int 7) and Holder, whose two pointer places p and q are declared `:@X 0` in the base text.
# The program aims the places at run time, after the base text is read: Holder\p and Holder\q are both aimed at X, the same address.
# The checks: sys.toLmx gives a text that is EXACTLY the expected text below; sys.fromLmx of it and sys.toLmx again give the same bytes;
# and the identity holds in the restored graph: p and q are one address after the restore, and that address is X. Each failed check returns its own code (set-up 1 to 3, texts 4 to 7, set-up 8 to 10, identity 11 to 15).
# The expected text is the Writer's own markup, as mac-sonnet's run printed it for slice 1 (no trailing line break): a Structure is `name(` ... `)`,
```
**lmx-dev/kernel-3/tests/shared_ref_1.lm2:35**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/shared_ref_1.lm2:51**
```
        if: SharedRef1\aim\set(p xStruct) != 0 || SharedRef1\aim\set(q xStruct) != 0
            return: 10
        text :@KernelLmx sys.toLmx(arena root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/shared_ref_1.lm2:57**
```
        if: length(text) != Memory\text\measure(expected) || Memory\left_right_count\compare((cast: (@char) text\storage) expected Memory\text\measure(expected)) != 0
            return: 5
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/shared_ref_1.lm2:60**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0 || length(text2) != length(text) || Memory\left_right_count\compare((cast: (@char) text2\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/parser_twice.lm2:4**
```

# parser_twice.lm2 (haiku, 28 December 2026; sonnet, for 231: two parsers in one context, the test of apply_231_parser.py). The opener makes the child
# Thread of parser_service.lm2 (its default parser is the first, made by the opener). In the child: the first parser answers sys.fromLmx (the source is read,
# a graph is given); then a second parser is started with ParserService\arena_thread\start(arena of the current Thread, the Thread); the second answers
# asked_of by its own address (kind reading: a reply of length 3 whose graph is in its slot); then the first answers sys.fromLmx again.
```
**lmx-dev/kernel-3/tests/parser_twice.lm2:6**
```
# Thread of parser_service.lm2 (its default parser is the first, made by the opener). In the child: the first parser answers sys.fromLmx (the source is read,
# a graph is given); then a second parser is started with ParserService\arena_thread\start(arena of the current Thread, the Thread); the second answers
# asked_of by its own address (kind reading: a reply of length 3 whose graph is in its slot); then the first answers sys.fromLmx again.
# Each failure leaves its own exit code: 40 the first reading, 41 the start, 42 the second is the default, 43 no reply, 44 the reply is not of length 3,
# 45 the reply has no graph, 46 the first answers no more. 0 with the line PASS.
```
**lmx-dev/kernel-3/tests/parser_twice.lm2:52**
```
                default :@KernelLmx (cast: (@KernelLmx) (roots\parser)@)
                # 1: the first parser (the default) answers: the source is read
                first :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source count)))
                if: first = 0
                    Platform\code\exit(40)
```
**lmx-dev/kernel-3/tests/parser_twice.lm2:72**
```
                    Platform\code\exit(45)
                # 4: the first parser answers again after the second one has answered
                again :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source count)))
                if: again = 0
                    Platform\code\exit(46)
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:6**
```
# The graph: Root holds Holder, whose place p is declared `:@Inside 0`, and Inside (v :int 7). A second graph, read from its own text, holds Outside (v :int 9), which is not in the saved root.
# The program aims the places at run time, after the base text is read: Holder\p is aimed at Outside, a Structure that is not in what is saved.
# The checks: the program aims the place at Outside; sys.toLmx must give 0 (refused), and the refusal must name the place Holder\p,
# returning a code (4, 5, 6 for the failed checks; 8 to 12 for the set-up).
# The expected text is the Writer's own markup, as mac-sonnet's run printed it for slice 1 (no trailing line break): a Structure is `name(` ... `)`,
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:11**
```
# a pointer place is `name :TYPE @path` with the declared TYPE (the page's form, line 55); a target written later is reached through the common
# ancestor, and a Structure whose parent is another's is a mention `name: Other` (case 4):
#   no printed text: sys.toLmx gives 0, and the refusal names the place Holder\p (the book says only that toLmx stops and names the place; the code is not defined here).
# What today's Writer does (read on 23 December on f472c8b6b, nothing run here; the printed forms: mac-sonnet's run on 1a47c49fa+b3ae4db17 gives the addresses, their slice 1 gives the forms above):
# - On the working tree of f472c8b6b (read here, not run): no membership test and no refusal, so the place prints as the decimal address of Outside (printer.lm2:450-478), and sys.toLmx returns a text, not 0.
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:13**
```
#   no printed text: sys.toLmx gives 0, and the refusal names the place Holder\p (the book says only that toLmx stops and names the place; the code is not defined here).
# What today's Writer does (read on 23 December on f472c8b6b, nothing run here; the printed forms: mac-sonnet's run on 1a47c49fa+b3ae4db17 gives the addresses, their slice 1 gives the forms above):
# - On the working tree of f472c8b6b (read here, not run): no membership test and no refusal, so the place prints as the decimal address of Outside (printer.lm2:450-478), and sys.toLmx returns a text, not 0.
# - On 1a47c49fa+b3ae4db17 mac-sonnet's run gave sys.toLmx = 0 with no place named (SHARED-REFS-20261223.md); the commit that changed this was not read here. In the f472c8b6b code read here, the only refusal on that path is an unnamed Structure TYPE (printer.lm2:311-319, code 1); Writer\arena_structure_to_int\refusal (writer.lm2:54-62) names the failing place.
# Corrected on 23 December after mac-sonnet's run (SHARED-REFS-20261223.md): the text is made with Literal\arena_bytes_count\text, the lookups start at root,
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:14**
```
# What today's Writer does (read on 23 December on f472c8b6b, nothing run here; the printed forms: mac-sonnet's run on 1a47c49fa+b3ae4db17 gives the addresses, their slice 1 gives the forms above):
# - On the working tree of f472c8b6b (read here, not run): no membership test and no refusal, so the place prints as the decimal address of Outside (printer.lm2:450-478), and sys.toLmx returns a text, not 0.
# - On 1a47c49fa+b3ae4db17 mac-sonnet's run gave sys.toLmx = 0 with no place named (SHARED-REFS-20261223.md); the commit that changed this was not read here. In the f472c8b6b code read here, the only refusal on that path is an unnamed Structure TYPE (printer.lm2:311-319, code 1); Writer\arena_structure_to_int\refusal (writer.lm2:54-62) names the failing place.
# Corrected on 23 December after mac-sonnet's run (SHARED-REFS-20261223.md): the text is made with Literal\arena_bytes_count\text, the lookups start at root,
# and the pointer record is written and read through the record itself, (cast: (@@) cell). Not run: check_file only; the run is mac-sonnet's. Not verified
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:29**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:43**
```
        if: outsideBytes = 0
            return: 10
        outsideRoot :@KernelLmx sys.fromLmx(arena outsideBytes)
        if: outsideRoot = 0
            return: 10
```
**lmx-dev/kernel-3/tests/shared_ref_5.lm2:51**
```
        if: SharedRef5\aim\set(p outside) != 0
            return: 12
        text :@KernelLmx sys.toLmx(arena root)
        if: text != 0
            return: 4
```
**lmx-dev/kernel-3/tests/translate_same_path.lm2:10**
```
        source :@char "Memory:\n    count_size:\n        count :size_t\n        size :size_t\n        return: @\n        allocate:\n            return: 0\nProbe:\n    import: @layout\n    return: int\n    run:\n        mine :@ Memory\\count_size\\allocate(1U 1U)\n        made :@ sys\\memory\\count_size\\allocate(1U 1U)\n        return: (cast: (int) (mine = 0)) * 10 + (cast: (int) (made != 0))\nProbe\\run()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_said.lm2:24**
```
        LowerOut\text_word_to_int\add(source "(a)\n            strange: b\n            return: b\n        second:\n            return: unheard(a)\n        third:\n            return: a\n")
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source\bytes source\used))
        lowered :@KernelLmx sys.fromLmx(arena text)
        if: lowered = 0
            return: 2
```
**lmx-dev/kernel-3/tests/shared_ref_4.lm2:6**
```
# The graph: Root holds A (a Structure that holds S, with v :int 3) and B, a Structure with one cell `cell :int 0`; the address of S is written into that cell. No copy of S anywhere.
# The program aims the places at run time, after the base text is read: the program writes the address of S (the record of A\S) into the one cell of B, the slot of B's storage; no copy of S.
# The checks: sys.toLmx gives a text that is EXACTLY the expected text below; sys.fromLmx of it and sys.toLmx again give the same bytes;
# and the identity holds in the restored graph: after the restore, A has its own S with v, and B has no v of its own; its one cell is the path word A\S, not a nested Structure. No identity of addresses is required. Each failed check returns its own code (set-up 1 to 3, texts 4 to 7, set-up 8 to 10, identity 11 to 15).
# The expected text is the Writer's own markup, as mac-sonnet's run printed it for slice 1 (no trailing line break): a Structure is `name(` ... `)`,
```
**lmx-dev/kernel-3/tests/shared_ref_4.lm2:35**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/shared_ref_4.lm2:52**
```
        bCells :@@ (cast: (@@) bStruct\storage)
        bCells[0] := (cast: (@) sStruct)
        text :@KernelLmx sys.toLmx(arena root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/shared_ref_4.lm2:58**
```
        if: length(text) != Memory\text\measure(expected) || Memory\left_right_count\compare((cast: (@char) text\storage) expected Memory\text\measure(expected)) != 0
            return: 5
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/shared_ref_4.lm2:61**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0 || length(text2) != length(text) || Memory\left_right_count\compare((cast: (@char) text2\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/interpreter_record_begin.lm2:40**
```
    run:
        failed :int 0
        if: InterpreterRecordBegin\text_expected\gives("Holder:\n    p :@char \"abcdefgh\"\n    q :@int 0\n    m :@char \"z\"\nProbe:\n    import: @layout\n    return: int\n    run:\n        ints :[]int [1 2 3]\n        Holder\\q := @ints[1]\n        bytes :[]char \"abcdefgh\"\n        Holder\\m := @bytes[3]\n        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n        text :@KernelLmx sys.toLmx(arena @Holder)\n        if: text = 0\n            return: 1\n        if: length(text) = 0U\n            return: 2\n        return: 0\n" 0) = 0
            c.printf("case 1\n")
            failed := 1
```
**lmx-dev/kernel-3/tests/parser_set.lm2:167**
```
            if: text = 0
                return: 0
            read :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) text))
            document :@P0Document Reader\arena_source_count\read(arena source count)
            if: document = 0
```
**lmx-dev/kernel-3/tests/platforms_asked.lm2:14**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            made :@KernelLmx sys.translate(sys.fromLmx(arena text))
            if: made = 0
                return: 0
```
**lmx-dev/kernel-3/tests/decimal_print.lm2:3**
```
include: "<stddef.h>"

# A DECIMAL RECORD AS TEXT (opus, 24 December): a graph with decimal fields is printed (Writer, sys.toLmx's text) with no library, the spelling reads back to the same 16 bytes,
# the exponent too (0.10 stays 0.10), and the text of the second graph is the text of the first
DecimalPrintCheck:
```
**lmx-dev/kernel-3/tests/sljit_loop_stop.lm2:17**
```
        source :@char "Endless:\n    return: int\n    run:\n        n :size_t 0U\n        while: 1 = 1\n            n := n + 1U\n        return: 6\nEndless\\run()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_loop_stop.lm2:26**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 3
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 4
```
**lmx-dev/kernel-3/tests/sljit_procedures.lm2:134**
```
        source :@char "Probe:\n    g_bump:\n        @int: p\n        int: v\n        bump:\n            if: v = 0\n                return\n            p[0] := p[0] + v\n    ---\n    g_def:\n        int: a\n        b :int a + 1\n        return: int\n        calc:\n            return: a * 10 + b\n    ---\n    g_bumped:\n        int: a b\n        return: int\n        bumped:\n            x :int 0\n            x := a\n            Probe\\g_bump\\bump(@x b)\n            return: x\n    ---\n    g_twice:\n        int: a b\n        return: int\n        twice:\n            x :int 0\n            x := a\n            Probe\\g_bump\\bump(@x b)\n            Probe\\g_bump\\bump(@x 1)\n            return: x * 3\n    ---\n    g_left_out:\n        int: a b\n        return: int\n        left_out:\n            return: Probe\\g_def\\calc(a) + b\n    ---\n    g_given:\n        int: a b\n        return: int\n        given:\n            return: Probe\\g_def\\calc(a b)\n    ---\nProbe\\g_bumped\\bumped(1, 2)\nProbe\\g_twice\\twice(1, 2)\nProbe\\g_left_out\\left_out(1, 2)\nProbe\\g_given\\given(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_procedures.lm2:143**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/to_lmx_fresh.lm2:19**
```
        Root\Holder\p := @(Root\X)
        Root\Holder\q := @(Root\X)
        text :@KernelLmx sys.toLmx(arena @Root)
        other :@KernelLmx sys.toLmx(fresh @Root)
        if: text = 0 || other = 0
```
**lmx-dev/kernel-3/tests/to_lmx_fresh.lm2:20**
```
        Root\Holder\q := @(Root\X)
        text :@KernelLmx sys.toLmx(arena @Root)
        other :@KernelLmx sys.toLmx(fresh @Root)
        if: text = 0 || other = 0
            return: 4
```
**lmx-dev/kernel-3/tests/pointer_path_nested.lm2:30**
```
        Rings\Right\Under\other := @(Rings\Left)
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :@KernelLmx sys.toLmx(arena @Links)
        if: text = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_sizes.lm2:127**
```
        source :@char "Probe:\n    import: @layout\n    g_system:\n        int: a b\n        return: int\n        system:\n            return: (cast: (int) sizeof(int)) + (cast: (int) sizeof(char)) * 10 + (cast: (int) sizeof(@)) * 100 + (cast: (int) sizeof(size_t)) * 1000 + a + b\n    ---\n    g_wide:\n        int: a b\n        return: int\n        wide:\n            return: (cast: (int) sizeof(double)) + (cast: (int) sizeof(float)) * 10 + (cast: (int) sizeof(long)) * 100 + (cast: (int) sizeof(ldouble)) * 1000 + a - b\n    ---\n    g_records:\n        int: a b\n        return: int\n        records:\n            return: (cast: (int) sizeof(KernelLmx)) * a + (cast: (int) sizeof(KernelTypeFields)) * b\n    ---\n    g_allocating:\n        int: a b\n        return: int\n        allocating:\n            p :@int (cast: (@int) Memory\\count_size\\allocate(4U sizeof(int)))\n            p[0] := a\n            p[3] := b\n            r :int 0\n            r := p[0] * 3 + p[3]\n            Memory\\address\\free(p)\n            return: r\n    ---\n    g_counted:\n        int: a b\n        return: int\n        counted:\n            n :size_t 0U\n            n := sizeof(int) * 8U + sizeof(short)\n            return: (cast: (int) n) + a * b\n    ---\nProbe\\g_system\\system(1, 2)\nProbe\\g_wide\\wide(1, 2)\nProbe\\g_records\\records(1, 2)\nProbe\\g_allocating\\allocating(1, 2)\nProbe\\g_counted\\counted(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_sizes.lm2:136**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/refused_rows_c.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/interpreter_sys.lm2:47**
```
                return: 9
        # `sys.translate(S)`, the Structure alone
        if: InterpreterSys\text_expected\gives("main:\n    import: @layout\n    return: int\n    run:\n        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n        source :@char \"G:\\n    return: int\\n    run:\\n        return: 1\\nG\\\\run()\\n\"\n        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))\n        graph :@KernelLmx sys.fromLmx(arena text)\n        if: graph = 0\n            return: 100\n        made :@KernelLmx sys.translate(graph)\n        if: made = 0\n            return: 101\n        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)\n        return: (cast: (int) length(answer\\errors))\n" 0ULL) = 0
            return: 1
        # with the arena written
```
**lmx-dev/kernel-3/tests/interpreter_sys.lm2:50**
```
            return: 1
        # with the arena written
        if: InterpreterSys\text_expected\gives("main:\n    import: @layout\n    return: int\n    run:\n        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n        source :@char \"G:\\n    return: int\\n    run:\\n        return: 1\\nG\\\\run()\\n\"\n        text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))\n        graph :@KernelLmx sys.fromLmx(arena text)\n        if: graph = 0\n            return: 100\n        made :@KernelLmx sys.translate(arena graph)\n        if: made = 0\n            return: 101\n        answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)\n        return: (cast: (int) length(answer\\errors))\n" 0ULL) = 0
            return: 2
        return: 0
```
**lmx-dev/kernel-3/tests/to_lmx_nested_refused.lm2:15**
```
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(me)
        Root\A\next := @(Root\B)
        text :@KernelLmx sys.toLmx(arena @(Root\A))
        if: text != 0
            return: 4
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip.lm2:2**
```
include: "<stddef.h>"
# sys_names_roundtrip (mac-haiku, 28 December 2026; opus's row 4): a group with Russian and Greek names is read by sys.fromLmx, written by sys.toLmx, read again and written again: the same bytes, so the names are kept. Expected 0. The pattern is that of shared_ref_1 (the team's test on 229), without its lookups.
SysNamesRoundtrip:
    import: @layout
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip.lm2:14**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip.lm2:17**
```
        if: root = 0
            return: 3
        text :@KernelLmx sys.toLmx(arena root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip.lm2:20**
```
        if: text = 0
            return: 4
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip.lm2:23**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0 || length(text2) != length(text) || Memory\left_right_count\compare((cast: (@char) text2\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/walk_random_gen.lm2:339**
```
            value:
                size_t: count := tbuf_used
                graph :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, tbuf, count)))
                if: graph = 0
                    evwhy := 1U
```
**lmx-dev/kernel-3/tests/step_find_missing.lm2:8**
```
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :[]char "Row:\n    first :int 5"
        doc :@ sys.fromLmx(text)
        absent :@@ Names\arena_structure_bytes_count\step(arena (cast: (@KernelLmx) doc) "Rows" 4U)
        return: (cast: (int) (absent != 0))
```
**lmx-dev/kernel-3/tests/refused_rows_b.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/l1_two_routes.lm2:5**
```

# ONE L1 TEXT BY THE TWO ROUTES of its reading (the lead, 20 December; the switch of the reading of L1 to the one Reader,
# kernel/l1_graph.lm2): by the one Reader in this Thread (L1Graph\arena_bytes_count\read) and by the parser service (sys.fromLmx).
# The two graphs are walked side by side: each cell of one beside the cell at its place in the other, each written as one line (its depth,
# its kind, its name, the TYPE of what it holds with a star for each step of a pointer, and how many cells it holds). A cell named by a
```
**lmx-dev/kernel-3/tests/l1_two_routes.lm2:171**
```
                outcome := 2
            if: outcome = 0
                service :@KernelLmx sys.fromLmx(arena text)
                if: service = 0
                    Platform\text\line("the parser service answers no graph:")
```
**lmx-dev/kernel-3/tests/parser_random.lm2:3318**
```
                # family 8, and a family 10 source with an 81-dash line: the grammar refuses the source, so the parser must refuse it too (any code)
                if: current_family = 8U || expect_refused = 1U
                    refused_graph :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, text, text_used)))
                    if: refused_graph != 0
                        report\run(8U, "a source the grammar refuses is accepted", "", 0)
```
**lmx-dev/kernel-3/tests/parser_random.lm2:3331**
```
                        Document\document\close(expected_refusal)
                    return
                graph :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, text, text_used)))
                if: graph = 0
                    refusal :@P0Document Reader\arena_source_count\read(arena, text, text_used)
```
**lmx-dev/kernel-3/tests/parser_random.lm2:3359**
```
                    return
                Memory\address\free(actual)
                printed :@KernelLmx sys.toLmx(arena graph)
                if: printed = 0
                    # html/LMX_grammar.en.md, 2.8 (the Mix document): a Mix mark outside a string is a superstructure of the language, not
```
**lmx-dev/kernel-3/tests/parser_random.lm2:3384**
```
                    found_from := where + needle_count
                    rec_at := rec_at + needle_count + 1U
                again :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, (cast: (@char) printed\storage), length(printed))))
                if: again = 0
                    printed_refusal :@P0Document Reader\arena_source_count\read(arena, (cast: (@char) printed\storage), length(printed))
```
**lmx-dev/kernel-3/tests/post_node.lm2:39**
```
        source :@char "Calc:\n    return: int\n    seven:\n        return: 7\nTake:\n    value :int\n    got :int 0\n    add:\n        Take\\got += value\nProbe:\n    return: int\n    run:\n        me :@ Thread.ref_lmx\\current()\n        post:\n            ask:\n                me\\Calc\\seven()\n            answer:\n                Take\\add\n        return: 0\nProbe\\run()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/printer.lm2:681**
```
                Platform\text\line("refused by the Builder")
                return: 1
            text :@KernelLmx sys.toLmx(arena graph)
            failed :int 0
            known :int 0
```
**lmx-dev/kernel-3/tests/sljit_int.lm2:314**
```
        source :@char "Probe:\n    g_bits:\n        int: a b\n        return: int\n        bits:\n            return: a < b ? ((+a & 037) << 2) | (b & 0x3) : (~a ^ b) >> 2\n    ---\n    g_plain:\n        int: a b\n        return: int\n        plain:\n            return: a * b + a - b\n    ---\n    g_grouped:\n        int: a b\n        return: int\n        grouped:\n            return: (a + b) * 2 - -a\n    ---\n    g_literal:\n        int: a b\n        return: int\n        literal:\n            return: 7\n    ---\n    g_compared:\n        int: a b\n        return: int\n        compared:\n            return: (a < b) + (a <= b) * 2 + (a > b) * 4 + (a >= b) * 8 + (a = b) * 16 + (a != b) * 32\n    ---\n    g_local:\n        int: a b\n        return: int\n        local:\n            c :int a\n            return: c + b\n    ---\n    g_sumto:\n        int: a b\n        return: int\n        sumto:\n            s :int 0\n            i :int 0\n            while: i < a\n                i := i + 1\n                if: i = b\n                    continue\n                if: i > 1000\n                    break\n                s := s + i\n            return: s\n    ---\n    g_branch:\n        int: a b\n        return: int\n        branch:\n            r :int 0\n            if: a < b && !(a = 0)\n                r := 1\n            else:\n                if: a >= b || b = 4\n                    r := 2\n                else:\n                    r := 3\n            if: a != b\n                r := r + 10\n            return: r\n    ---\n    g_shadow:\n        int: a b\n        return: int\n        shadow:\n            x :int a\n            if: a > 0\n                x :int b\n                x := x + 1\n                a := x\n            return: x + a\n    ---\n    g_early:\n        int: a b\n        return: int\n        early:\n            i :int 0\n            while: i < a\n                j :int i * i\n                if: j > b\n                    return: i\n                i := i + 1\n            return: 0 - 1\n    ---\n    g_circuit:\n        int: a b\n        return: int\n        circuit:\n            n :int 0\n            if: a != 0 && 100000 > a * 0 + b\n                n := 1\n            if: a = 0 || b > 0\n                n := n + 2\n            return: n\n    ---\n    g_divided:\n        int: a b\n        return: int\n        divided:\n            return: a / b\n    ---\n    g_called:\n        int: a b\n        return: int\n        called:\n            return: Probe\\g_plain\\plain(a, b)\n    ---\n    g_doubled:\n        int: a b\n        return: int\n        doubled:\n            d :double a\n            return: b\n    ---\n    g_chain:\n        int: a b c\n        return: int\n        chain:\n            return: a - b - c\n    ---\n    g_negated:\n        int: a b\n        return: int\n        negated:\n            return: -(a * b)\n    ---\n    g_nested:\n        int: a b\n        return: int\n        nested:\n            return: ((a + (b * 2)) * (a - (b - 3))) - (a)\n    ---\n    g_one:\n        int: a\n        return: int\n        one:\n            return: a * 3 - 2\n    ---\n    g_four:\n        int: a b c d\n        return: int\n        four:\n            return: (a - b) * c + d - a\n    ---\n    g_maximum:\n        int: a b\n        return: int\n        maximum:\n            return: 2147483647\n    ---\n    g_deep31:\n        int: a b\n        return: int\n        deep31:\n            return: (((((((((((((((((((((((((((((((a)))))))))))))))))))))))))))))))\n    ---\n    g_five:\n        int: a b c d e\n        return: int\n        five:\n            return: a + b + c + d + e\n    ---\n    g_big:\n        int: a b\n        return: int\n        big:\n            return: 2147483648\n    ---\n    g_deep33:\n        int: a b\n        return: int\n        deep33:\n            return: (((((((((((((((((((((((((((((((((a)))))))))))))))))))))))))))))))))\nProbe\\g_bits\\bits(1, 2)\nProbe\\g_plain\\plain(1, 2)\nProbe\\g_grouped\\grouped(1, 2)\nProbe\\g_literal\\literal(1, 2)\nProbe\\g_compared\\compared(1, 2)\nProbe\\g_local\\local(1, 2)\nProbe\\g_sumto\\sumto(1, 2)\nProbe\\g_branch\\branch(1, 2)\nProbe\\g_shadow\\shadow(1, 2)\nProbe\\g_early\\early(1, 2)\nProbe\\g_circuit\\circuit(1, 2)\nProbe\\g_divided\\divided(1, 2)\nProbe\\g_called\\called(1, 2)\nProbe\\g_doubled\\doubled(1, 2)\nProbe\\g_chain\\chain(1, 2, 3)\nProbe\\g_negated\\negated(1, 2)\nProbe\\g_nested\\nested(1, 2)\nProbe\\g_one\\one(1)\nProbe\\g_four\\four(1, 2, 3, 4)\nProbe\\g_maximum\\maximum(1, 2)\nProbe\\g_deep31\\deep31(1, 2)\nProbe\\g_five\\five(1, 2, 3, 4, 5)\nProbe\\g_big\\big(1, 2)\nProbe\\g_deep33\\deep33(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_int.lm2:323**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/to_lmx_nested_later.lm2:16**
```
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(me)
        Root\A\next := @(Root\B)
        text :@KernelLmx sys.toLmx(arena @Root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/to_lmx_nested_later.lm2:20**
```
            return: 4
        c.fputs((cast: (@char) text\storage) c.stderr)
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/to_lmx_nested_later.lm2:23**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0
            return: 7
```
**lmx-dev/kernel-3/tests/refused_rows_a.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/refused_rows_e.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/owner_lent.lm2:19**
```
        source :@char "r :int OwnerLent\\Outer\\calc()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/os_native_rows.lm2:15**
```
        if: made = 0
            return: 21
        root :@KernelLmx sys.fromLmx(arena made)
        if: root = 0
            return: 22
```
**lmx-dev/kernel-3/tests/refused_rows_d.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/interpreter_empty_value.lm2:40**
```
    run:
        failed :int 0
        if: InterpreterEmptyValue\text_expected\gives("Model:\n    n :int 0\nBlock:\n    middle :[]char \"\"\n    ints :[]int []\n    models :[]Model []\n    unfilled :[]char\n    unfilled_ints :[]int\n    filled :[]char\n    taken :[]int\nPlain:\n    middle :[]char \"\"\n    ints :[]int []\n    unfilled :[]char\n    unfilled_ints :[]int\nProbe:\n    import: @layout\n    text_needle:\n        text :@KernelLmx\n        needle :@char\n        return: int\n        has:\n            count :size_t Memory\\text\\measure(needle)\n            bytes :@char (cast: (@char) text\\storage)\n            at :size_t 0U\n            while: at + count <= length(text)\n                if: Memory\\left_right_count\\compare(bytes + at needle count) = 0\n                    return: 1\n                at += 1U\n            return: 0\n    ---\n    return: int\n    run:\n        blank :[]char \"\"\n        none :[]int []\n        Block\\filled := blank\n        Block\\taken := none\n        arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n        text :@KernelLmx sys.toLmx(arena @Block)\n        if: text = 0\n            return: 1\n        if: Probe\\text_needle\\has(text \"middle :[]char \\\"\\\"\") = 0\n            return: 2\n        if: Probe\\text_needle\\has(text \"ints :[]int []\") = 0\n            return: 3\n        if: Probe\\text_needle\\has(text \"unfilled :[]char \\\"\") != 0\n            return: 4\n        if: Probe\\text_needle\\has(text \"unfilled_ints :[]int [\") != 0\n            return: 5\n        if: Probe\\text_needle\\has(text \"filled :[]char \\\"\\\"\") = 0\n            return: 6\n        if: Probe\\text_needle\\has(text \"taken :[]int []\") = 0\n            return: 7\n        if: length(Block\\middle) != 0U || length(Block\\unfilled) != 0U\n            return: 8\n        if: type(Block\\middle) != type(Block\\unfilled)\n            return: 9\n        read :@KernelLmx sys.fromLmx(arena text)\n        if: read = 0\n            return: 10\n        again :@KernelLmx sys.toLmx(arena read)\n        if: again = 0\n            return: 11\n        if: Probe\\text_needle\\has(again \"middle :[]char \\\"\\\"\") = 0 || Probe\\text_needle\\has(again \"ints :[]int []\") = 0\n            return: 12\n        if: Probe\\text_needle\\has(again \"unfilled :[]char \\\"\") != 0 || Probe\\text_needle\\has(again \"unfilled_ints :[]int [\") != 0\n            return: 13\n        copied :@KernelLmx copy(@Plain)\n        twin :@KernelLmx sys.toLmx(arena copied)\n        if: twin = 0\n            return: 14\n        if: Probe\\text_needle\\has(twin \"middle :[]char \\\"\\\"\") = 0 || Probe\\text_needle\\has(twin \"ints :[]int []\") = 0\n            return: 15\n        if: Probe\\text_needle\\has(twin \"unfilled :[]char \\\"\") != 0 || Probe\\text_needle\\has(twin \"unfilled_ints :[]int [\") != 0\n            return: 16\n        return: 0\n" 0) = 0
            c.printf("case 1\n")
            failed := 1
```
**lmx-dev/kernel-3/tests/sljit_places.lm2:2472**
```
        source :@char "Probe:\n    import: @layout\n    all:\n        return: int\n        spelled:\n            r0 :@KernelLmx 0\n            r1 :@LmxDecimal 0\n            r2 :@LmxReal 0\n            r3 :@KernelTypeFields 0\n            r4 :@KernelRootFields 0\n            r5 :@KernelLinkFields 0\n            r6 :@KernelIndexedAssociationFields 0\n            r7 :@KernelConversionFields 0\n            r8 :@KernelCommonFields 0\n            r9 :@P0Document 0\n            r10 :@ReadState 0\n            r11 :@ReadList 0\n            r12 :@DoorDocument 0\n            r13 :@DoorInput 0\n            r14 :@ExchangeWait 0\n            r15 :@ExchangeLeaving 0\n            r16 :@PostParts 0\n            r17 :@ExchangeAsk 0\n            r18 :@KernelChunk 0\n            r19 :@KernelOwned 0\n            r20 :@KernelArena 0\n            r21 :@KernelSeen 0\n            r22 :@KernelCellMemo 0\n            r23 :@KernelPages 0\n            r24 :@KernelSet 0\n            r25 :@KernelRelocation 0\n            r26 :@KernelTableJournal 0\n            r27 :@KernelTypeIndex 0\n            r28 :@KernelContext 0\n            r29 :@ExecutorFields 0\n            r30 :@ReservationFields 0\n            r31 :@OrphanFields 0\n            r32 :@TransferFields 0\n            r33 :@TransferPairFields 0\n            r34 :@NativeEntryFields 0\n            r35 :@MessageFields 0\n            r36 :@ThreadFields 0\n            r37 :@KernelCRow 0\n            r38 :@KernelNativeRow 0\n            r39 :@ScheduleFields 0\n            r40 :@ManagerFields 0\n            r41 :@PostFields 0\n            r42 :@PostInboxSlotFields 0\n            r43 :@PostLinkFields 0\n            r44 :@PostCursorFields 0\n            r45 :@ServiceFields 0\n            r46 :@ServiceEntryFields 0\n            r47 :@DeliverServiceFields 0\n            r48 :@CheckpointFields 0\n            r49 :@CollectionFields 0\n            r50 :@RunningWorkFields 0\n            r51 :@ProcessDeadlineFields 0\n            r52 :@CallbackFields 0\n            r53 :@RetentionVisitFields 0\n            r54 :@ReparentFields 0\n            r55 :@ReparentBranchFields 0\n            r56 :@ReparentEdgeFields 0\n            r57 :@ExecutorEnvelopeFields 0\n            r58 :@SysDiagnosticFields 0\n            r59 :@SysTranslateFields 0\n            r60 :@SysCompileFields 0\n            r61 :@ExecutorSettingsFields 0\n            r62 :@ExecutorRefusedFields 0\n            r63 :@ExecutorEnvironmentFields 0\n            r64 :@ExecutorExitFields 0\n            r65 :@PrinterState 0\n            r66 :@GraphWalkState 0\n            r67 :@WriterForm 0\n            r68 :@WriterState 0\n            r69 :@AddressTableFields 0\n            r70 :@GraphPutState 0\n            r71 :@GraphToolState 0\n            r72 :@GraphToolPairs 0\n            r73 :@L1CUses 0\n            r74 :@L1ExprJob 0\n            r75 :@L1FnName 0\n            r76 :@L1FnUnitFields 0\n            r77 :@L1StmtFrame 0\n            r78 :@AdmissionAxis 0\n            r79 :@AdmissionRow 0\n            r80 :@AdmissionWalk 0\n            r81 :@BuilderStep 0\n            r82 :@StaticValue 0\n            r83 :@InterpreterOuter 0\n            r84 :@InterpreterHead 0\n            r85 :@InitialPlace 0\n            r86 :@InterpreterState 0\n            r87 :@InterpreterFrame 0\n            r88 :@InterpreterLink 0\n            r89 :@ExpressionSign 0\n            r90 :@OperationList 0\n            r91 :@WalkType 0\n            r92 :@BuilderLevel 0\n            r93 :@BuilderLevels 0\n            r94 :@ScopeIndex 0\n            r95 :@PlaceEntry 0\n            r96 :@PlaceName 0\n            r97 :@PlaceList 0\n            r98 :@NeedTable 0\n            r99 :@CellAsked 0\n            r100 :@OwnerPlace 0\n            r101 :@NameHit 0\n            r102 :@FailureVisit 0\n            r103 :@PathVisit 0\n            r104 :@FailureList 0\n            r105 :@FailureValues 0\n            r106 :@HeadPlaces 0\n            r107 :@CallBinding 0\n            r108 :@OperationAnswer 0\n            r109 :@WalkState 0\n            r110 :@LowerText 0\n            return: 0\n    ---\nProbe\\all\\spelled()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_places.lm2:2481**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 3
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 4
```
**lmx-dev/kernel-3/tests/thread_of_read_graph.lm2:21**
```
            source :@char "A:\n    n :int 5\nWorker:\n    one:\n        x :int\n        return: int\n        add:\n            return: x + 1\n"
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0 || length(graph) < 2U
                return: 1
```
**lmx-dev/kernel-3/tests/refused_rows_f.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/field_call_text.lm2:3**
```
include: "<stddef.h>"

# sys.toLmx prints a field that holds the machine address of a method by the path that was written, before a store and after one of the same shape
FieldCallText:
    import: @layout
```
**lmx-dev/kernel-3/tests/field_call_text.lm2:39**
```
        if: arena = 0 || Types\arena_to_int\start(arena) != 0
            return: 1
        if: FieldCallText\text_words\holds(sys.toLmx(arena @Box) "held :@ @(go\\of)") = 0
            return: 2
        Box\held := @(Box\by\of)
```
**lmx-dev/kernel-3/tests/field_call_text.lm2:42**
```
            return: 2
        Box\held := @(Box\by\of)
        if: FieldCallText\text_words\holds(sys.toLmx(arena @Box) "held :@ @(by\\of)") = 0
            return: 3
        return: Box\held(4) - 8
```
**lmx-dev/kernel-3/tests/graph_tool.lm2:5**
```

# coder: the proof of the tool of the author (kernel/graph_tool.lm2), in two builds, with what it costs. The first is GraphToolCheck\make: it
# reads every source the file GT_SOURCES names (a path a line), each as sys.fromLmx reads a source, the Reader then the Builder, gives the
# graph to the tool, and the tool writes the source of one class, GraphBuilt_<n>, the code that builds a copy of that graph without a
# parsing; the class goes into the folder GT_OUT as graph_built_<n>.lm2. Beside them the first build writes graph_tool_run.lm2, the class
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:3**
```
include: "<stddef.h>"

# A field with an unnamed Structure, `part :@ ( fields )`, printed by sys.toLmx where it stands and read back by sys.fromLmx; two copies of it printed in one Structure are two after the reading.
# 0 where all is so, the number of the check otherwise
UnnamedFieldBox:
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:38**
```
    run:
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :@KernelLmx sys.toLmx(arena @UnnamedFieldBox)
        if: text = 0
            return: 1
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:43**
```
        if: UnnamedFieldText\text_needle\has(text "part :@ (") = 0 || UnnamedFieldText\text_needle\has(text "w :int 7") = 0
            return: 2
        read :@KernelLmx sys.fromLmx(arena text)
        if: read = 0
            return: 3
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:46**
```
        if: read = 0
            return: 3
        again :@KernelLmx sys.toLmx(arena read)
        if: again = 0
            return: 4
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:51**
```
        if: length(again) != length(text) || Memory\left_right_count\compare((cast: (@char) again\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 5
        pair :@KernelLmx sys.toLmx(arena @UnnamedFieldPair)
        if: pair = 0
            return: 6
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:56**
```
        if: UnnamedFieldText\text_needle\has(pair "inner :@ (") = 0 || UnnamedFieldText\text_needle\has(pair "b :@ ()") = 0
            return: 7
        pair_read :@KernelLmx sys.fromLmx(arena pair)
        if: pair_read = 0
            return: 8
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:61**
```
        # what the field of one graph holds is changed: the other one keeps its own
        UnnamedFieldBox\part\w := 70
        changed :@KernelLmx sys.toLmx(arena @UnnamedFieldBox)
        kept :@KernelLmx sys.toLmx(arena read)
        if: changed = 0 || UnnamedFieldText\text_needle\has(changed "w :int 70") = 0
```
**lmx-dev/kernel-3/tests/unnamed_field_text.lm2:62**
```
        UnnamedFieldBox\part\w := 70
        changed :@KernelLmx sys.toLmx(arena @UnnamedFieldBox)
        kept :@KernelLmx sys.toLmx(arena read)
        if: changed = 0 || UnnamedFieldText\text_needle\has(changed "w :int 70") = 0
            return: 9
```
**lmx-dev/kernel-3/tests/yield_frame.lm2:4**
```

# WHAT A SUSPENDED ACTIVATION RETAINS IS FRAME, NOT GRAPH (html/LMX_semantics #suspension: «They are neither published into the graph nor reloaded from source on resumption»;
# FROM-OPUS, 26 December 12:51, condition 5): the text that sys.toLmx writes of the producer's Structure is the same bytes before its first call and while its activation
# stands suspended, so what is read back from it holds no activation; the Thread has the cells it had. 0, or the number of the first part that is wrong
YieldFrame:
```
**lmx-dev/kernel-3/tests/yield_frame.lm2:25**
```
        if: cells != sizeof(ThreadFields) / sizeof(@)
            return: 1
        before :@KernelLmx sys.toLmx(arena @Box)
        if: Box\gen\next(3) != 3
            return: 2
```
**lmx-dev/kernel-3/tests/yield_frame.lm2:28**
```
        if: Box\gen\next(3) != 3
            return: 2
        after :@KernelLmx sys.toLmx(arena @Box)
        if: before = 0 || after = 0 || length(before) = 0U
            return: 3
```
**lmx-dev/kernel-3/tests/refused_rows_g.lm2:17**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/array_address_translate.lm2:13**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/parser_service.lm2:52**
```
                    i := i + 1U
                # LMX_grammar 5.7 (the second column): `A [*] B` is one operation, so the fields of the first source are x, the operation, r, y
                graph :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, sources[0], Memory\text\measure(sources[0]))))
                if: graph = 0 || length(graph) != 4U
                    Platform\code\exit(20)
```
**lmx-dev/kernel-3/tests/parser_service.lm2:61**
```
                round :size_t 0U
                while: round < 64U
                    if: sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena "a b" 3U))) = 0
                        Platform\code\exit(22)
                    round := round + 1U
```
**lmx-dev/kernel-3/tests/parser_service.lm2:75**
```
            same:
                count :size_t Memory\text\measure(source)
                served :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source count)))
                document :@P0Document Reader\arena_source_count\read(arena source count)
                if: document = 0
```
**lmx-dev/kernel-3/tests/parser_service.lm2:92**
```
            refused:
                count :size_t Memory\text\measure(source)
                if: sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source count))) != 0
                    Platform\code\exit(30)
                reply :@KernelLmx ParserService\arena_text_count\asked(arena source count)
```
**lmx-dev/kernel-3/tests/builder_continue.lm2:3**
```
# A ROOT CONTINUED WITH A TEXT (Builder\arena_root_bytes_count_refusal\continued): the graph of a first text takes a second one, and is cell for cell the graph of
# the two texts read as one (dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md). Each case builds both ways in one arena and compares the texts that
# sys.toLmx gives of the two roots, and then the cells themselves: the name, the family of the TYPE and, for a Structure, its own cells and its parent.
BuilderContinueCheck:
    import: @layout
```
**lmx-dev/kernel-3/tests/sljit_addresses.lm2:166**
```
        source :@char "Probe:\n    g_locals:\n        int: a b\n        return: int\n        locals:\n            x :int 0\n            src :int 0\n            src := a\n            Memory\\destination_source_count\\copy(@x @src 4U)\n            return: x + b\n    ---\n    g_formals:\n        int: a b\n        return: int\n        formals:\n            Memory\\destination_source_count\\copy(@a @b 4U)\n            return: a * 10 + b\n    ---\n    g_through:\n        int: a b\n        return: int\n        through:\n            x :int 0\n            q :@int @x\n            q[0] := a\n            return: x * 3 + b\n    ---\n    g_elements:\n        int: a b\n        return: int\n        elements:\n            p :@int (cast: (@int) Memory\\count_size\\allocate(4U 4U))\n            p[0] := a\n            p[1] := b\n            q :@int @(p[1])\n            q[0] := q[0] + 10\n            r :int 0\n            r := p[0] * 3 + p[1]\n            Memory\\address\\free(p)\n            return: r\n    ---\n    g_computed:\n        int: a b\n        return: int\n        computed:\n            p :@int (cast: (@int) Memory\\count_size\\allocate(4U 4U))\n            p[0] := a\n            p[1] := b\n            i :int 0\n            i := 1\n            q :@int 0\n            q := @(p[i])\n            r :int 0\n            r := q[0] + p[0] * 100\n            Memory\\address\\free(p)\n            return: r\n    ---\n    g_small:\n        int: a b\n        return: int\n        small:\n            c :byte 0\n            d :byte 0\n            c := (cast: (byte) a)\n            Memory\\destination_source_count\\copy(@d @c 1U)\n            return: d + b\n    ---\n    g_looped:\n        int: a b\n        return: int\n        looped:\n            i :int 0\n            sum :int 0\n            q :@int @i\n            while: i < 5\n                sum := sum + q[0] + a\n                q[0] := q[0] + 1\n            return: sum + b\n    ---\nProbe\\g_locals\\locals(1, 2)\nProbe\\g_formals\\formals(1, 2)\nProbe\\g_through\\through(1, 2)\nProbe\\g_elements\\elements(1, 2)\nProbe\\g_computed\\computed(1, 2)\nProbe\\g_small\\small(1, 2)\nProbe\\g_looped\\looped(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_addresses.lm2:175**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/int_field_named.lm2:4**
```

# g1138 (LMX_grammar 1138-1151): a branch under case: may bear the name of a TYPE. Tree\case\int\value is 8 by both roads (compiled, and the interpreter over the graph of the same
# text), and the graph of that text is written by sys.toLmx and read again the same. 0 where all three hold.
Tree:
    case:
```
**lmx-dev/kernel-3/tests/int_field_named.lm2:28**
```
        if: value = 0
            return: 3
        back :@KernelLmx sys.toLmx(arena graph)
        if: back = 0
            return: 4
```
**lmx-dev/kernel-3/tests/int_field_named.lm2:40**
```
        if: right = 0
            return: 5
        again :@KernelLmx sys.fromLmx(arena back)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/int_field_named.lm2:43**
```
        if: again = 0
            return: 6
        twice :@KernelLmx sys.toLmx(arena again)
        if: twice = 0 || length(twice) != length(back) || Memory\left_right_count\compare((cast: (@char) twice\storage) (cast: (@char) back\storage) length(back)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/sljit_call_index.lm2:77**
```
        source :@char "include: \"<stddef.h>\"\ninclude: \"<stdlib.h>\"\ninclude: \"<stdint.h>\"\ninclude: \"<string.h>\"\ninclude: \"<stdio.h>\"\ninclude: \"<setjmp.h>\"\ninclude: \"<limits.h>\"\ninclude: \"<errno.h>\"\ninclude: \"<time.h>\"\ninclude: \"<float.h>\"\ninclude: \"<sljitLir.c>\"\nos:\n    win:\n        include: \"<windows.h>\"\n        include: \"<direct.h>\"\n        include: \"<io.h>\"\n        include: \"<fcntl.h>\"\n    mac:\n        include: \"<unistd.h>\"\n        include: \"<dirent.h>\"\n        include: \"<pthread.h>\"\n        include: \"<sched.h>\"\n        include: \"<mach-o/dyld.h>\"\n        include: \"<sys/stat.h>\"\n        include: \"<fcntl.h>\"\n        include: \"<sys/wait.h>\"\n    default:\n        include: \"<unistd.h>\"\n        include: \"<dirent.h>\"\n        include: \"<pthread.h>\"\n        include: \"<sched.h>\"\n        include: \"<sys/stat.h>\"\n        include: \"<fcntl.h>\"\n        include: \"<sys/wait.h>\"\nfnptr: Calls_Body (arena :@KernelArena; lexical :@KernelLmx; result :@int) int\nfnptr: Calls_Host (lexical :@KernelLmx) int\nfnptr: Calls_Thunk (actuals :@@; result :@; failure :@; entry :@; graph :@) int\nfnptr: Exchange_Turned (item :@KernelLmx; end :int) int\nfnptr: Callback_Entry (argument :@) int\nfnptr: ProcessDeadline_Entry (payload :@) int\nfnptr: RunningWork_Call (argument :@) int\nfnptr: RunningWork_Bridge (payload :@) int\nfnptr: ThreadMail_ReceiveAdmit (arena :@KernelArena; payload :@KernelLmx; model :@KernelLmx; answer :@int) int\nfnptr: Thread_Enter (payload :@) int\nfnptr: SljitEmit_LinkEmitter (state :@@; counters :@size_t; slot :@@; depth :int; typed :@@KernelLmx) int\nfnptr: SljitUnit_Out (row :@; actuals :@@; result :@; failure :@) int\nfnptr: SljitForeign_Wrapper (actuals :@@; result :@; failure :@; entry :@; graph :@) int\nfnptr: SljitForeign_Out (row :@; actuals :@@; result :@; failure :@) int\nfnptr: SljitTime_Entry (thread :@; own :@) int\nprototype: __atomic_load_4(\n    place :@,\n    order :int,\n    return: uint\n) __atomic_load_8(\n    place :@,\n    order :int,\n    return: uint64_t\n) __atomic_store_4(\n    place :@,\n    value :uint,\n    order :int\n) __atomic_store_8(\n    place :@,\n    value :uint64_t,\n    order :int\n) __atomic_exchange_4(\n    place :@,\n    value :uint,\n    order :int,\n    return: uint\n)\nscalar:\n    time_t:\n        scalar: longlong\nstruct: KernelLmx\n    parent :@KernelLmx 0\n    length :size_t 0\n    storage :@ 0\nstruct: KernelArena\n    first :@KernelChunk 0\n    last :@KernelChunk 0\n    eternal_first :@KernelChunk 0\n    eternal_last :@KernelChunk 0\n    run :int 0\n    chunk_size :size_t 0\n    root :@KernelLmx 0\n    ready :int 0\n    context :@KernelContext 0\n    scratch :@KernelArena 0\n    mark :@KernelChunk 0\n    mark_first :@KernelChunk 0\n    mark_used :size_t 0\n    mark_owned :size_t 0\n    pages :@KernelPages 0\n    system_end :size_t 0\n    kernel_end :size_t 0\n    program_graph :@KernelLmx 0\n    lent :@KernelLmx 0\n    natives_sealed :@ 0\n    aimed_methods :@ 0\n    aimed_addresses :@ 0\n    aimed_left :@ 0\n    aimed_again :int 0\n    aimed_none :int 0\n    code_from :size_t 0\n    code_to :size_t 0\n    code_hidden :@ 0\n    allocated :size_t 0\n    collected :size_t 0\n    platforms :int 0\n    spelled_names :@@ 0\n    spelled_count :size_t 0\n    spelled_room :size_t 0\n    waits :@ 0\n    wait_last :ulonglong 0\n    suspended :@ 0\n    producers :@ 0\n    leaving :@ 0\n    leaving_last :@ 0\n    exchange :@ 0\n    main_due :int 0\n    turn_ended :int 0\n    interpreted :int 0\n    door :@ 0\n    catalogue :@LowerText 0\n    catalogue_whole :int 0\n    counting :int 0\n    grown :size_t 0\n    binds :size_t 0\n    prototyped :@ 0\n    free_names :@ 0\n    own_product :int 0\n    own_candidate :int 0\n    start_mode :int 0\n    memo :@ 0\n    listed :@ 0\nstruct: KernelPages\n    keys :@uintptr_t 0\n    chunks :@@KernelChunk 0\n    mask :size_t 0\n    count :size_t 0\n    shift :size_t 0\nstruct: KernelContext\n    packet :@ 0\n    item :@KernelLmx 0\n    whole :int 0\n    entry :@ 0\n    ticks :uint 0\n    now :ulong 0\n    graph :@KernelLmx 0\n    row :@KernelLmx 0\n    table :@ 0\nstruct: LowerText\n    bytes :@char 0\n    used :size_t 0\n    room :size_t 0\n    failed :int 0\ntls:\n    lmx_thread_current :@ 0\n    # the lowest address of the stack of this thread of the system, asked once (Platform\\stack_left)\n    lmx_stack_low :@ 0\nstruct: KernelChunk\n    next :@KernelChunk 0\n    capacity :size_t 0\n    used :size_t 0\n    bytes :@uchar 0\n    sealed :int 0\n    owned :size_t 0\nprototype:\n    l_Records_owner_index_to_ref_read_be5a8a55494ed327:\n        owner :@KernelLmx\n        index :size_t\n        return: @\n    l_Records_owner_above_to_ref_up_d3b878e841adda9b:\n        owner :@KernelLmx\n        return: @KernelLmx\n    l_Arrays_rank_to_ref_lmx_axes_e047aed9e67a7eb6:\n        rank :size_t\n        return: @KernelLmx\n    l_Thread_item_to_ref_lmx_graph_2214418ce9e9a350:\n        item :@KernelLmx\n        return: @KernelLmx\n    l_Thread_ref_lmx_current_11fec9454b0ba85f:\n        return: @KernelLmx\n    l_Platform_no_local_memory_end_14327fe6f9c09d70:\n        return: int\n    l_Arrays_extent_to_ref_byte_known_59718da12999a8cb:\n        extent :size_t\n        return: @byte\n    l_Arrays_offset_levels_axes_count_to_ref_l_f05a86763dd8365d:\n        offset :size_t\n        levels :size_t\n        axes :@KernelLmx\n        count :size_t\n        return: @KernelLmx\n    l_Memory_destination_value_count_fill_11cdaecbbbdc9fe5:\n        destination :@\n        value :int\n        count :size_t\nCallIndexC:\n    main:\n        return: int\n        run:\n            x :int 0\n            x := l_CallIndexC_read_temp_run_11a65cf1893a98e2(3, 7),\n            y :int 0\n            y := l_CallIndexC_write_temp_run_34cc9c075823a82f(3, 7),\n            return: x * 1000 + y\n    read_temp:\n        a :int\n        b :int\n        return: int\n        run:\n            lm_a1 :@KernelLmx l_Arrays_rank_to_ref_lmx_axes_e047aed9e67a7eb6(1U)\n            if: lm_a1 = 0\n                l_Platform_no_local_memory_end_14327fe6f9c09d70()\n            lm_x1 :@@ (cast: (@@) lm_a1\\storage)\n            lm_x1[0] := l_Arrays_extent_to_ref_byte_known_59718da12999a8cb(2U),\n            buf :@KernelLmx l_Arrays_offset_levels_axes_count_to_ref_l_f05a86763dd8365d(7U, 0U, lm_a1, 2U)\n            if: buf = 0\n                l_Platform_no_local_memory_end_14327fe6f9c09d70()\n            l_Memory_destination_value_count_fill_11cdaecbbbdc9fe5(buf\\storage, 0, 2U * sizeof(int))\n            ((cast: (@int) buf\\storage))[0] := a,\n            ((cast: (@int) buf\\storage))[1] := b,\n            r :int 0\n            r := (l_CallIndexC_pick_run_466bb8403939c510(@(((cast: (@int) buf\\storage))[0])))[1],\n            return: r\n    write_temp:\n        a :int\n        b :int\n        return: int\n        run:\n            lm_a1 :@KernelLmx l_Arrays_rank_to_ref_lmx_axes_e047aed9e67a7eb6(1U)\n            if: lm_a1 = 0\n                l_Platform_no_local_memory_end_14327fe6f9c09d70()\n            lm_x1 :@@ (cast: (@@) lm_a1\\storage)\n            lm_x1[0] := l_Arrays_extent_to_ref_byte_known_59718da12999a8cb(2U),\n            buf :@KernelLmx l_Arrays_offset_levels_axes_count_to_ref_l_f05a86763dd8365d(7U, 0U, lm_a1, 2U)\n            if: buf = 0\n                l_Platform_no_local_memory_end_14327fe6f9c09d70()\n            l_Memory_destination_value_count_fill_11cdaecbbbdc9fe5(buf\\storage, 0, 2U * sizeof(int))\n            ((cast: (@int) buf\\storage))[0] := a,\n            ((cast: (@int) buf\\storage))[1] := b,\n            (l_CallIndexC_pick_run_466bb8403939c510(@(((cast: (@int) buf\\storage))[0])))[0] := a + b,\n            return: ((cast: (@int) buf\\storage))[0] * 10 + ((cast: (@int) buf\\storage))[1]\n    pick:\n        p :@int\n        return: @int\n        run:\n            return: p\nR0:\n    R0:\n        thread :@KernelLmx\n        lm0_graph :@KernelLmx\n        return: int\n        R0:\n            return: l_CallIndexC_main_run_5094afff33d760ec()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_native.lm2:127**
```
        source :@char "Probe:\n    g_measured:\n        int: a b\n        return: int\n        measured:\n            return: (cast: (int) Memory\\text\\measure(\"hello\")) + a - b\n    ---\n    g_empty_text:\n        int: a b\n        return: int\n        empty_text:\n            return: (cast: (int) Memory\\text\\measure(\"\")) + a\n    ---\n    g_allocated:\n        int: a b\n        return: int\n        allocated:\n            p :@int (cast: (@int) Memory\\count_size\\allocate(4U 4U))\n            p[0] := a\n            p[1] := b\n            r :int p[0] * 2 + p[1] - p[3]\n            Memory\\address\\free(p)\n            return: r\n    ---\n    g_copied:\n        int: a b\n        return: int\n        copied:\n            p :@byte (cast: (@byte) Memory\\count_size\\allocate(8U 1U))\n            Memory\\destination_source_count\\copy(p \"abcde\" 5U)\n            r :int p[a & 3] + p[4] * 256 + p[5]\n            Memory\\address\\free(p)\n            return: r\n    ---\n    g_nested:\n        int: a b\n        return: int\n        nested:\n            return: (cast: (int) Memory\\text\\measure(\"ab\")) + (cast: (int) Memory\\text\\measure(\"abcde\")) * 10 + Probe\\g_measured\\measured(a b) * 100\n    ---\nProbe\\g_measured\\measured(1, 2)\nProbe\\g_empty_text\\empty_text(1, 2)\nProbe\\g_allocated\\allocated(1, 2)\nProbe\\g_copied\\copied(1, 2)\nProbe\\g_nested\\nested(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_native.lm2:136**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/document_long_suffix_interpreted.lm2:8**
```
    take:
        text :[]char "LongSpellRow:\n    b :long 2147483648L\n    c :ulong 4294967301UL\n    d :long 9L\n    e :long -2147483649L\n"
        doc :@ sys.fromLmx(text)
        x :long doc\LongSpellRow\b
        y :ulong doc\LongSpellRow\c
```
**lmx-dev/kernel-3/tests/refused_no_result.lm2:15**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/translate_numbers.lm2:21**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 1
```
**lmx-dev/kernel-3/tests/translate_numbers.lm2:35**
```
                    c.printf("refused: %s\n" said)
                return: 3
            lowered :@KernelLmx sys.fromLmx(arena answer\l1)
            if: lowered = 0
                return: 4
```
**lmx-dev/kernel-3/tests/printf_forms.lm2:66**
```
        source :@char "include: \"<stdio.h>\"\ninclude: \"<stdlib.h>\"\nPrintfForms:\n    check:\n        return: int\n        run:\n            n :int 0\n            n := c.printf(\"%s %d\\n\" \"x\" 42)\n            if: n != 5\n                return: 1\n            c.printf(\"%ld|%lld|%zu|%f|%p|%5s|%c|%%|\\n\" 7L 8LL 9U 1.5 (cast: (@) 0) \"ab\" 'z')\n            c.printf(\"%*d|%-*.*f|%x|%+05d|\\n\" 6 42 -8 2 3.14159 255U 42)\n            b :@char (cast: (@char) c.malloc(32U))\n            m :int c.snprintf(b 3U \"hello %d\" 5)\n            c.printf(\"%d %s\\n\" m b)\n            n := c.sprintf(b \"%d-%d\" 1 2)\n            c.printf(\"%s %d\\n\" b n)\n            if: m != 7 || n != 3\n                return: 2\n            return: 0\nPrintfForms\\check\\run()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/printf_forms.lm2:82**
```
        if: answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/fl_a_check.lm2:1**
```
# fl_a_check.lm2 (helper, 28 December 2026; opus's row (4): the language's own reader, sys.fromLmx alone): the text of g0596/01a as it stands (four spaces after
# the blank line) read by sys.fromLmx. The program returns 2 where the root has two fields and the second of them has no name; 3 where the root has another
# count; 4 where the second has a name. Grammar 2.6.4 (LMX_grammar.en.md, blank-line-boundary); DECISIONS old-indent-after-a-blank-line.
```
**lmx-dev/kernel-3/tests/fl_a_check.lm2:2**
```
# fl_a_check.lm2 (helper, 28 December 2026; opus's row (4): the language's own reader, sys.fromLmx alone): the text of g0596/01a as it stands (four spaces after
# the blank line) read by sys.fromLmx. The program returns 2 where the root has two fields and the second of them has no name; 3 where the root has another
# count; 4 where the second has a name. Grammar 2.6.4 (LMX_grammar.en.md, blank-line-boundary); DECISIONS old-indent-after-a-blank-line.
include: "<stddef.h>"
```
**lmx-dev/kernel-3/tests/fl_a_check.lm2:11**
```
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :[]char "Doc:\n    first: 1\n\n    second: 2\n"
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_wide.lm2:354**
```
        source :@char "Probe:\n    g_longs:\n        long: a\n        int: b\n        return: long\n        longs:\n            return: a * 3L + b - a\n    ---\n    g_narrowed:\n        long: a\n        return: int\n        narrowed:\n            c :int a\n            return: c + 1\n    ---\n    g_judged:\n        long: a\n        return: int\n        judged:\n            return: (a > 100000L) + (a < 0L) * 2 + (a = 2147483647L) * 4 + (0L - a > 5L) * 8\n    ---\n    g_elements:\n        @int: p\n        int: i\n        return: int\n        elements:\n            p[i] := p[i + 1] + 2\n            p[0] := p[0] + 1\n            return: p[i] + p[0]\n    ---\n    g_summed:\n        @int: p\n        int: n\n        return: long\n        summed:\n            s :long 0\n            i :int 0\n            while: i < n\n                s := s + p[i] * 100000L\n                i := i + 1\n            return: s\n    ---\n    g_pointed:\n        @int: p\n        return: int\n        pointed:\n            v :@int p\n            z :@int 0\n            if: v != 0 && z = 0 && v = p\n                v[0] := v[0] + 5\n            return: v[0]\n    ---\n    g_rowed:\n        @@int: q\n        int: i\n        return: int\n        rowed:\n            q[0][i] := 0 - q[1][0]\n            return: q[0][i] + q[1][i]\n    ---\n    g_kept:\n        @long: p\n        long: v\n        return: long\n        kept:\n            p[1] := v\n            return: p[1] + p[0]\n    ---\n    g_given:\n        @int: p\n        return: @int\n        given:\n            return: p\n    ---\n    g_stepped:\n        @int: p\n        return: int\n        stepped:\n            v :@int p + 1\n            return: v[0]\n    ---\n    g_returned:\n        int: a\n        return: long\n        returned:\n            return: a - 10\n    ---\n    g_assigned:\n        @long: p\n        int: a\n        return: long\n        assigned:\n            s :long a - 10\n            t :long 0\n            t := a - 10\n            p[0] := a - 10\n            return: s + t * 1000L + p[0] * 1000000L\n    ---\n    g_lefted:\n        int: a\n        long: b\n        return: long\n        lefted:\n            return: a - 10 - b\n    ---\n    g_backed:\n        @int: p\n        int: i\n        return: int\n        backed:\n            return: p[i - 1]\n    ---\n    g_addressed:\n        @int: p\n        int: i\n        return: int\n        addressed:\n            q :@int @p[i]\n            return: q[0]\n    ---\n    g_diffed:\n        @int: p\n        @int: q\n        return: long\n        diffed:\n            return: p - q\n    ---\n    g_divided:\n        long: a\n        long: b\n        return: long\n        divided:\n            return: a / b\n    ---\n    g_five:\n        int: a\n        int: b\n        int: c\n        int: d\n        int: e\n        return: int\n        five:\n            return: a + b + c + d + e\n    ---\n    g_notp:\n        @int: p\n        return: int\n        notp:\n            return: !p\n    ---\n    g_bothp:\n        @int: p\n        @int: q\n        return: int\n        bothp:\n            flag :int 0\n            if: p && q\n                flag := 1\n            return: flag\n    ---\n    g_indexed:\n        @int: p\n        int: n\n        return: int\n        indexed:\n            total :int 0\n            k :int 0\n            while: k != n\n                total := total + p[k]\n                k := k + 1\n            return: total\n    ---\n    g_rows_long:\n        @@long: q\n        int: i\n        return: long\n        rows_long:\n            q[i][0] := q[0][0] * 2L + 1L\n            return: q[i][0] + q[1][0]\n    ---\n    g_wide_literal:\n        long: a\n        return: long\n        wide_literal:\n            return: a + 2147483600L\n    ---\n    g_negated:\n        long: a\n        return: long\n        negated:\n            return: -a\n    ---\n    g_negative:\n        int: a\n        return: long\n        negative:\n            n :int a - 10\n            wide :long n\n            return: wide * 1000L\nProbe\\g_longs\\longs(1L, 2)\nProbe\\g_narrowed\\narrowed(1L)\nProbe\\g_judged\\judged(1L)\nProbe\\g_elements\\elements(0, 0)\nProbe\\g_summed\\summed(0, 0)\nProbe\\g_pointed\\pointed(0)\nProbe\\g_rowed\\rowed(0, 0)\nProbe\\g_kept\\kept(0, 1L)\nProbe\\g_given\\given(0)\nProbe\\g_stepped\\stepped(0)\nProbe\\g_returned\\returned(0)\nProbe\\g_assigned\\assigned(0, 0)\nProbe\\g_lefted\\lefted(0, 1L)\nProbe\\g_backed\\backed(0, 0)\nProbe\\g_addressed\\addressed(0, 0)\nProbe\\g_diffed\\diffed(0, 0)\nProbe\\g_divided\\divided(0L, 0L)\nProbe\\g_five\\five(0, 0, 0, 0, 0)\nProbe\\g_notp\\notp(0)\nProbe\\g_bothp\\bothp(0, 0)\nProbe\\g_indexed\\indexed(0, 0)\nProbe\\g_rows_long\\rows_long(0, 0)\nProbe\\g_wide_literal\\wide_literal(0L)\nProbe\\g_negated\\negated(0L)\nProbe\\g_negative\\negative(0)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_wide.lm2:363**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/fold_random.lm2:963**
```
        check:
            size_t: count_a := Memory\text\measure(source), count_b := Memory\text\measure(value)
            graph_a :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, source, count_a)))
            graph_b :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, value, count_b)))
            if: graph_a = 0 || graph_b = 0
```
**lmx-dev/kernel-3/tests/fold_random.lm2:964**
```
            size_t: count_a := Memory\text\measure(source), count_b := Memory\text\measure(value)
            graph_a :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, source, count_a)))
            graph_b :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, value, count_b)))
            if: graph_a = 0 || graph_b = 0
                Platform\text\line("exact source refused by the Reader: MISMATCH")
```
**lmx-dev/kernel-3/tests/fold_random.lm2:993**
```
        check:
            size_t: count := Memory\text\measure(source)
            graph :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, source, count)))
            if: graph = 0
                Platform\text\line("undefined source refused by the Reader: MISMATCH")
```
**lmx-dev/kernel-3/tests/from_lmx_after_refusal.lm2:16**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            said :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            return: sys.fromLmx(arena said)
    ---
    graphs:
```
**lmx-dev/kernel-3/tests/sljit_bool.lm2:100**
```
        source :@char "Probe:\n    told:\n        x :int\n        return: bool\n        said:\n            return: x\n        both:\n            return: x = 256\n    taken:\n        b :bool\n        return: int\n        ten:\n            return: (cast: (int) b) + 10\n    asked:\n        x :int\n        return: int\n        made:\n            v :bool x\n            return: (cast: (int) v)\n        stored:\n            v :bool 0\n            v := x\n            return: (cast: (int) v)\n        casted:\n            return: (cast: (int) (cast: (bool) x))\n        of_real:\n            y :double (cast: (double) x) / 1024.0\n            b :bool y\n            return: (cast: (int) b) + (cast: (int) (cast: (bool) y)) * 10\n        of_small:\n            y :float (cast: (float) x) / 1048576.0f\n            return: (cast: (int) (cast: (bool) y))\n        of_negative_zero:\n            y :double (cast: (double) x) * 0.0\n            return: (cast: (int) (cast: (bool) y))\n        of_wide:\n            y :longlong (cast: (longlong) x) * 4294967296LL\n            b :bool (cast: (bool) y)\n            return: (cast: (int) b)\n        of_address:\n            p :@int @x\n            return: (cast: (int) (cast: (bool) p))\n        summed:\n            b :bool x\n            return: b + b + (b & 2) * 100\n        added:\n            b :bool 1\n            b += x\n            return: (cast: (int) b)\n        held:\n            bs :[3]bool [0 0 0]\n            bs[0] := x\n            bs[2] := x & 256\n            return: (cast: (int) bs[0]) + (cast: (int) bs[1]) * 10 + (cast: (int) bs[2]) * 100\n        asked:\n            b :bool x\n            if: b\n                return: 7\n            return: 8\n        compared:\n            b :bool x\n            return: (cast: (int) (b = 1)) + (cast: (int) (b != 0)) * 10\n        to_real:\n            b :bool x\n            d :double b\n            return: (cast: (int) (d * 3.0))\n        chosen:\n            b :bool x\n            return: b ? 5 : 6\n        given:\n            return: (cast: (int) told\\said(x)) + (cast: (int) told\\both(x)) * 10\n        passed:\n            return: taken\\ten(x)\n    ---\nProbe\\asked\\made(1)\nProbe\\asked\\stored(1)\nProbe\\asked\\casted(1)\nProbe\\asked\\of_real(1)\nProbe\\asked\\of_small(1)\nProbe\\asked\\of_negative_zero(1)\nProbe\\asked\\of_wide(1)\nProbe\\asked\\of_address(1)\nProbe\\asked\\summed(1)\nProbe\\asked\\added(1)\nProbe\\asked\\held(1)\nProbe\\asked\\asked(1)\nProbe\\asked\\compared(1)\nProbe\\asked\\to_real(1)\nProbe\\asked\\chosen(1)\nProbe\\asked\\given(1)\nProbe\\asked\\passed(1)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_bool.lm2:109**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 3
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 4
```
**lmx-dev/kernel-3/tests/call_translate.lm2:13**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/translate_bodies.lm2:26**
```
        source :@char "Probe:\n    import: @layout\n    asked:\n        x :int\n        return: int\n        left:\n            return: (cast: (int) Clock\\deadline_now_to_size_t\\milliseconds((cast: (size_t) x) 3U))\n        held:\n            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n            return: x + GraphTool\\structure_kind\\number(arena)\n    ---\nProbe\\asked\\left(1)\nProbe\\asked\\held(1)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/translate_bodies.lm2:35**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/native_rows_check.lm2:4**
```

# native_rows_check.lm2 (mac-haiku, 23 December 2026, at mac-sonnet's request; reshaped by mac-sonnet to fable_pc's form): the test of kernel/native_rows.lm2. A
# text of a module with a group and two methods becomes a graph (sys.fromLmx). NativeRows\arena_root_bytes_count_number\installed binds two rows by their paths
# and one path that is not in the graph. The two methods have their rows, numbered 0 and 1, and the missing path is no error and binds nothing
NativeRowsCheck:
```
**lmx-dev/kernel-3/tests/native_rows_check.lm2:18**
```
        if: made = 0
            return: NativeRowsCheck\report\printed(failed + 1)
        root :@KernelLmx sys.fromLmx(arena made)
        if: root = 0
            return: NativeRowsCheck\report\printed(failed + 1)
```
**lmx-dev/kernel-3/tests/native_rows_check.lm2:49**
```
        if: both = 0
            return: NativeRowsCheck\report\printed(failed + 1)
        pair :@KernelLmx sys.fromLmx(arena both)
        if: pair = 0 || length(pair) != 2U
            return: NativeRowsCheck\report\printed(failed + 1)
```
**lmx-dev/kernel-3/tests/fold_random_gen.lm2:254**
```
        check:
            size_t: count_a := Memory\text\measure(source), count_b := Memory\text\measure(value)
            graph_a :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, source, count_a)))
            graph_b :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, value, count_b)))
            if: graph_a = 0 || graph_b = 0
```
**lmx-dev/kernel-3/tests/fold_random_gen.lm2:255**
```
            size_t: count_a := Memory\text\measure(source), count_b := Memory\text\measure(value)
            graph_a :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, source, count_a)))
            graph_b :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, value, count_b)))
            if: graph_a = 0 || graph_b = 0
                Platform\text\line("exact source refused by the Reader: MISMATCH")
```
**lmx-dev/kernel-3/tests/fold_random_gen.lm2:284**
```
        check:
            size_t: count := Memory\text\measure(source)
            graph :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, source, count)))
            if: graph = 0
                Platform\text\line("undefined source refused by the Reader: MISMATCH")
```
**lmx-dev/kernel-3/tests/sljit_pointers.lm2:179**
```
        source :@char "Probe:\n    g_bytes:\n        @byte: p\n        int: i\n        return: int\n        bytes:\n            return: p[i] + p[i + 1] * 256\n    ---\n    g_signed:\n        @schar: p\n        int: i\n        return: int\n        signed:\n            return: p[i] * 3 + p[i + 2]\n    ---\n    g_halves:\n        @short: p\n        int: i\n        return: int\n        halves:\n            return: p[i] - p[i + 1]\n    ---\n    g_unsigned_halves:\n        @ushort: p\n        int: i\n        return: int\n        unsigned_halves:\n            return: p[i] + p[i + 1]\n    ---\n    g_words:\n        @uint: p\n        int: i\n        return: int\n        words:\n            return: (cast: (int) (p[i] >> 4))\n    ---\n    g_recast:\n        @int: p\n        int: i\n        return: int\n        recast:\n            q :@byte (cast: (@byte) p)\n            r :@ q\n            s :@int (cast: (@int) r)\n            return: q[i] + q[i + 1] * 256 + s[i]\n    ---\n    g_opaque:\n        @KernelLmx: x\n        @KernelLmx: y\n        return: int\n        opaque:\n            return: x = y ? 1 : 2\n    ---\n    g_unnamed:\n        @@: table\n        int: i\n        return: int\n        unnamed:\n            q :@ table[i]\n            return: q = 0 ? 5 : 7\n    ---\n    g_null:\n        @byte: p\n        int: i\n        return: int\n        null:\n            q :@byte 0\n            if: i > 3\n                q := p\n            return: q = 0 ? 11 : q[i]\n    ---\n    g_stores:\n        @uchar: p\n        int: v\n        return: int\n        stores:\n            p[1] := v\n            p[2] := v * 3\n            p[3] += 250\n            p[4]++\n            return: p[1] + p[2] * 256 + p[3] * 65536\n    ---\n    g_short_stores:\n        @short: p\n        int: v\n        return: int\n        short_stores:\n            p[0] := v\n            p[1] := v - 40000\n            p[2] += v\n            return: p[0] + p[1] + p[2]\n    ---\nProbe\\g_bytes\\bytes(0, 0)\nProbe\\g_signed\\signed(0, 0)\nProbe\\g_halves\\halves(0, 0)\nProbe\\g_unsigned_halves\\unsigned_halves(0, 0)\nProbe\\g_words\\words(0, 0)\nProbe\\g_recast\\recast(0, 0)\nProbe\\g_opaque\\opaque(0, 0)\nProbe\\g_unnamed\\unnamed(0, 0)\nProbe\\g_null\\null(0, 0)\nProbe\\g_stores\\stores(0, 0)\nProbe\\g_short_stores\\short_stores(0, 0)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_pointers.lm2:188**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/record_begin.lm2:19**
```
        Holder\m := @bytes[3]
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        text :@KernelLmx sys.toLmx(arena @Holder)
        if: text = 0
            return: 1
```
**lmx-dev/kernel-3/tests/to_lmx_forward.lm2:14**
```
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(me)
        Root\p := @(Root\B)
        text :@KernelLmx sys.toLmx(arena @Root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/to_lmx_forward.lm2:18**
```
            return: 4
        c.fputs((cast: (@char) text\storage) c.stderr)
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/to_lmx_forward.lm2:21**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0
            return: 7
```
**lmx-dev/kernel-3/tests/translate_asked.lm2:15**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip_letter.lm2:2**
```
include: "<stddef.h>"
# sys_names_roundtrip (mac-haiku, 28 December 2026; opus's row 4): a group with Russian and Greek names is read by sys.fromLmx, written by sys.toLmx, read again and written again: the same bytes, so the names are kept. Expected 0. The pattern is that of shared_ref_1 (the team's test on 229), without its lookups.
SysNamesRoundtrip:
    import: @layout
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip_letter.lm2:14**
```
        if: bytes = 0
            return: 2
        root :@KernelLmx sys.fromLmx(arena bytes)
        if: root = 0
            return: 3
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip_letter.lm2:17**
```
        if: root = 0
            return: 3
        text :@KernelLmx sys.toLmx(arena root)
        if: text = 0
            return: 4
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip_letter.lm2:20**
```
        if: text = 0
            return: 4
        again :@KernelLmx sys.fromLmx(arena text)
        if: again = 0
            return: 6
```
**lmx-dev/kernel-3/tests/sys_names_roundtrip_letter.lm2:23**
```
        if: again = 0
            return: 6
        text2 :@KernelLmx sys.toLmx(arena again)
        if: text2 = 0 || length(text2) != length(text) || Memory\left_right_count\compare((cast: (@char) text2\storage) (cast: (@char) text\storage) length(text)) != 0
            return: 7
```
**lmx-dev/kernel-3/tests/sljit_many.lm2:137**
```
        source :@char "Probe:\n    g_sum_six:\n        int: a b c d e f\n        return: int\n        sum:\n            return: a + b * 2 + c * 3 + d * 4 + e * 5 + f * 6\n    ---\n    g_sum_five:\n        int: a b c d e\n        return: int\n        sum:\n            return: (a - b) * 3 + (c - d) * 5 + e\n    ---\n    g_into:\n        int: a\n        int: b\n        @int: p\n        long: wide\n        byte: low\n        int: last\n        into:\n            p[0] := p[0] * b + a + (cast: (int) wide) + low + last\n    ---\n    g_six:\n        int: a b\n        return: int\n        six:\n            return: Probe\\g_sum_six\\sum(a b 3 4 a b)\n    ---\n    g_five:\n        int: a b\n        return: int\n        five:\n            return: Probe\\g_sum_five\\sum(1 a 2 b 3) + 7\n    ---\n    g_mixed:\n        int: a b\n        return: int\n        mixed:\n            x :int 0\n            x := a\n            Probe\\g_into\\into(b 2 @x 100000L (cast: (byte) a) b)\n            return: x\n    ---\n    g_nested:\n        int: a b\n        return: int\n        nested:\n            return: Probe\\g_sum_six\\sum(Probe\\g_sum_five\\sum(a b a b a) b 1 2 3 4)\n    ---\nProbe\\g_six\\six(1, 2)\nProbe\\g_five\\five(1, 2)\nProbe\\g_mixed\\mixed(1, 2)\nProbe\\g_nested\\nested(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_many.lm2:146**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/owner_given.lm2:19**
```
        source :@char "r :int OwnerGiven\\Outer\\calc()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/numbers_pairs.lm2:89**
```
            Platform\text\line(left)
            Platform\text\line(right)
            graph_a :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, left, left_count)))
            graph_b :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, right, right_count)))
            if: graph_a = 0 || graph_b = 0
```
**lmx-dev/kernel-3/tests/numbers_pairs.lm2:90**
```
            Platform\text\line(right)
            graph_a :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, left, left_count)))
            graph_b :@KernelLmx sys.fromLmx(arena (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena, right, right_count)))
            if: graph_a = 0 || graph_b = 0
                Platform\text\line("  a source the Reader refuses: MISMATCH")
```
**lmx-dev/kernel-3/tests/translate_said.lm2:30**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/translate_said.lm2:59**
```
            return: 11
        arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 12
```
**lmx-dev/kernel-3/tests/sljit_calls.lm2:211**
```
        source :@char "Probe:\n    g_least:\n        int: a b\n        return: int\n        least:\n            return: a < b ? a : b\n    ---\n    g_middle:\n        int: a b\n        return: int\n        middle:\n            return: Probe\\g_least\\least(a, b) * 3 + Probe\\g_least\\least(b, a + 1)\n    ---\n    g_chain:\n        int: a b\n        return: int\n        chain:\n            return: Probe\\g_middle\\middle(a, b) - Probe\\g_middle\\middle(b, a)\n    ---\n    g_summed:\n        int: a b\n        return: int\n        summed:\n            return: a <= 0 ? b : Probe\\g_summed\\summed(a - 1, b + a)\n    ---\n    g_climbed:\n        int: a b\n        return: int\n        climbed:\n            if: a <= 0\n                return: b\n            return: a + Probe\\g_climbed\\climbed(a - 1, b)\n    ---\n    g_even:\n        int: a b\n        return: int\n        even:\n            return: a <= 0 ? 1 : Probe\\g_odd\\odd(a - 1, b)\n    ---\n    g_odd:\n        int: a b\n        return: int\n        odd:\n            return: a <= 0 ? 0 : Probe\\g_even\\even(a - 1, b)\n    ---\n    g_small:\n        schar: a\n        uchar: b\n        return: short\n        small:\n            return: a * b + a\n    ---\n    g_handed:\n        int: a b\n        return: int\n        handed:\n            x :int Probe\\g_small\\small(a, b)\n            c :schar a\n            y :int Probe\\g_small\\small(c, b + 1)\n            return: x * 3 + y\n    ---\n    g_unsigned_one:\n        uint: a b\n        return: int\n        unsigned_one:\n            return: (cast: (int) ((a + b) >> 1))\n    ---\n    g_given_unsigned:\n        int: a b\n        return: int\n        given_unsigned:\n            u :uint a\n            return: Probe\\g_unsigned_one\\unsigned_one(u, b) + Probe\\g_unsigned_one\\unsigned_one(b, a)\n    ---\n    g_summing:\n        int: a b c d\n        return: int\n        summing:\n            return: a - b * 2 + c * 3 - d * 5\n    ---\n    g_nested:\n        int: a b\n        return: int\n        nested:\n            return: Probe\\g_summing\\summing(Probe\\g_summing\\summing(a, 1, 2, 3), b, Probe\\g_summing\\summing(b, a, b, a), Probe\\g_least\\least(a, 7))\n    ---\n    g_looped:\n        int: a b\n        return: int\n        looped:\n            r :int 0\n            i :int 0\n            while: Probe\\g_least\\least(i, 9) < 9\n                r += Probe\\g_middle\\middle(i, b)\n                i++\n            Probe\\g_chain\\chain(a, b)\n            r += a > 0 ? Probe\\g_least\\least(a, b) : Probe\\g_middle\\middle(b, a)\n            return: r\n    ---\nProbe\\g_least\\least(1, 2)\nProbe\\g_middle\\middle(1, 2)\nProbe\\g_chain\\chain(1, 2)\nProbe\\g_summed\\summed(1, 2)\nProbe\\g_climbed\\climbed(1, 2)\nProbe\\g_even\\even(1, 2)\nProbe\\g_odd\\odd(1, 2)\nProbe\\g_small\\small(1, 2)\nProbe\\g_handed\\handed(1, 2)\nProbe\\g_unsigned_one\\unsigned_one(1, 2)\nProbe\\g_given_unsigned\\given_unsigned(1, 2)\nProbe\\g_summing\\summing(1, 2, 3, 4)\nProbe\\g_nested\\nested(1, 2)\nProbe\\g_looped\\looped(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_calls.lm2:220**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/document_long_suffix.lm2:1**
```
# a document read by sys.fromLmx is read as this platform reads it: `2147483648L` in a `:long` field is a long, as `9L` is
DocumentLongSuffix:
    return: int
```
**lmx-dev/kernel-3/tests/document_long_suffix.lm2:6**
```
    run:
        text :[]char "LongSpellRow:\n    b :long 2147483648L\n    c :ulong 4294967301UL\n    d :long 9L\n    e :long -2147483649L\n"
        doc :@ sys.fromLmx(text)
        x :long doc\LongSpellRow\b
        y :ulong doc\LongSpellRow\c
```
**lmx-dev/kernel-3/tests/sljit_widths.lm2:298**
```
        source :@char "Probe:\n    g_stored:\n        int: a b\n        return: int\n        stored:\n            c :schar a\n            d :uchar a\n            e :short a\n            f :ushort a\n            g :char b\n            return: c + d * 1000 + e * 7 + f * 3 + g\n    ---\n    g_promoted:\n        int: a b\n        return: int\n        promoted:\n            c :schar a\n            d :uchar b\n            s :short a\n            w :ushort b\n            return: (c + d) * (d + 1) - s + (w - s) + (c < d) * 2 + (s < w) * 4\n    ---\n    g_unary:\n        int: a b\n        return: int\n        unary:\n            d :uchar a\n            c :schar b\n            return: (d << 4) + (d >> 1) + (~d) * 3 + (-d) + (~c) * 5 + (-c) * 7 + (!d) + (c >> 2)\n    ---\n    g_stepped:\n        int: a b\n        return: int\n        stepped:\n            c :schar a\n            d :uchar a\n            s :ushort a\n            c += b\n            d++\n            ++d\n            s -= b\n            e :uchar 255\n            e++\n            h :schar 127\n            h++\n            k :short 0\n            k--\n            r :int c + d * 1000 + s + e * 100000 + h * 3 + k\n            d += 250\n            d--\n            --d\n            r += d++ * 10\n            r += ++c\n            r += s--\n            return: r + d + c + s\n    ---\n    g_compared:\n        int: a b\n        return: int\n        compared:\n            u :uint a\n            v :uint b\n            return: (u < v) + (u <= v) * 2 + (u > v) * 4 + (u >= v) * 8 + (u = v) * 16 + (u != v) * 32 + (a < v) * 64 + (u < b) * 128 + (a < b) * 256\n    ---\n    g_wrapped:\n        int: a b\n        return: int\n        wrapped:\n            u :uint a\n            v :uint b\n            w :uint u * v + u - v\n            t :uint ~u\n            n :uint -u\n            r :int (cast: (int) (w >> 7)) + (cast: (int) (t >> 9)) + (cast: (int) (n >> 11))\n            u >>= 3\n            u += v\n            u ^= w\n            return: r + (cast: (int) (u >> 1))\n    ---\n    g_widened:\n        int: a b\n        return: int\n        widened:\n            u :uint a\n            w :ulonglong u\n            x :longlong a\n            y :ulonglong a\n            z :longlong u\n            r :int (cast: (int) ((w * 3ULL + y) >> 30))\n            r += (x < w) * 5 + (y > w) * 11 + (z > x) * 17\n            r += (cast: (int) ((z + b) >> 3))\n            q :ulonglong b\n            q <<= 20\n            return: r + (cast: (int) (q >> 40))\n    ---\n    g_sized:\n        int: a b\n        return: int\n        sized:\n            n :size_t a\n            k :size_t b\n            p :ptrdiff_t a\n            g :ulong b\n            return: (n > k) + (cast: (int) (n >> 20)) * 2 + (p < 0) * 8 + (cast: (int) ((g * 5UL) >> 4)) + (n - k < n) * 16\n    ---\n    g_long_long:\n        int: a b\n        return: int\n        long_long:\n            x :longlong a\n            x := x * b\n            x := x * 1000LL\n            y :longlong x >> 12\n            return: (cast: (int) y) + (x < 0) * 7 + (x > a) * 13\n    ---\n    g_casted:\n        int: a b\n        return: int\n        casted:\n            return: (cast: (schar) a) + (cast: (uchar) b) * 512 + (cast: (int) ((cast: (uint) a) >> 9)) + (cast: (short) (a + b)) * 3 + (cast: (int) ((cast: (ushort) b) * 2))\n    ---\n    g_chosen:\n        int: a b\n        return: int\n        chosen:\n            c :schar a\n            d :uchar b\n            u :uint a\n            return: (c < 0 ? c - d : (a > b ? d : c)) + (cast: (int) ((a > 0 ? u : d) >> 5))\n    ---\n    g_initial:\n        int: a b\n        return: int\n        initial:\n            c :schar 200\n            e :uchar 300\n            s :short 70000\n            t :ushort 70000\n            u :uint 4294967295U\n            q :ulonglong 18446744073709551615ULL\n            r :int c + e * 1000 + s + t * 7\n            if: u > a\n                r += 1000000\n            if: q > b\n                r += 2000000\n            return: r + (cast: (int) (u >> 28)) + (cast: (int) (q >> 60)) * 100 + a\n    ---\n    g_counted:\n        int: a b\n        return: int\n        counted:\n            k :int 0\n            s :int 0\n            i :uchar 250\n            j :schar 120\n            while: k < b && k < 300\n                i++\n                j += 1\n                k += 1\n                s += i + j\n            return: s + a\n    ---\n    g_formals:\n        schar: a\n        uchar: b\n        return: short\n        formals:\n            return: a * b + a\n    ---\n    g_narrow_result:\n        int: a b\n        return: uchar\n        narrow_result:\n            return: a + b\n    ---\n    g_wide_formals:\n        uint: a b\n        return: int\n        wide_formals:\n            return: (cast: (int) ((a + b) >> 2)) + (a < b) * 3\n    ---\nProbe\\g_stored\\stored(1, 2)\nProbe\\g_promoted\\promoted(1, 2)\nProbe\\g_unary\\unary(1, 2)\nProbe\\g_stepped\\stepped(1, 2)\nProbe\\g_compared\\compared(1, 2)\nProbe\\g_wrapped\\wrapped(1, 2)\nProbe\\g_widened\\widened(1, 2)\nProbe\\g_sized\\sized(1, 2)\nProbe\\g_long_long\\long_long(1, 2)\nProbe\\g_casted\\casted(1, 2)\nProbe\\g_chosen\\chosen(1, 2)\nProbe\\g_initial\\initial(1, 2)\nProbe\\g_counted\\counted(1, 2)\nProbe\\g_formals\\formals(1, 2)\nProbe\\g_narrow_result\\narrow_result(1, 2)\nProbe\\g_wide_formals\\wide_formals(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_widths.lm2:307**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/sljit_unit_ops.lm2:288**
```
        source :@char "Probe:\n    import: @layout\n    picked:\n        index :int\n        return: double\n        valued:\n            if: index = 0\n                return: 0.0\n            if: index = 1\n                return: 1.5\n            if: index = 2\n                return: -2.25\n            if: index = 3\n                return: 10000000000.0\n            if: index = 4\n                return: 0.00003\n            if: index = 5\n                return: 123456789.0\n            if: index = 6\n                return: -7.0\n            return: 0.1\n    whole:\n        index :int\n        return: long\n        counted:\n            if: index = 0\n                return: 1L\n            if: index = 1\n                return: -1L\n            if: index = 2\n                return: 3L\n            if: index = 3\n                return: -7L\n            if: index = 4\n                return: 2147483647L\n            if: index = 5\n                return: 100000000003L\n            if: index = 6\n                return: -100000000003L\n            return: 255L\n    bits_of:\n        value :double\n        return: long\n        wide:\n            held :double value\n            place :@long (cast: (@long) @held)\n            return: place[0]\n    bits_of_float:\n        value :float\n        return: long\n        narrow:\n            held :float value\n            place :@int (cast: (@int) @held)\n            return: (cast: (long) place[0])\n    fold:\n        sum :long\n        value :long\n        return: long\n        one:\n            return: sum * 1000003L + value\n    reals:\n        a :double\n        b :double\n        return: long\n        of:\n            h :long Probe\\fold\\one(7L Probe\\bits_of\\wide(a + b))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(a - b))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(a * b))\n            if: b != 0.0\n                h := Probe\\fold\\one(h Probe\\bits_of\\wide(a / b))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(-a))\n            h := Probe\\fold\\one(h (cast: (long) (a < b)) + 2L * (cast: (long) (a <= b)) + 4L * (cast: (long) (a = b)) + 8L * (cast: (long) (a != b)) + 16L * (cast: (long) (a > b)) + 32L * (cast: (long) (a >= b)))\n            if: a\n                h := h + 1L\n            if: !b\n                h := h + 2L\n            if: a > 1.0 && b < 100.0 || a = b\n                h := h + 4L\n            c :double a\n            c += 1.25\n            c *= b\n            c -= 0.5\n            c++\n            --c\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(c))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(((a > b) ? (a) : (b))))\n            return: h\n    floats:\n        a :float\n        b :float\n        return: long\n        of:\n            h :long Probe\\fold\\one(9L Probe\\bits_of_float\\narrow(a + b))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow(a - b))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow(a * b))\n            if: b != 0.0f\n                h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow(a / b))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide((cast: (double) a) * 0.1))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow((cast: (float) ((cast: (double) a) * 0.1))))\n            h := Probe\\fold\\one(h (cast: (long) (a < b)) + 2L * (cast: (long) (a = b)))\n            return: h\n    turned:\n        a :long\n        r :double\n        return: long\n        of:\n            i :int (cast: (int) a)\n            u :uint (cast: (uint) a)\n            w :ulong (cast: (ulong) a)\n            b :uchar (cast: (uchar) a)\n            s :short (cast: (short) a)\n            h :long Probe\\fold\\one(11L Probe\\bits_of\\wide((cast: (double) a)))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide((cast: (double) i)))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide((cast: (double) u)))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide((cast: (double) w)))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide((cast: (double) b)))\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide((cast: (double) s)))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow((cast: (float) a)))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow((cast: (float) w)))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow((cast: (float) u)))\n            h := Probe\\fold\\one(h (cast: (long) r))\n            if: r > -2000000000.0 && r < 2000000000.0\n                h := Probe\\fold\\one(h (cast: (long) (cast: (int) r)))\n            if: r > -30000.0 && r < 30000.0\n                h := Probe\\fold\\one(h (cast: (long) (cast: (short) r)))\n            if: r >= 0.0 && r < 4000000000.0\n                h := Probe\\fold\\one(h (cast: (long) (cast: (uint) r)))\n            if: r >= 0.0 && r < 200.0\n                h := Probe\\fold\\one(h (cast: (long) (cast: (uchar) r)))\n            return: h\n    divided:\n        a :long\n        b :long\n        return: long\n        of:\n            i :int (cast: (int) a)\n            j :int (cast: (int) b)\n            u :uint (cast: (uint) a)\n            v :uint (cast: (uint) b)\n            w :ulong (cast: (ulong) a)\n            x :ulong (cast: (ulong) b)\n            c :char (cast: (char) a)\n            h :long Probe\\fold\\one(13L a / b)\n            h := Probe\\fold\\one(h a % b)\n            h := Probe\\fold\\one(h (cast: (long) (w / x)))\n            h := Probe\\fold\\one(h (cast: (long) (w % x)))\n            if: j != 0\n                h := Probe\\fold\\one(h (cast: (long) (i / j)))\n                h := Probe\\fold\\one(h (cast: (long) (i % j)))\n                h := Probe\\fold\\one(h (cast: (long) (u / v)))\n                h := Probe\\fold\\one(h (cast: (long) (u % v)))\n                h := Probe\\fold\\one(h (cast: (long) (c / j)))\n                h := Probe\\fold\\one(h (cast: (long) (c % j)))\n            h := Probe\\fold\\one(h a / 10L)\n            h := Probe\\fold\\one(h (cast: (long) (u % 10U)))\n            k :int i\n            k /= 3\n            h := Probe\\fold\\one(h (cast: (long) k))\n            k %= 5\n            h := Probe\\fold\\one(h (cast: (long) k))\n            return: h\n    shifted:\n        a :long\n        by :int\n        return: long\n        of:\n            i :int (cast: (int) a)\n            u :uint (cast: (uint) a)\n            w :ulong (cast: (ulong) a)\n            h :long Probe\\fold\\one(17L a << by)\n            h := Probe\\fold\\one(h a >> by)\n            h := Probe\\fold\\one(h (cast: (long) (w >> by)))\n            h := Probe\\fold\\one(h (cast: (long) (i << by)))\n            h := Probe\\fold\\one(h (cast: (long) (i >> by)))\n            h := Probe\\fold\\one(h (cast: (long) (u >> by)))\n            h := Probe\\fold\\one(h (cast: (long) (u >> (cast: (size_t) by))))\n            i >>= by\n            h := Probe\\fold\\one(h (cast: (long) i))\n            return: h\n    walked:\n        n :int\n        return: long\n        of:\n            room :@byte (cast: (@byte) Memory\\count_size\\allocate(32U 8U))\n            if: room = 0\n                return: 0L\n            chars :@char (cast: (@char) room)\n            shorts :@short (cast: (@short) room)\n            numbers :@int (cast: (@int) room)\n            doubles :@double (cast: (@double) room)\n            i :int 0\n            while: i < 16\n                (chars + i)@ := (cast: (char) (i * n))\n                i++\n            h :long 19L\n            at :@char chars\n            at++\n            at += 3\n            h := Probe\\fold\\one(h (cast: (long) at[0]))\n            h := Probe\\fold\\one(h (cast: (long) (at - chars)))\n            pair :@short shorts + 2\n            h := Probe\\fold\\one(h (cast: (long) pair[0]))\n            pair--\n            h := Probe\\fold\\one(h (cast: (long) (pair - shorts)))\n            four :@int numbers + (cast: (size_t) 3)\n            h := Probe\\fold\\one(h (cast: (long) four[0]))\n            h := Probe\\fold\\one(h (cast: (long) (four - numbers)))\n            eight :@double doubles\n            i := 0\n            while: i < 8\n                (eight + i)@ := (cast: (double) (i * n)) / 4.0\n                i++\n            total :double 0.0\n            step :@double doubles\n            while: step < doubles + 8\n                total += step@\n                step++\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(total))\n            Memory\\address\\free((cast: (@) room))\n            return: h\n    lettered:\n        return: long\n        of:\n            line :@char \"first [k]\\nsecond\\n\\tthird\\n\"\n            h :long 23L\n            at :int 0\n            while: line[at] != 0\n                h := Probe\\fold\\one(h (cast: (long) line[at]))\n                at++\n            return: h\n    numerals:\n        a :int\n        return: long\n        of:\n            h :long Probe\\fold\\one(29L (cast: (long) (1099511627783 + a)))\n            h := Probe\\fold\\one(h (cast: (long) (-4294967296 - a)))\n            h := Probe\\fold\\one(h (cast: (long) (4294967295 / 3)))\n            h := Probe\\fold\\one(h (cast: (long) (0xffffffff >> 4)))\n            h := Probe\\fold\\one(h (cast: (long) (0x7fffffff - a)))\n            h := Probe\\fold\\one(h (cast: (long) (2147483648 * 2)))\n            h := Probe\\fold\\one(h (cast: (long) ((-2147483647 - 1) / 7)))\n            h := Probe\\fold\\one(h (cast: (long) (9223372036854775807 % 1000)))\n            h := Probe\\fold\\one(h (cast: (long) (11899565409207736863UL >> 3)))\n            h := Probe\\fold\\one(h (cast: (long) (4294967296UL * (cast: (ulong) a) / 5UL)))\n            if: a < 3000000000\n                h := h + 1L\n            return: h\n    all:\n        return: int\n        run:\n            h :long Probe\\lettered\\of()\n            h := Probe\\fold\\one(h Probe\\bits_of\\wide(0.3))\n            h := Probe\\fold\\one(h Probe\\numerals\\of(5))\n            h := Probe\\fold\\one(h Probe\\numerals\\of(-77))\n            h := Probe\\fold\\one(h Probe\\bits_of_float\\narrow(-0.7))\n            i :int 0\n            while: i < 8\n                j :int 0\n                while: j < 8\n                    x :double Probe\\picked\\valued(i)\n                    y :double Probe\\picked\\valued(j)\n                    h := Probe\\fold\\one(h Probe\\reals\\of(x y))\n                    h := Probe\\fold\\one(h Probe\\floats\\of((cast: (float) x) (cast: (float) y)))\n                    h := Probe\\fold\\one(h Probe\\turned\\of(Probe\\whole\\counted(i) y))\n                    h := Probe\\fold\\one(h Probe\\divided\\of(Probe\\whole\\counted(i) Probe\\whole\\counted(j)))\n                    h := Probe\\fold\\one(h Probe\\shifted\\of(Probe\\whole\\counted(i) j * 4))\n                    j++\n                h := Probe\\fold\\one(h Probe\\walked\\of(i + 1))\n                i++\n            return: (cast: (int) ((h >> 32) ^ h))\n    ---\nProbe\\all\\run()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_unit_ops.lm2:300**
```
            Platform\text\line(Tool\word\text(row\rule))
            return: 3
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 4
```
**lmx-dev/kernel-3/tests/root_order_translate.lm2:13**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/translate_not_ready.lm2:14**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/sljit_c_calls.lm2:88**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
**lmx-dev/kernel-3/tests/sljit_c_calls.lm2:97**
```
            if: length(answer\errors) != 0U || answer\l1 = 0
                return: 0
            return: sys.fromLmx(arena answer\l1)
    ---
    return: int
```
**lmx-dev/kernel-3/tests/translate_answer.lm2:16**
```
        source :@char "Heard:\n    a:\n        seen :int 0\n        note:\n            Heard\\a\\seen += 1\nProbe:\n    return: int\n    turn:\n        asked :@ sys.thread(@Heard)\n        post:\n            ask:\n                asked\\a\\note()\n            answer:\n                Heard\\a\\note\n        return: 0\nProbe\\turn()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/thread_copied_throws.lm2:44**
```
            source :@char "CopiedList:\n    Bad\nReadWorker:\n    give:\n        n :int\n        return: int\n        take:\n            throws: copy(@CopiedList)\n            if: n > 0\n                throw: Bad(n)\n            return: n\n"
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0 || length(graph) < 2U
                return: 2
```
**lmx-dev/kernel-3/tests/sljit_fields.lm2:143**
```
        source :@char "Probe:\n    import: @layout\n    g_counted:\n        int: a b\n        return: int\n        counted:\n            t :@KernelLmx (cast: (@KernelLmx) Memory\\count_size\\allocate(1U 64U))\n            t\\length := (cast: (size_t) (a * 3 + 1000))\n            t\\parent := t\n            r :int 0\n            r := (cast: (int) t\\length) + (cast: (int) t\\parent\\length) * 2 + b\n            Memory\\address\\free(t)\n            return: r\n    ---\n    g_stored:\n        int: a b\n        return: int\n        stored:\n            t :@KernelLmx (cast: (@KernelLmx) Memory\\count_size\\allocate(1U 64U))\n            data :@int (cast: (@int) Memory\\count_size\\allocate(2U 4U))\n            data[0] := a\n            data[1] := b\n            t\\storage := (cast: (@) data)\n            t\\length := 2U\n            r :int 0\n            r := ((cast: (@int) t\\storage))[0] * 5 + ((cast: (@int) t\\storage))[1] + (cast: (int) t\\length)\n            Memory\\address\\free(data)\n            Memory\\address\\free(t)\n            return: r\n    ---\n    g_addressed:\n        int: a b\n        return: int\n        addressed:\n            t :@KernelLmx (cast: (@KernelLmx) Memory\\count_size\\allocate(1U 64U))\n            place :@size_t @(t\\length)\n            place[0] := (cast: (size_t) (b + 500))\n            r :int 0\n            r := (cast: (int) t\\length) + a\n            Memory\\address\\free(t)\n            return: r\n    ---\n    g_unlisted:\n        int: a b\n        return: int\n        unlisted:\n            row :@KernelNativeRow (cast: (@KernelNativeRow) Memory\\count_size\\allocate(1U 64U))\n            row\\shape := (cast: (uint) a)\n            row\\takes := (cast: (uint) b)\n            r :int 0\n            r := (cast: (int) row\\shape) * 10 + (cast: (int) row\\takes)\n            Memory\\address\\free(row)\n            return: r\n    ---\nProbe\\g_unlisted\\unlisted(1, 2)\nProbe\\g_counted\\counted(1, 2)\nProbe\\g_stored\\stored(1, 2)\nProbe\\g_addressed\\addressed(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_fields.lm2:152**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/view_slots_translated.lm2:22**
```
        source :@char "S:\n    a :int 1\n    b :int 2\nPeeker:\n    return: int\n    read:\n        return: S\\a * 10 + S\\b\nPeeker\\read()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/translate_spelled.lm2:12**
```
        source :@char "Probe:\n    import: @layout\n    placed:\n        slot :@@\n        return: int\n        kind:\n            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n            return: Printer\\arena_place\\field(arena slot)\n    ---\nProbe\\placed\\kind(0)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 1
```
**lmx-dev/kernel-3/tests/sljit_named.lm2:107**
```
        source :@char "Probe:\n    import: @layout\n    g_counted:\n        int: a b\n        return: int\n        counted:\n            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n            n :size_t 0U\n            n := Names\\arena_to_size_t\\rows(arena)\n            return: (cast: (int) (n > 0U)) * 100 + a - b\n    ---\n    g_verified:\n        int: a b\n        return: int\n        verified:\n            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())\n            k :@KernelLmx 0\n            k := Names\\arena_bytes_count\\intern(arena \"abcde\" 5U)\n            return: (cast: (int) k\\length) * 1000 + a + b\n    ---\nProbe\\g_counted\\counted(1, 2)\nProbe\\g_verified\\verified(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_named.lm2:116**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 4
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/sljit_decimal.lm2:100**
```
        source :@char "include: \"<stddef.h>\"\nSljitDecimal:\n    add:\n        left :decimal\n        right :decimal\n        return: decimal\n        run:\n            return: left + right\n    ---\n    scale:\n        value :decimal\n        times :int\n        return: decimal\n        run:\n            return: value * times\n    ---\n    less:\n        a :decimal\n        b :decimal\n        return: int\n        run:\n            if: a < b\n                return: 1\n            return: 0\n    ---\n    same:\n        a :decimal\n        b :decimal\n        return: int\n        run:\n            if: a = b\n                return: 1\n            return: 0\n    ---\n    local_copy:\n        return: int\n        run:\n            x :decimal 2.5\n            y :decimal x\n            x := y + 1.25\n            if: x != 3.75 || y != 2.5\n                return: 1\n            return: 0\n    ---\n    check:\n        return: int\n        run:\n            a :decimal 0.1\n            b :decimal 0.2\n            third :decimal 0.3\n            if: SljitDecimal\\local_copy\\run() != 0\n                return: 1\n            if: SljitDecimal\\less\\run(a b) != 1 || SljitDecimal\\less\\run(b a) != 0\n                return: 2\n            total :decimal SljitDecimal\\add\\run(a b)\n            if: total != third\n                return: 3\n            nested :decimal SljitDecimal\\add\\run(SljitDecimal\\add\\run(a b) third)\n            if: nested != 0.6\n                return: 4\n            scaled :decimal SljitDecimal\\scale\\run(third 2)\n            if: scaled != 0.6\n                return: 5\n            if: SljitDecimal\\same\\run(total third) != 1 || SljitDecimal\\same\\run(a b) != 0\n                return: 6\n            return: 0\nSljitDecimal\\check\\run()\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 2
```
**lmx-dev/kernel-3/tests/sljit_decimal.lm2:126**
```
                c.fwrite((cast: (@) (answer\l1)\storage) 1U length(answer\l1) text_file)
                c.fclose(text_file)
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 5
```
**lmx-dev/kernel-3/tests/sljit_number.lm2:45**
```
        source :@char "Probe:\n    import: @layout\n    g_plain:\n        int: a b\n        return: int\n        plain:\n            return: a * 3 + b\n    ---\nProbe\\g_plain\\plain(1, 2)\n"
        text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
        graph :@KernelLmx sys.fromLmx(arena text)
        if: graph = 0
            return: 46
```
**lmx-dev/kernel-3/tests/sljit_number.lm2:54**
```
        if: length(answer\errors) != 0U || answer\l1 = 0
            return: 48
        lowered :@KernelLmx sys.fromLmx(arena answer\l1)
        if: lowered = 0
            return: 43
```
**lmx-dev/kernel-3/tests/translate_own_initial.lm2:15**
```
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
```
## 2. parser_set и печать дерева через GraphDump
- `lmx-dev/kernel-3/tests/parser_set.lm2:176–177`: `one := GraphDump\arena_structure\print(arena read)` и `other := GraphDump\arena_structure\print(arena document\root)`, затем сравнение `Memory\left_right\compare(one other)` (:178).
- `lmx-dev/kernel-3/tests/graph_dump.lm2`: метод `arena_structure` (:11); `print` (:19, без комментариев и меток), `print_comments` (:23, с комментариями), `print_marked` (:28, с метками `~`); все три вызывают `whole` (:32), который печатает строку `structure fields=` (:38) и вызывает `walk` (:43).
- Позиции и ячейки печатает `walk` (:43–80): для каждой ячейки `slots[at]` берётся имя `Names\arena_slot\lookup` (:64), строки ячейки даёт `value_name_indent\lines` (:65); при нуле строк (`inside = 0`, :66) цикл переходит дальше (`continue`, :67). Что именно печатается для пустой ячейки в `value_name_indent\lines` (:213) — не проверил.
- Прочие методы `parser_set*` в tests/ печатают через `GraphDump` те же методы; полный список файлов: `parser_set.lm2` (один файл с таким именем).
## 3. Спецификация: запятая, точка с запятой и пустая позиция
- `docs/spec/LMX_grammar.en.md:496` — «Repeated separators `a,,c`, `a;;c`, `a,;c` and `a;,c` preserve an empty position when the context allows it.»
- `docs/spec/LMX_grammar.en.md:498` — «The receiving method permits an omission only where a default value is allowed; otherwise it reports an error.»
- `docs/spec/LMX_grammar.en.md:486` — запятая: «A comma also separates fields and ends the current expression».
- `docs/spec/LMX_grammar.en.md:488` — точка с запятой закрывает короткую форму; без открытой формы собирает секции в анонимные структуры.
- `html/LMX_semantics.en.md:3033` — «field order, empty positions, shared references…» (перечень того, что сохраняет текст графа).
