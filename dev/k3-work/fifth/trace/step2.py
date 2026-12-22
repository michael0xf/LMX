# step 2 of the interpreter: the walk lists the checks, the list travels beside `reads`, the tool gives the program's arena to the interpreter's Thread
import io
F='dev/k3-work/fifth/kernel-3/kernel/'
def rd(n): return io.open(F+n,encoding='utf-8',newline='').read()
def wr(n,s): io.open(F+n,'w',encoding='utf-8',newline='').write(s)
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:100]); return s.replace(a,b)

s=rd('layout.lm2')
s=rep(s,"""        reads :@@, read_count :size_t, read_room :size_t
""","""        reads :@@, read_count :size_t, read_room :size_t
        # THE CHECKS OF THE BUILD (LMX_semantics :1428): where the asker wants them, each `test:` met in the DATA of a method that is written is listed instead of refused,
        # once, in the order met: a Structure of the check, its group, its method and its arguments
        tests_wanted :int
        tests :@@, test_count :size_t, test_room :size_t
""")
s=rep(s,"""        l1 :@KernelLmx, errors :@KernelLmx, c :@KernelLmx, reads :@KernelLmx, unwritten :@KernelLmx
""","""        l1 :@KernelLmx, errors :@KernelLmx, c :@KernelLmx, reads :@KernelLmx, unwritten :@KernelLmx, tests :@KernelLmx
""")
wr('layout.lm2',s)

s=rd('walk.lm2')
s=rep(s,"""            Memory\\address\\free(state\\reads)
""","""            Memory\\address\\free(state\\reads)
            Memory\\address\\free(state\\tests)
""")
s=rep(s,"""                if: Walk\\state_cell_check_to_int\\form(state checked_cells + check_at) != 0
                    state\\wanted := 0
                    Walk\\state_form_to_int\\note(state "test (a check that the build-test phase would execute)")
                    return: 1
""","""                if: Walk\\state_cell_check_to_int\\form(state checked_cells + check_at) != 0
                    state\\wanted := 0
                    listing :int 1
                    if: state\\tests_wanted != 0
                        listing := Walk\\state_holder_cell_to_int\\listed(state holder checked_cells + check_at)
                    if: listing != 0
                        Walk\\state_form_to_int\\note(state "test (a check that the build-test phase would execute)")
                        return: 1
""")
a=s.index("    state_type_to_int:\n")
s=s[:a]+"""    # A CHECK LISTED FOR THE BUILD: the Frame `test` at cell in the DATA of holder. Its one reference is the checking method, called as any call; every other field is the
    # name of a place of holder whose declared source is the argument (the candidate of the call that is compiled). 0 listed, or listed before; 1 where a part of the form
    # is not written yet; 2 where memory is short
    state_holder_cell_to_int:
        state :@WalkState
        holder :@KernelLmx
        cell :@@
        return: int
        listed:
            arena :@KernelArena state\\arena
            check :@KernelLmx (cast: (@KernelLmx) cell@)
            at :size_t 0U
            while: at < state\\test_count
                before :@@ (cast: (@@) (cast: (@KernelLmx) state\\tests[at])\\storage)
                if: (cast: (@KernelLmx) before[0]) = check
                    return: 0
                at := at + 1U
            fields :@@ (cast: (@@) check\\storage)
            method :@KernelLmx 0
            arguments :@KernelLmx Graph\\arena_parent_count\\create(arena 0 length(check))
            if: arguments = 0
                return: 2
            given :@@ (cast: (@@) arguments\\storage)
            count :size_t 0U
            at := 0U
            while: at < length(check)
                if: Walk\\state_cell_check_to_int\\reference(state fields + at) != 0
                    if: method != 0
                        return: 1
                    method := Walk\\state_slot_to_ref_lmx\\checking(state fields + at)
                    if: method = 0
                        return: 1
                else:
                    named :@KernelLmx Names\\arena_slot\\lookup(arena fields + at)
                    candidate :@byte Walk\\state_structure_name_to_ref_byte\\ready(state holder named)
                    if: candidate = 0
                        return: 1
                    given[count] := candidate
                    count := count + 1U
                at := at + 1U
            if: method = 0 || method\\parent = 0
                return: 1
            exact :@KernelLmx 0
            if: count != 0U
                exact := Graph\\arena_parent_count\\create(arena 0 count)
                if: exact = 0
                    return: 2
                slots :@@ (cast: (@@) exact\\storage)
                at := 0U
                while: at < count
                    slots[at] := given[at]
                    at := at + 1U
            item :@KernelLmx Graph\\arena_parent_count\\create(arena 0 4U)
            if: item = 0
                return: 2
            parts :@@ (cast: (@@) item\\storage)
            parts[0] := check
            parts[1] := method\\parent
            parts[2] := method
            parts[3] := exact
            if: state\\test_count >= state\\test_room
                room :size_t state\\test_room * 2U + 8U
                made :@ Walk\\address_size_to_ref\\wider((cast: (@) state\\tests) state\\test_count * sizeof(size_t) room * sizeof(size_t))
                if: made = 0
                    return: 2
                state\\tests := (cast: (@@) made)
                state\\test_room := room
            state\\tests[state\\test_count] := (cast: (@) item)
            state\\test_count := state\\test_count + 1U
            return: 0
    ---
    # the Structure that a reference of a check names: `@name`, `@` over a name, or a path whose first step is that reference and each next step a field of the Structure found
    state_slot_to_ref_lmx:
        state :@WalkState
        slot :@@
        return: @KernelLmx
        checking:
            arena :@KernelArena state\\arena
            word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
            if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                if: word = 0 || length(word) < 2U
                    return: 0
                return: Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_bytes_count\\intern(arena, (cast: (@char) word\\storage) + 1U, length(word) - 1U))
            body :@KernelLmx (cast: (@KernelLmx) slot@)
            steps :@@ (cast: (@@) body\\storage)
            if: Printer\\arena_name_word\\equals(arena word "@") != 0 && length(body) = 1U
                return: Walk\\state_name_to_ref_lmx\\structure(state Names\\arena_slot\\lookup(arena steps))
            if: Printer\\arena_name_word\\equals(arena word "\\\\") = 0 || length(body) < 2U
                return: 0
            here :@KernelLmx Walk\\state_slot_to_ref_lmx\\checking(state steps)
            at :size_t 1U
            while: here != 0 && at < length(body)
                step :@KernelLmx Names\\arena_slot\\lookup(arena steps + at)
                cells :@@ (cast: (@@) here\\storage)
                found :@KernelLmx 0
                i :size_t 0U
                while: found = 0 && i < length(here)
                    if: Names\\arena_slot\\lookup(arena cells + i) = step && Records\\value\\type_of((cast: (@byte) cells[i])) = Types\\arena_to_ref_lmx\\structure(arena)
                        found := (cast: (@KernelLmx) cells[i])
                    i := i + 1U
                here := found
                at := at + 1U
            return: here
    ---
    # the declared source of the place name of a Structure where it is a ready value, 0 where there is none or it is no value
    state_structure_name_to_ref_byte:
        state :@WalkState
        structure :@KernelLmx
        name :@KernelLmx
        return: @byte
        ready:
            arena :@KernelArena state\\arena
            cells :@@ (cast: (@@) structure\\storage)
            at :size_t 0U
            while: name != 0 && at < length(structure)
                if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = name
                    held :@byte (cast: (@byte) cells[at])
                    if: Types\\item\\bytes(Records\\value\\type_of(held)) != 0U
                        return: held
                at := at + 1U
            return: 0
    ---
"""+s[a:]
wr('walk.lm2',s)

s=rd('unit.lm2')
s=rep(s,"""        reads :@@KernelLmx
        return: int
        write:""","""        reads :@@KernelLmx
        tests :@@KernelLmx
        return: int
        write:""")
s=rep(s,"""            state\\flat := 1
            state\\holes := 1
""","""            state\\flat := 1
            state\\holes := 1
            # the asker that gives no place for the checks has the walk refuse them: it can execute none
            state\\tests_wanted := 0
            if: tests != 0
                tests@ := 0
                state\\tests_wanted := 1
""")
s=rep(s,"""                reads@ := listed
""","""                reads@ := listed
            if: outcome = 0 && tests != 0 && state\\test_count != 0U
                checks :@KernelLmx RuntimeRecords\\arena_parent_count\\create_array(arena 0 state\\test_count)
                if: checks = 0
                    outcome := 2
                else:
                    Memory\\destination_source_count\\copy((cast: (@byte) checks\\storage) (cast: (@byte) state\\tests) state\\test_count * sizeof(@))
                    tests@ := checks
""")
wr('unit.lm2',s)

s=rd('translator.lm2')
s=rep(s,"""                with_c\\reads := 0
                with_c\\unwritten := 0
""","""                with_c\\reads := 0
                with_c\\unwritten := 0
                with_c\\tests := 0
""")
s=rep(s,"""            walked :int Unit\\arena_entries_declarations_methods_errors_to_int\\write(arena entries declarations methods @errors @unwritten @reads)
""","""            tests :@KernelLmx 0
            # the checks of the build are listed for compile, whose asker runs them after the C is made; translate alone executes none and so refuses a source that needs one
            asked :@@KernelLmx 0
            if: phase = 1
                asked := @tests
            walked :int Unit\\arena_entries_declarations_methods_errors_to_int\\write(arena entries declarations methods @errors @unwritten @reads asked)
""")
s=rep(s,"""                        empty_fields\\c := 0
""","""                        empty_fields\\c := 0
                        empty_fields\\tests := 0
""")
s=rep(s,"""                with_reads\\reads := reads
""","""                with_reads\\reads := reads
                with_reads\\tests := tests
""")
wr('translator.lm2',s)

s=rd('tool.lm2')
s=rep(s,"""                result := arena_recipe_sources_program_product\\translate(arena recipe_path sources_folder program_path product_folder)
""","""                # the program is read and translated in an arena of its own: after the product is written, its checks take that arena to the interpreter's Thread
                own :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                if: own != 0
                    result := arena_recipe_sources_program_product\\translate(own recipe_path sources_folder program_path product_folder)
""")
s=rep(s,"""            # the tool says its exit code itself once: the place of a refused text was printed above, by the step that found it
""","""            # THE BUILD'S CHECKS, after everything of the product is written (a check may write the graph): the program's arena goes to the interpreter's Thread, and the
            # tool touches nothing of it any more
            if: result = 0 && answer\\tests != 0
                result := Interpreter\\arena_tests_to_int\\checked(arena answer\\tests)
            # the tool says its exit code itself once: the place of a refused text was printed above, by the step that found it
""")
s=rep(s,"""# sources are refused by the parser""","""# sources are refused by the parser""",s.count("""# sources are refused by the parser"""))
wr('tool.lm2',s)

s=rd('interpreter.lm2')
a=s.index("end: Interpreter")
s=s[:a].rstrip(' \n')+"""
    ---
    # THE CHECKS OF A BUILD, in a Thread of their own (the author, 18 December: «интерпретатор это сам отдельный L3 Thread»; LMX_semantics :1443, :1466): arena holds the
    # program's graph and becomes the Thread's; the tool sends the list and waits for one reply, the first check that did not return 1. 0 all passed, 16 one returned 0,
    # 17 one could not be run (its rule told), 3 memory or no reply
    arena_tests_to_int:
        arena :@KernelArena
        tests :@KernelLmx
        return: int
        checked:
            asker :@KernelLmx Thread\\ref_lmx\\current()
            home :@KernelArena Thread\\item_to_ref_KernelArena\\arena(asker)
            fields :@ThreadFields Thread\\item_to_ref_ThreadFields\\fields(asker)
            graph :@KernelLmx Graph\\arena_parent_count\\create(arena 0 0U)
            if: fields = 0 || graph = 0
                return: 3
            service :@KernelLmx Thread\\arena_graph_limit\\create(arena, graph, (cast: (ulong) -1))
            if: service = 0
                return: 3
            if: Calls\\arena_graph_body\\put(arena graph @(Interpreter\\arena_lexical_result\\serve)) != 0 || Thread\\arena_parent_child\\add(home asker service) != Thread\\status\\ok
                return: 3
            schedule :@KernelLmx Thread\\item_to_ref_lmx\\schedule(service)
            if: Schedule\\item_now\\wait(schedule Clock\\ulong\\now()) != 0 || RunningLane\\arena_schedule\\start(arena schedule) != 0
                return: 3
            (fields\\requests)@ += 1U
            number :size_t (fields\\requests)@
            donor :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(home), home\\chunk_size)
            if: donor = 0
                return: 3
            request :@KernelLmx Graph\\arena_parent_count\\create(donor 0 2U)
            numbered :@byte Records\\arena_description_source\\write(donor, Types\\arena_to_ref_lmx\\size(donor), @number)
            letter :@KernelLmx 0
            if: request != 0 && numbered != 0
                slots :@@ (cast: (@@) request\\storage)
                slots[0] := numbered
                slots[1] := tests
                letter := Deliver\\arena_destination_payload\\create(donor asker request)
            if: letter = 0 || ThreadMail\\arena_item_target_donor_queue\\accept(Thread\\item_to_ref_KernelArena\\arena(service), service, letter, donor, Post\\lane\\inbox) != Post\\status\\ok
                Ownership\\arena\\release(donor)
                return: 3
            reply :@KernelLmx ParserService\\arena_asker_service_number\\awaited(home asker service number)
            if: reply = 0 || length(reply) != 5U
                Platform\\text\\line("tool: the checks of the build gave no reply")
                return: 3
            answered :@@ (cast: (@@) reply\\storage)
            code :int (cast: (@int) answered[2])@
            if: code != 0
                rule :@KernelLmx (cast: (@KernelLmx) answered[3])
                name :@KernelLmx (cast: (@KernelLmx) answered[4])
                line :@LowerText LowerOut\\to_ref_text\\new()
                if: line != 0
                    LowerOut\\text_word_to_int\\add(line "tool: the check of the build ")
                    LowerOut\\text_lmx_to_int\\add(line name)
                    if: code = 16
                        LowerOut\\text_word_to_int\\add(line " returned 0: the build stops")
                    else:
                        LowerOut\\text_word_to_int\\add(line " did not run: ")
                        LowerOut\\text_lmx_to_int\\add(line rule)
                    Platform\\text_count\\line(line\\bytes line\\used)
                    LowerOut\\text_to_int\\release(line)
            return: code
    ---
    # a turn of the interpreter: every request in its mailbox gets its reply
    arena_lexical_result:
        arena :@KernelArena
        lexical :@KernelLmx
        result :@int
        return: int
        serve:
            service :@KernelLmx Thread\\ref_lmx\\current()
            while: 1
                letter :@KernelLmx ThreadMail\\item_queue_to_ref_lmx\\take(service Post\\lane\\inbox)
                if: letter = 0
                    break
                Interpreter\\arena_service_letter\\answer(arena service letter)
            result@ := 0
            return: 0
        ---
    arena_service_letter:
        arena :@KernelArena
        @KernelLmx: service letter
        return: int
        # the checks of a request run in their order; the reply is {service, number, code, rule, name} of the first that did not return 1, or code 0
        answer:
            asker :@KernelLmx Deliver\\letter\\read(letter)
            if: asker = 0
                return: 1
            message :@MessageFields Message\\item_to_ref_MessageFields\\fields(letter)
            @KernelLmx:
                envelope := (cast: (@KernelLmx) (message\\graph)@)
                request := (cast: (@KernelLmx) Records\\owner_index_to_ref\\read(envelope Deliver\\envelope_fields\\payload))
            asked :@@ (cast: (@@) request\\storage)
            tests :@KernelLmx (cast: (@KernelLmx) asked[1])
            items :@@ (cast: (@@) tests\\storage)
            code :int 0
            rule :@char ""
            name :@KernelLmx 0
            value :@StaticValue (cast: (@StaticValue) Memory\\count_size\\allocate(1U sizeof(StaticValue)))
            if: value = 0
                return: 1
            at :size_t 0U
            while: code = 0 && at < length(tests)
                item :@KernelLmx (cast: (@KernelLmx) items[at])
                parts :@@ (cast: (@@) item\\storage)
                said :@char 0
                flow :int Interpreter\\arena_group_method_arguments_result_rule_to_int\\run(arena (cast: (@KernelLmx) parts[1]) (cast: (@KernelLmx) parts[2]) (cast: (@KernelLmx) parts[3]) value @said)
                if: flow != Interpreter\\flows\\returned
                    code := 17
                    if: said != 0
                        rule := said
                else:
                    if: value\\magnitude = 0ULL
                        code := 16
                if: code != 0
                    name := Names\\arena_address\\lookup(arena (cast: (@) parts[1]))
                at := at + 1U
            Memory\\address\\free(value)
            donor :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
            if: donor = 0
                return: 1
            reply :@KernelLmx Graph\\arena_parent_count\\create(donor 0 5U)
            answered :@KernelLmx 0
            if: reply != 0
                slots :@@ (cast: (@@) reply\\storage)
                slots[0] := Records\\arena_description_source\\write(donor, Types\\arena_to_ref_lmx\\thread_pointer(donor), @service)
                slots[1] := asked[0]
                slots[2] := Records\\arena_description_source\\write(donor, Types\\arena_to_ref_lmx\\integer(donor), @code)
                slots[3] := Literal\\arena_bytes_count\\text(donor rule Memory\\text\\measure(rule))
                if: name != 0 && length(name) != 0U
                    slots[4] := Literal\\arena_bytes_count\\text(donor (cast: (@char) name\\storage) length(name))
                else:
                    slots[4] := Literal\\arena_bytes_count\\text(donor "?" 1U)
                slots[1] := Records\\arena_description_source\\write(donor, Types\\arena_to_ref_lmx\\size(donor), (cast: (@size_t) asked[0]))
                answered := Deliver\\arena_destination_payload\\create(donor asker reply)
            if: answered = 0 || Deliver\\arena_postman_letter_destination_donor\\send(arena service answered asker donor) != Deliver\\status\\ok
                Ownership\\arena\\release(donor)
                return: 1
            return: 0
end: Interpreter
"""
wr('interpreter.lm2',s)
print('ok')
