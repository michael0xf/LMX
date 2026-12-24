# apply_refusal.py FOLDER: a call that is not made is told to its asker (fable_pc, POST-AND-THREAD-READING-20261223, findings 1, 5, 6, 7): exchange, stub, settle, thread of FOLDER
import sys,os
d=sys.argv[1]
def lay(name,prs):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read()
    for o,n in prs:
        assert t.count(o)==1,(name,t.count(o),o[:90]); t=t.replace(o,n)
    open(p,'w',encoding='utf-8').write(t); print(name,len(prs))
def between(name,a,b,n):
    p=os.path.join(d,name); t=open(p,encoding='utf-8').read(); i=t.index(a); j=t.index(b,i)
    open(p,'w',encoding='utf-8').write(t[:i]+n+t[j:])
lay('exchange.lm2',[
("""            call :int 1
            reply :int 2
""","""            call :int 1
            reply :int 2
            # a call that was not made: the number of the wait, and in `value` the words that say why. Till `undelivered:` is written it closes the wait and is said on the asker's side
            refusal :int 3
"""),
("KernelArena exchange. end 1: the letters of the turn that is over leave. end 0:","KernelArena exchange. end 2: the Thread ends, and the calls left in its box are answered with a refusal. end 1: the letters of the turn that is over leave. end 0:"),
("""                if: end != 0
                    Exchange\\arena_item_success\\boundary(arena item 1)
                    return: 0
                letter :@KernelLmx ThreadMail\\item_queue_to_ref_lmx\\take(item Post\\lane\\inbox)
                if: letter = 0
                    return: 0
                outcome :int Exchange\\served\\done
                kind :int Exchange\\letter_to_int\\kind(letter)
                if: kind = Exchange\\kinds\\call
                    outcome := Exchange\\call\\run(letter)
                if: kind = Exchange\\kinds\\reply
                    outcome := Exchange\\reply\\run(letter)
                Exchange""","""                if: end != 0
                    Exchange\\arena_item_success\\boundary(arena item 1)
                    if: end = 2
                        Exchange\\arena_item_to_int\\ended(arena item)
                    return: 0
                outcome :int Exchange\\item_to_int\\served(item)
                if: outcome < 0
                    return: 0
                Exchange"""),
("""        arena_kind_wait_path_inputs_value:
""","""        item_to_int:
            item :@KernelLmx
            return: int
            # one letter of the exchange taken from the box and served, for a turn (15.5.1); -1 where there is none
            served:
                letter :@KernelLmx Exchange\\item_to_ref_lmx\\next(item)
                if: letter = 0
                    return: -1
                if: Exchange\\letter_to_int\\kind(letter) = Exchange\\kinds\\call
                    return: Exchange\\call\\run(letter)
                return: Exchange\\reply\\run(letter)
        ---
        item_to_ref_lmx:
            item :@KernelLmx
            return: @KernelLmx
            # the first letter of the exchange in the box, taken; one that is no call and no answer is left where it stands, for `receive` («Receiving a letter as data does not execute its contents», 15.11.3)
            next:
                fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(item)
                if: fields = 0 || (fields\\mail)@ = 0
                    return: 0
                box :@KernelLmx (cast: (@KernelLmx) (fields\\mail)@)
                if: Post\\box_to_size_t\\inbox(box) = 0U
                    return: 0
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(item)
                cursor :@KernelLmx Post\\arena_box_to_ref_lmx\\open(arena box)
                if: cursor = 0
                    return: 0
                shown :@KernelLmx Post\\cursor_to_ref_lmx\\next(cursor)
                while: shown != 0 && Exchange\\letter_to_int\\kind(shown) = 0
                    shown := Post\\cursor_to_ref_lmx\\next(cursor)
                if: shown != 0
                    shown := Post\\arena_cursor\\take(arena cursor)
                Post\\cursor_to_int\\close(cursor)
                return: shown
        ---
        arena_item_to_int:
            arena :@KernelArena
            item :@KernelLmx
            return: int
            # THE THREAD ENDS: every call left in its box is answered with a refusal, so that no wait of an asker stays for a Thread that is no more (15.11.2); an answer that is left is for nobody
            ended:
                letter :@KernelLmx Exchange\\item_to_ref_lmx\\next(item)
                while: letter != 0
                    if: Exchange\\letter_to_int\\kind(letter) = Exchange\\kinds\\call
                        number :@ulonglong (cast: (@ulonglong) Exchange\\letter_index\\cell(letter Exchange\\fields\\wait))
                        asker :@KernelLmx Deliver\\letter\\read(letter)
                        if: asker != 0
                            Exchange\\arena_from_to_wait_words\\refused(arena item asker number@ "the Thread that was asked has ended")
                    letter := Exchange\\item_to_ref_lmx\\next(item)
                return: Exchange\\arena_item_success\\boundary(arena item 1)
        ---
        item_destination_to_int:
            @KernelLmx: item destination
            return: int
            # whether a letter of item reaches destination in one step: itself, its maker, or a Thread it made and still holds. Asked by addresses alone, for a Thread that was settled is no longer there to be
            # read; any other, a neighbour or a child's child, would have its call made by the Thread on the way
            near:
                if: destination = 0
                    return: 0
                if: destination = item || destination = Thread\\item_to_ref_lmx\\parent(item)
                    return: 1
                return: Thread\\parent_child\\contains(item destination)
        ---
        words:
            text :@char
            return: int
            # what became of a call, said by its asker
            said:
                head :@char "a call of a post was not made: "
                before :size_t Memory\\text\\measure(head)
                count :size_t Memory\\text\\measure(text)
                line :@char (cast: (@char) Memory\\count_size\\allocate(before + count + 1U, 1U))
                if: line = 0
                    Platform\\text\\line(text)
                    return: 1
                Memory\\destination_source_count\\copy(line head before)
                Memory\\destination_source_count\\copy(line + before text count)
                line[before + count] := '\\0'
                Platform\\text\\line(line)
                Memory\\address\\free(line)
                return: 0
        ---
        arena_kind_wait_path_inputs_value:
"""),
("""            # what the letter carries, a call or a reply; 0 where it is neither
            kind:
                held :@int (cast: (@int) Exchange\\letter_index\\cell(letter Exchange\\fields\\kind))
                if: held = 0
                    return: 0
                return: held@
""","""            # what the letter carries, a call, a reply or a refusal; 0 where it is none of them. The TYPEs of the cells are asked first: a letter of the program itself may have as many
            kind:
                held :@byte Exchange\\letter_index\\cell(letter Exchange\\fields\\kind)
                wait :@byte Exchange\\letter_index\\cell(letter Exchange\\fields\\wait)
                if: held = 0 || wait = 0
                    return: 0
                if: Types\\item\\bytes(Records\\value\\type_of(held)) != sizeof(int) || Types\\item\\bytes(Records\\value\\type_of(wait)) != sizeof(ulonglong)
                    return: 0
                kind :int (cast: (@int) held)@
                if: kind != Exchange\\kinds\\call && kind != Exchange\\kinds\\reply && kind != Exchange\\kinds\\refusal
                    return: 0
                return: kind
"""),
("""        arena_path_inputs_value:
            arena :@KernelArena
            @KernelLmx: path inputs
            value :@StaticValue
            return: int
""","""        group_to_int:
            group :@KernelLmx
            return: int
            # whether the methods of the group give a value: it has the description of a result
            result:
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: name != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena name "return") != 0
                        return: 1
                    at := at + 1U
                return: 0
        ---
        arena_path_inputs_value_answered_words:
            arena :@KernelArena
            @KernelLmx: path inputs
            value :@StaticValue
            # 1 where an answer waits for the value
            answered :int
            words :@@char
            return: int
"""),
("its value in value. What it refuses is said\n","its value in value. Why it refuses is in words\n"),
("""                if: method = 0
                    Platform\\text\\line("a letter calls a method that is not there")
                    return: Exchange\\served\\refused
""","""                words@ := 0
                if: method = 0
                    words@ := "a letter calls a method that is not there"
                    return: Exchange\\served\\refused
                # «A no-result callable produces no synthetic reply» (15.11.1): an answer would wait for what never comes, so the call is refused before it is made
                if: answered != 0
                    if: Exchange\\group_to_int\\result(method\\parent) = 0
                        words@ := "the method gives no value, and an answer waits for one"
                        return: Exchange\\served\\refused
"""),
("""                if: rule != 0
                    Platform\\text\\line(rule)
                Memory\\address\\free(value\\rule)
""","""                words@ := rule
                if: rule = 0
                    words@ := "the call was refused"
                Memory\\address\\free(value\\rule)
"""),
("""                answer :int Exchange\\arena_path_inputs_value\\called(arena path inputs value)
                if: answer = Exchange\\served\\done && wait@ != 0ULL
                    answer := Exchange\\arena_asker_wait_value\\replied(arena asker wait@ value)
                Memory\\address\\free(value)
                return: answer
""","""                words :@char 0
                answer :int Exchange\\arena_path_inputs_value_answered_words\\called(arena path inputs value (cast: (int) (wait@ != 0ULL)) @words)
                if: answer = Exchange\\served\\done && wait@ != 0ULL
                    answer := Exchange\\arena_asker_wait_value\\replied(arena asker wait@ value)
                    if: answer = Exchange\\served\\refused
                        words := "it was made, but a value of its TYPE is not carried by a letter yet"
                Memory\\address\\free(value)
                if: answer = Exchange\\served\\refused
                    if: Exchange\\arena_from_to_wait_words\\refused(arena Thread\\ref_lmx\\current() asker wait@ words) != 0
                        return: Exchange\\served\\memory
                return: answer
        ---
        arena_from_to_wait_words:
            arena :@KernelArena
            @KernelLmx: from to
            wait :ulonglong
            words :@char
            return: int
            # why a call was not made, laid among the letters that leave; where the asker wants no outcome it has no wait to close, and the words are said here. 1 where memory is short
            refused:
                if: wait = 0ULL
                    Exchange\\words\\said(words)
                    return: 0
                donor :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                if: donor = 0
                    return: 1
                held :@KernelLmx Names\\arena_bytes_count\\intern(donor words Memory\\text\\measure(words) + 1U)
                if: held != 0
                    if: Exchange\\arena_from_to_payload_donor\\posted(arena from to Exchange\\arena_kind_wait_path_inputs_value\\payload(donor Exchange\\kinds\\refusal wait 0 0 (cast: (@byte) held)) donor) = 0
                        return: 0
                Ownership\\arena\\release(donor)
                return: 1
"""),
("""                        if: record = 0
                            Platform\\text\\line("a value of this TYPE is not carried by a letter yet")
                            outcome""","""                        if: record = 0
                            outcome"""),
("""                    gone :int 0
                    if: success != 0
                        gone := (cast: (int) (Deliver\\arena_postman_letter_destination_donor\\send(arena item at\\letter at\\to at\\donor) = Deliver\\status\\ok))
                        if: gone = 0
                            lost := lost + 1
                            Platform\\text\\line("a letter has no way to its Thread")
""","""                    gone :int 0
                    if: success != 0
                        if: Exchange\\item_destination_to_int\\near(item at\\to) != 0
                            gone := (cast: (int) (Deliver\\arena_postman_letter_destination_donor\\send(arena item at\\letter at\\to at\\donor) = Deliver\\status\\ok))
                        if: gone = 0
                            lost := lost + 1
                            if: Exchange\\letter_to_int\\kind(at\\letter) = Exchange\\kinds\\call
                                # the original request could not be delivered (15.11.2): its wait ends here, on the asker's side
                                number :@ulonglong (cast: (@ulonglong) Exchange\\letter_index\\cell(at\\letter Exchange\\fields\\wait))
                                held :@ExchangeWait Exchange\\arena_number\\taken(arena number@)
                                if: held != 0
                                    Exchange\\wait_to_int\\released(held)
                                Exchange\\words\\said("its Thread has ended, or is neither this one, nor its maker, nor one it made")
                            else:
                                Platform\\text\\line("the outcome of a call has no way to its asker")
"""),
("""                # a method that gives no value makes no answer (15.11.1): its letter closes the wait, which nothing else would, and no call of the program is made
                came_value :@byte Exchange\\letter_index\\cell(letter Exchange\\fields\\value)
                if: came_value = 0
""","""                came_value :@byte Exchange\\letter_index\\cell(letter Exchange\\fields\\value)
                # the call was not made: no answer of the program is called, its wait is closed, and the asker says why
                if: Exchange\\letter_to_int\\kind(letter) = Exchange\\kinds\\refusal && came_value != 0
                    Exchange\\words\\said((cast: (@char) ((cast: (@KernelLmx) came_value))\\storage))
                    Exchange\\wait_to_int\\released(held)
                    return: Exchange\\served\\done
                if: came_value = 0
"""),
])
p=os.path.join(d,'exchange.lm2'); t=open(p,encoding='utf-8').read()
o="                return: Exchange\\arena_path_inputs_value\\called(arena ask\\path inputs value)\n"; assert t.count(o)==1
t=t.replace(o,"""                words :@char 0
                outcome :int Exchange\\arena_path_inputs_value_answered_words\\called(arena ask\\path inputs value 0 @words)
                if: outcome = Exchange\\served\\refused
                    Platform\\text\\line(words)
                return: outcome
"""); open(p,'w',encoding='utf-8').write(t)
lay('stub.lm2',[("""                        turned :@Exchange\\Turned (cast: (@Exchange\\Turned) arena\\exchange)
                        turned(thread, 1)
""","""                        turned :@Exchange\\Turned (cast: (@Exchange\\Turned) arena\\exchange)
                        turned(thread, 2)
""")])
lay('settle.lm2',[("""                if: ThreadMail\\arena_item\\close(child_arena target) != 0
                    return: status\\invalid
""","""                # the calls that came after its last turn are answered with a refusal, before its box closes (Exchange item_end); a Thread that no `post:` touches has 0 here
                if: child_arena\\exchange != 0
                    turned :@Exchange\\Turned (cast: (@Exchange\\Turned) child_arena\\exchange)
                    turned(target, 2)
                if: ThreadMail\\arena_item\\close(child_arena target) != 0
                    return: status\\invalid
""")])
p=os.path.join(d,'thread.lm2'); t=open(p,encoding='utf-8').read()
i=t.index("                # a turn takes ONE letter (book 15.5.1) and gives it by its kind to the exchange"); j=t.index("                result@ := 0\n",i)
t=t[:i]+"                # a turn takes ONE letter (book 15.5.1), of those that are the exchange's (kernel/exchange.lm2); 2 from it fails the turn\n                outcome :int Exchange\\item_to_int\\served(made)\n"+t[j:]
i=t.index("                # the maker may be asked by the Thread it made"); j=t.index("                return: made\n",i); t=t[:i]+t[j:]
o="                schedule :@KernelLmx Thread\\item_to_ref_lmx\\schedule(made)\n                if: Schedule\\item_now\\wait"; assert t.count(o)==1
t=t.replace(o,"                # both sides exchange letters from now on: the maker may be asked without ever posting itself, and the calls left with the made one are answered when it ends (Exchange item_end)\n                arena\\exchange := (cast: (@) @(Exchange\\item_end\\turned))\n                own\\exchange := arena\\exchange\n"+o)
open(p,'w',encoding='utf-8').write(t)
