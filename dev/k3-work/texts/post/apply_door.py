# apply_door.py KERNELFOLDER [files]: A DOCUMENT OF AN AGENT IS A LETTER (dev/k3-work/texts/door/SECOND-SLICE.md): served at the boundary of the root's turn; the program is started with `--door`; a post of a document with no answer of its own is
# answered through the door. layout, door, stub, exchange, interpreter_post; after apply_main.py
import sys,os
d=sys.argv[1]; only=sys.argv[2:]
def lay(name,prs):
    if only and name not in only: return
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:110]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
lay('layout.lm2',[("""            block :@char
            from :size_t, held :size_t
""","""            block :@char
            from :size_t, held :size_t
            # the document that runs, 0 between them: its graph and its name; and 1 once a post of it waits for a value that the door gives out
            graph :@KernelLmx
            title :@KernelLmx
            later :int
"""),("""            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
""","""            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
            # the name of the document of an agent whose post it is, on the heap; 0 for a post of the program. Its outcome is given out by the door (kernel/door.lm2)
            document :@char
""")])
lay('door.lm2',[(r"""            done :int 0
            while: 1
                old :@DoorDocument input\first
""",r"""            done :int 0
            while: Door\arena_thread_to_int\one(arena thread) != 0
                done := done + 1
            return: done
        # THE DOOR OPENED BY THE START, `--door` its first word (Stub begin): the documents are answered between the turns of the program, with no line in it. 0; 1 where the door could not be opened
        arena_to_int:
            arena :@KernelArena
            return: int
            opened:
                if: arena\door != 0
                    return: 0
                made :@DoorInput Door\arena_to_ref_DoorInput\opened(arena)
                if: made = 0
                    return: 1
                arena\door := made
                Platform\output_to_int\binary()
                return: 0
        ---
        item_to_int:
            item :@KernelLmx
            return: int
            # ONE DOCUMENT AT THE BOUNDARY OF A TURN of the root, a turn of its own on the lane of the owner (html/LMX_semantics 15.5.1, 15.15.4): what it posts leaves with it. 1 where there was one
            turned:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(item)
                if: arena = 0
                    return: 0
                if: arena\door = 0
                    return: 0
                if: Door\arena_thread_to_int\one(arena item) = 0
                    return: 0
                if: arena\exchange != 0
                    Exchange\arena_item_success\boundary(arena item 1)
                return: 1
        ---
        graph_to_ref_char:
            node :@KernelLmx
            return: @char
            # the name of the document that runs, on the heap, where the node stands in it: a post of it that names no answer is answered through the door. 0 for a node of the program, which the document may have called
            asking:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0
                    return: 0
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input = 0
                    return: 0
                if: input\graph = 0 || input\title = 0
                    return: 0
                at :@KernelLmx node
                while: at != 0 && at != input\graph
                    at := at\parent
                if: at = 0
                    return: 0
                kept :@char Door\name_count_to_ref_char\copied((cast: (@char) input\title\storage) length(input\title))
                if: kept != 0
                    input\later := 1
                return: kept
        ---
        name_count_to_ref_char:
            const: name :@char
            count :size_t
            return: @char
            copied:
                kept :@char (cast: (@char) Memory\count_size\allocate(count + 1U, 1U))
                if: kept != 0
                    Memory\destination_source_count\copy(kept name count)
                return: kept
        ---
        arena_name_record_words:
            arena :@KernelArena
            name :@char
            record :@byte
            const: words :@char
            return: int
            # an answer that comes after its document, under its name: the value that a Thread gave, or why there is none
            later:
                title :@KernelLmx Names\arena_bytes_count\intern(arena name Memory\text\measure(name))
                said :@KernelLmx 0
                if: title != 0
                    said := Door\arena_name_record_words_line_column\document(arena title record words 0U 0U)
                return: Door\lmx_to_int\given(said)
        ---
        lmx_to_int:
            said :@KernelLmx
            return: int
            # the text of an answer on the standard output, at once: on a pipe it would stay in the buffer of the stream till that is full, and the agent waits for it
            given:
                if: said = 0
                    Platform\text\line("document:\n    refused :[]char \"no memory for the answer\"\nend: document")
                else:
                    Platform\text_count\line((cast: (@char) said\storage) length(said) - 1U)
                c.fflush(c.stdout)
                return: 0
        ---
        arena_thread_to_int:
            arena :@KernelArena
            thread :@KernelLmx
            return: int
            # the first document of the queue, run and answered; 0 where none has come
            one:
                input :@DoorInput (cast: (@DoorInput) arena\door)
                old :@DoorDocument input\first
"""),(r"""                if: come = 0
                    break
""",r"""                if: come = 0
                    return: 0
"""),(r"""                if: said = 0 || length(said) = 0U
                    Platform\text\line("document:\n    refused :[]char \"no memory for the answer\"\nend: document")
                else:
                    Platform\text_count\line((cast: (@char) said\storage) length(said) - 1U)
                # an answer on a pipe stays in the buffer of the stream till it is full: the agent waits for this one
                c.fflush(c.stdout)
                done := done + 1
            return: done
""",r"""                # a document that gave no value itself and asked a Thread is answered when that one has
                if: input\later = 0 || said = 0
                    Door\lmx_to_int\given(said)
                input\later := 0
                return: 1
        ---
"""),(r"""                graph\parent := root
                return: Door\arena_name_group_method\ran(arena name group (cast: (@KernelLmx) method@))
""",r"""                graph\parent := root
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input != 0
                    input\graph := graph
                    input\title := name
                    input\later := 0
                told :@KernelLmx Door\arena_name_group_method\ran(arena name group (cast: (@KernelLmx) method@))
                if: input != 0
                    input\graph := 0
                    input\title := 0
                return: told
"""),(r"""                    if: flow != Interpreter\flows\returned
                        if: rule = 0
""",r"""                    input :@DoorInput (cast: (@DoorInput) arena\door)
                    if: input != 0
                        if: flow != Interpreter\flows\returned || value\type != 0
                            input\later := 0
                    if: flow != Interpreter\flows\returned
                        if: rule = 0
""")])
lay('stub.lm2',[(r"""                        return: 1
                # «на endturn""",r"""                        Door\item_to_int\turned(thread)
                        return: 1
                # a document of an agent has a turn of its own as a letter has
                if: Door\item_to_int\turned(thread) != 0
                    return: 1
                # «на endturn"""),(r"""                # a root that returns has ended its last turn well: what it laid leaves before the program ends
                if: arena != 0
""",r"""                # a root that returns has ended its last turn well: what it laid leaves before the program ends
                if: arena != 0
                    # the documents that have come by now are answered still: the end of the last turn is a boundary too
                    left :int 1
                    while: left != 0
                        left := Door\item_to_int\turned(thread)
"""),(r"""                # the launch record: the arguments of the program and its environment
""",r"""                # `--door`, the first word after the name of the program, is for the start and not for the program: it opens the door to an agent (kernel/door.lm2)
                doored :int 0
                if: argc > 1
                    word :@char argv[1]
                    if: Memory\text\measure(word) = 6U
                        doored := (cast: (int) (Memory\left_right_count\compare(word "--door" 6U) = 0))
                # the launch record: the arguments of the program and its environment
"""),(r"""RuntimeRecords\arena_parent_count\create_array(arena record (cast: (size_t) argc))""",r"""RuntimeRecords\arena_parent_count\create_array(arena record (cast: (size_t) (argc - doored)))"""),(r"""                while: index < argc
                    bytes :@char argv[index]
""",r"""                while: index < argc - doored
                    from :int index
                    if: index > 0
                        from := index + doored
                    bytes :@char argv[from]
"""),(r"""                return: thread
            ---
    end: Stub""",r"""                if: doored != 0
                    if: Door\arena_to_int\opened(arena) != 0
                        Platform\text\warn("the door is not opened: memory is short, or no lane can be made")
                return: thread
            ---
    end: Stub""")])
lay('exchange.lm2',[(r"""                Exchange\ask\released((cast: (@ExchangeAsk) wait\late))
                Memory\address\free(wait)
""",r"""                Exchange\ask\released((cast: (@ExchangeAsk) wait\late))
                Memory\address\free(wait\document)
                Memory\address\free(wait)
"""),(r"""        arena_ask_wait:
            arena :@KernelArena
""",r"""        arena_wait_words:
            arena :@KernelArena
            wait :@ExchangeWait
            const: words :@char
            return: int
            # why a call was not made or gives no value: to the agent whose document asked, or on the side of the program
            told:
                if: wait\document != 0
                    return: Door\arena_name_record_words\later(arena wait\document 0 words)
                Exchange\words\said(words)
                return: 0
        ---
        arena_ask_wait:
            arena :@KernelArena
"""),(r"""                made\limit := wait\limit
""",r"""                made\limit := wait\limit
                if: wait\document != 0
                    made\document := Door\name_count_to_ref_char\copied(wait\document Memory\text\measure(wait\document))
                    if: made\document = 0
                        scarce := 1
"""),(r"""                    next :@ExchangeWait wait\next
                    Exchange\wait_to_int\released(wait)
                    wait := next
                return: lost
""",r"""                    next :@ExchangeWait wait\next
                    if: wait\document != 0
                        Exchange\arena_wait_words\told(arena wait "the program ended before the answer came")
                    Exchange\wait_to_int\released(wait)
                    wait := next
                return: lost
"""),(r"""                                    if: held != 0
                                        Exchange\wait_to_int\released(held)
                                    Exchange\words\said(away)
""",r"""                                    if: held != 0
                                        Exchange\arena_wait_words\told(arena held away)
                                        Exchange\wait_to_int\released(held)
                                    else:
                                        Exchange\words\said(away)
"""),(r"""                    Exchange\words\said((cast: (@char) ((cast: (@KernelLmx) came_value))\storage))
                    told :int Exchange\arena_wait\undelivered(arena held)
""",r"""                    Exchange\arena_wait_words\told(arena held (cast: (@char) ((cast: (@KernelLmx) came_value))\storage))
                    told :int Exchange\arena_wait\undelivered(arena held)
"""),(r"""                    held\state := Exchange\delivery\stopped
""",r"""                    held\state := Exchange\delivery\stopped
                    if: held\document != 0
                        Exchange\arena_wait_words\told(arena held "the call was begun and its Thread stopped, for a failure that nobody catches")
                        # its `unanswered:` may still be called; the agent has its answer
                        Memory\address\free(held\document)
                        held\document := 0
"""),(r"""                    thrown :int Exchange\arena_wait_pair\caught(arena held (cast: (@KernelLmx) came_value))
""",r"""                    if: held\document != 0
                        failure :@LowerText LowerOut\to_ref_text\new()
                        if: failure != 0
                            LowerOut\text_word_to_int\add(failure "the method threw ")
                            LowerOut\text_lmx_to_int\add(failure (cast: (@KernelLmx) ((cast: (@@) ((cast: (@KernelLmx) came_value))\storage))[0]))
                            if: LowerOut\text_char_to_int\put(failure '\0') = 0
                                Exchange\arena_wait_words\told(arena held failure\bytes)
                            LowerOut\text_to_int\release(failure)
                    thrown :int Exchange\arena_wait_pair\caught(arena held (cast: (@KernelLmx) came_value))
"""),(r"""                if: came_value = 0
                    Exchange\wait_to_int\released(held)
                    return: Exchange\served\done
""",r"""                if: held\document != 0
                    Door\arena_name_record_words\later(arena held\document came_value 0)
                if: came_value = 0
                    Exchange\wait_to_int\released(held)
                    return: Exchange\served\done
""")])
lay('interpreter_post.lm2',[(r"""                    waits := 1
                wait :@ExchangeWait 0
""",r"""                    waits := 1
                # a post of an agent's document that names no answer: the value goes out by the door, under the name of the document
                document :@char 0
                if: InterpreterPost\lmx\written(parts\answers) = 0
                    document := Door\graph_to_ref_char\asking(parts\asks)
                    if: document != 0
                        waits := 1
                wait :@ExchangeWait 0
"""),(r"""                    wait := Exchange\post_wait\begun()
                    if: wait = 0
                        return: Interpreter\flows\memory
""",r"""                    wait := Exchange\post_wait\begun()
                    if: wait = 0
                        Memory\address\free(document)
                        return: Interpreter\flows\memory
                    wait\document := document
""")])
