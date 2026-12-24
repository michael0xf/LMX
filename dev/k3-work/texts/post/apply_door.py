# apply_door.py KERNELFOLDER [files]: A DOCUMENT OF AN AGENT IS A LETTER (dev/k3-work/texts/door/SECOND-SLICE.md): served at the boundary of the root's turn; the start knows one launch text, `Door\answered()`; `answer: Door\tell` in a
# document gives the value to the agent (fable_pc, AGENT-API-20261223.md, its end). layout, door, stub, exchange, interpreter_post, interpreter; after apply_main.py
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
            # the name of the document that runs, or whose handler runs, 0 between them; 1 once a post of it waits for a value that the door gives out; how often `Door\tell` has told since
            title :@KernelLmx
            later :int
            told :int
"""),("""            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
""","""            # 1 since the boundary of the turn that made it: its letter has left
            sent :int
            # the name of the document of an agent whose post it is, on the heap; 0 for a post of the program; and 1 where its answer is `Door\tell`: its outcome is given out by the door (kernel/door.lm2)
            document :@char
            door :int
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
        ref_char:
            return: @char
            # the name of the document that is served now, on the heap, for a wait that is being prepared; 0 where none is
            serving:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: arena = 0
                    return: 0
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input = 0
                    return: 0
                if: input\title = 0
                    return: 0
                return: Door\name_count_to_ref_char\copied((cast: (@char) input\title\storage) length(input\title))
        ---
        arena_wait_to_int:
            arena :@KernelArena
            wait :@ExchangeWait
            return: int
            # a handler of a document's post runs: `Door\tell` in it speaks under the name of that document
            begins:
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input = 0
                    return: 0
                input\told := 0
                input\title := 0
                if: wait\document != 0
                    input\title := Names\arena_bytes_count\intern(arena wait\document Memory\text\measure(wait\document))
                return: 0
            # it has run: how often it told
            ends:
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input = 0
                    return: 0
                input\title := 0
                return: input\told
        ---
        state_value_record:
            state :@InterpreterState
            value :@StaticValue
            record :@byte
            return: int
            # `Door\tell(x)` in a document or in a handler of its post: the value goes to the agent, under the name of the document; 1 where no document is served
            tell:
                arena :@KernelArena state\arena
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input = 0
                    return: 1
                if: input\title = 0
                    return: 1
                if: record != 0
                    Door\lmx_to_int\given(Door\arena_name_record_words_line_column\document(arena input\title record 0 0U 0U))
                else:
                    Door\lmx_to_int\given(Door\state_name_value\said(state input\title value))
                input\told := input\told + 1
                return: 0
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
""",r"""                # a document that gave no value itself is answered by what `Door\tell` tells, at once or when a Thread has answered
                if: input\later = 0 || said = 0
                    Door\lmx_to_int\given(said)
                input\later := 0
                return: 1
        ---
        arena_text_count_words:
            arena :@KernelArena
            text :@char
            count :size_t
            const: words :@char
            return: int
            # a document that is not run is answered by why, under its own name where its first line has one
            refused:
                title :@KernelLmx 0
                stop :size_t 0U
                while: stop < count && text[stop] != 10
                    stop := stop + 1U
                named :size_t Door\line_count_to_size_t\headed(text stop)
                if: named != 0U
                    title := Names\arena_bytes_count\intern(arena text named)
                return: Door\lmx_to_int\given(Door\arena_name_record_words_line_column\document(arena title 0 words 0U 0U))
        ---
        arena_to_size_t:
            arena :@KernelArena
            return: size_t
            # THE PROGRAM HAS ENDED: a document that waits is a letter that nobody takes any more, it is refused and not run (html/LMX_semantics 15.5.1: an input is consumed by a turn, and there is none after the last); how many they were
            ended:
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input = 0
                    return: 0U
                count :size_t 0U
                come :@DoorDocument (cast: (@DoorDocument) Memory\cell\acquire(@(input\first\next)))
                while: come != 0
                    Memory\address\free(input\first)
                    input\first := come
                    Door\arena_text_count_words\refused(arena come\text come\count "the program has ended")
                    Memory\address\free(come\text)
                    come\text := 0
                    count := count + 1U
                    come := (cast: (@DoorDocument) Memory\cell\acquire(@(come\next)))
                return: count
        ---
"""),(r"""                graph\parent := root
                return: Door\arena_name_group_method\ran(arena name group (cast: (@KernelLmx) method@))
""",r"""                graph\parent := root
                input :@DoorInput (cast: (@DoorInput) arena\door)
                if: input != 0
                    input\title := name
                    input\later := 0
                    input\told := 0
                told :@KernelLmx Door\arena_name_group_method\ran(arena name group (cast: (@KernelLmx) method@))
                if: input != 0
                    input\title := 0
                return: told
"""),(r"""                    if: flow != Interpreter\flows\returned
                        if: rule = 0
""",r"""                    input :@DoorInput (cast: (@DoorInput) arena\door)
                    if: input != 0
                        if: input\told != 0
                            input\later := 1
                        if: flow != Interpreter\flows\returned || value\type != 0
                            input\later := 0
                    if: flow != Interpreter\flows\returned
                        if: rule = 0
"""),(r"""                        if: value\type = 0
                            said := Door\arena_name_record_words_line_column\document(arena name 0 0 0U 0U)
                        else:
                            state\arena := arena
                            record :@byte Interpreter\state_type_value_to_ref_byte\record(state value\type value)
""",r"""                        state\arena := arena
                        said := Door\state_name_value\said(state name value)
                Memory\address\free(state)
                Memory\address\free(value)
                return: said
        ---
        state_name_value:
            state :@InterpreterState
            name :@KernelLmx
            value :@StaticValue
            return: @KernelLmx
            # the answer that holds a value; nothing in it where there is none
            said:
                        arena :@KernelArena state\arena
                        said :@KernelLmx 0
                        if: value\type = 0
                            said := Door\arena_name_record_words_line_column\document(arena name 0 0 0U 0U)
                        else:
                            record :@byte Interpreter\state_type_value_to_ref_byte\record(state value\type value)
"""),(r"""                            said := Door\arena_name_record_words_line_column\document(arena name record words 0U 0U)
                        ---
                Memory\address\free(state)
                Memory\address\free(value)
                return: said
""",r"""                            said := Door\arena_name_record_words_line_column\document(arena name record words 0U 0U)
                        return: said
""")])
# the block that became a method of its own stands at the indentation of one
if not only or 'door.lm2' in only:
    p=os.path.join(d,'door.lm2'); L=open(p,encoding='utf-8').read().split('\n'); a=L.index('            said:')+1; b=a
    while L[b]!='        ---': b+=1
    open(p,'w',encoding='utf-8').write('\n'.join(L[:a]+[l[8:] if l.startswith(' '*24) else l for l in L[a:b]]+L[b:]))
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
                    # a document of an agent that came too late is refused, and not run
                    Door\arena_to_size_t\ended(arena)
"""),(r"""                # the launch record: the arguments of the program and its environment
""",r"""                # THE LAUNCH TEXT: what a start is given is LMX (the author, 18 December: «аргументы запуска -- тоже LMX»). Read in general it is not yet: one text is known, the line by which a program itself opens its door to an agent
                # (kernel/door.lm2); it is the first word after the name of the program, and the program does not see it
                doored :int 0
                if: argc > 1
                    word :@char argv[1]
                    if: Memory\text\measure(word) = 15U
                        doored := (cast: (int) (Memory\left_right_count\compare(word "Door\\answered()" 15U) = 0))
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
                if: wait\door != 0 && wait\document != 0
                    return: Door\arena_name_record_words\later(arena wait\document 0 words)
                Exchange\words\said(words)
                return: 0
        ---
        arena_ask_wait:
            arena :@KernelArena
"""),(r"""                made\limit := wait\limit
""",r"""                made\limit := wait\limit
                made\door := wait\door
                if: wait\document != 0
                    made\document := Door\name_count_to_ref_char\copied(wait\document Memory\text\measure(wait\document))
                    if: made\document = 0
                        scarce := 1
"""),(r"""                    next :@ExchangeWait wait\next
                    Exchange\wait_to_int\released(wait)
                    wait := next
                return: lost
""",r"""                    next :@ExchangeWait wait\next
                    if: wait\door != 0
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
""",r"""                    if: held\door = 0
                        Exchange\words\said((cast: (@char) ((cast: (@KernelLmx) came_value))\storage))
                    Door\arena_wait_to_int\begins(arena held)
                    told :int Exchange\arena_wait\undelivered(arena held)
                    # what the document's own `undelivered:` has told stands for the answer
                    if: Door\arena_wait_to_int\ends(arena held) = 0 && held\door != 0
                        Exchange\arena_wait_words\told(arena held (cast: (@char) ((cast: (@KernelLmx) came_value))\storage))
"""),(r"""                    held\state := Exchange\delivery\stopped
""",r"""                    held\state := Exchange\delivery\stopped
                    if: held\door != 0
                        Exchange\arena_wait_words\told(arena held "the call was begun and its Thread stopped, for a failure that nobody catches")
                        # its `unanswered:` may still be called; the agent has its answer
                        held\door := 0
"""),(r"""                    thrown :int Exchange\arena_wait_pair\caught(arena held (cast: (@KernelLmx) came_value))
""",r"""                    Door\arena_wait_to_int\begins(arena held)
                    thrown :int Exchange\arena_wait_pair\caught(arena held (cast: (@KernelLmx) came_value))
                    if: Door\arena_wait_to_int\ends(arena held) = 0 && held\door != 0
                        failure :@LowerText LowerOut\to_ref_text\new()
                        if: failure != 0
                            LowerOut\text_word_to_int\add(failure "the method threw ")
                            LowerOut\text_lmx_to_int\add(failure (cast: (@KernelLmx) ((cast: (@@) ((cast: (@KernelLmx) came_value))\storage))[0]))
                            if: LowerOut\text_char_to_int\put(failure '\0') = 0
                                Exchange\arena_wait_words\told(arena held failure\bytes)
                            LowerOut\text_to_int\release(failure)
"""),(r"""                if: came_value = 0
                    Exchange\wait_to_int\released(held)
                    return: Exchange\served\done
""",r"""                if: held\door != 0 && held\document != 0
                    Door\arena_name_record_words\later(arena held\document came_value 0)
                if: came_value = 0
                    Exchange\wait_to_int\released(held)
                    return: Exchange\served\done
"""),(r"""                        result := Exchange\arena_method_inputs_value_words_thrown\called(arena ask\handler whole value 0 1 @words 0)
""",r"""                        Door\arena_wait_to_int\begins(arena wait)
                        result := Exchange\arena_method_inputs_value_words_thrown\called(arena ask\handler whole value 0 1 @words 0)
                        Door\arena_wait_to_int\ends(arena wait)
""")])
lay('interpreter_post.lm2',[(r'''                    wait := Exchange\post_wait\begun()
                    if: wait = 0
                        return: Interpreter\flows\memory
''',r'''                    wait := Exchange\post_wait\begun()
                    if: wait = 0
                        return: Interpreter\flows\memory
                    wait\document := Door\ref_char\serving()
'''),(r'''                path :@KernelLmx (cast: (@KernelLmx) slot@)
                steps :@@ (cast: (@@) path\storage)
                count :size_t length(path)
''',r'''                path :@KernelLmx (cast: (@KernelLmx) slot@)
                steps :@@ (cast: (@@) path\storage)
                count :size_t length(path)
                # the agent whose document this is: the value goes out by the door
                if: answer != 0 && InterpreterPost\arena_path_to_int\tells(arena path) != 0
                    if: wait\document = 0
                        return: Interpreter\state_rule_to_int\refuse(state "Door\\tell: no document of an agent is served here")
                    wait\door := 1
                    input :@DoorInput (cast: (@DoorInput) arena\door)
                    input\later := 1
                    return: Interpreter\flows\next
'''),('        lmx:\n            part :@KernelLmx\n',r'''        arena_path_to_int:
            arena :@KernelArena
            path :@KernelLmx
            return: int
            # whether the path is `Door\tell`, called or named
            tells:
                if: length(path) != 2U
                    return: 0
                steps :@@ (cast: (@@) path\storage)
                if: Printer\arena_place\field(arena steps) != Printer\field\atom
                    return: 0
                if: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena steps) "Door") = 0
                    return: 0
                return: Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena steps + 1U) "tell")
        ---
        state_path_to_int:
            state :@InterpreterState
            path :@KernelLmx
            return: int
            # the statement `Door\tell(x)`: a value of any TYPE that has a text, a text as written, an Array
            told:
                arena :@KernelArena state\arena
                call :@@ ((cast: (@@) path\storage) + 1U)
                if: Printer\arena_place\field(arena call) != Printer\field\frame
                    return: Interpreter\state_rule_to_int\refuse(state "Door\\tell takes one value")
                actuals :@KernelLmx (cast: (@KernelLmx) call@)
                if: length(actuals) != 1U
                    return: Interpreter\state_rule_to_int\refuse(state "Door\\tell takes one value")
                valued :@@ (cast: (@@) actuals\storage)
                written :@KernelLmx (cast: (@KernelLmx) valued@)
                record :@byte 0
                if: Builder\list_place_to_int\cell(state\list valued) = Builder\cells\value
                    if: Records\value\type_of((cast: (@byte) written)) != Types\arena_to_ref_lmx\name(arena) && Interpreter\state_type_to_ref_lmx\element(state Records\value\type_of((cast: (@byte) written))) != 0
                        record := (cast: (@byte) written)
                if: record = 0
                    record := Interpreter\state_slot_to_ref_byte\arrayed(state valued)
                answer :@StaticValue state\answer
                if: record = 0
                    flow :int Interpreter\state_slot_to_int\computed(state valued)
                    if: flow != Interpreter\flows\next
                        return: flow
                    # a number as written has no TYPE till a place gives it one
                    if: answer\type = 0
                        if: answer\floating != 0
                            answer\type := Literal\arena_spelled\system(arena "double")
                        else:
                            answer\type := Literal\arena_spelled\system(arena "longlong")
                if: Door\state_value_record\tell(state answer record) != 0
                    return: Interpreter\state_rule_to_int\refuse(state "Door\\tell: no document of an agent is served here")
                answer\type := 0
                return: Interpreter\flows\next
        ---
        lmx:
            part :@KernelLmx
''')])
lay('interpreter.lm2',[(r'''                if: Printer\arena_name_word\equals(arena word "\\") != 0
                    steps :@@ (cast: (@@) holder\storage)
                    # `\x`, a path of one step''',r'''                if: Printer\arena_name_word\equals(arena word "\\") != 0
                    # the one word of a document to the agent that sent it (kernel/door.lm2)
                    if: InterpreterPost\arena_path_to_int\tells(arena holder) != 0
                        return: InterpreterPost\state_path_to_int\told(state holder)
                    steps :@@ (cast: (@@) holder\storage)
                    # `\x`, a path of one step''')])
