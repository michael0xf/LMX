#!/usr/bin/env python3
# For 231 (opus after fable_pc, 28 December): the Thread of the build's checks wrote the verdict into a cell of the tool's graph by its address. One arena, one
# writer: the verdict goes by a letter into the tool's box before the turn is given back, and the tool takes it in its own turn. The wait for that Thread to end
# stays (it takes one turn more after it gives the turn back). usage: python3 -I apply_231_verdict.py TREE (over 229 or 230, with or without apply_race_exit)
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


tool = root / "tool.lm2"
data = tool.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")

# the turn after the lent one: the verdict is taken from the box, then the checks' Thread is stopped and settled
start = text.index("                if: ToolBuild\\build\\stage = 1\n")
end_line = "                    return: ToolBuild\\build\\verdict\n"
finish = text.index(end_line, start) + len(end_line)
old_block = text[start:finish]
assert "ToolBuild\\build\\holder != 0U" in old_block and text.count(end_line) == 1, old_block
new_block = """                if: ToolBuild\\build\\stage = 1
                    # THE VERDICT IS A LETTER the checks' Thread put into the box before it gave the turn back
                    own :@KernelLmx Thread\\ref_lmx\\current()
                    told :@KernelLmx ThreadMail\\item_queue_to_ref_lmx\\take(own Post\\lane\\inbox)
                    verdict :int 3
                    if: told != 0
                        carried :@MessageFields Message\\item_to_ref_MessageFields\\fields(told)
                        @KernelLmx:
                            around := (cast: (@KernelLmx) (carried\\graph)@)
                            said := (cast: (@KernelLmx) Records\\owner_index_to_ref\\read(around Deliver\\envelope_fields\\payload))
                        if: said != 0 && length(said) = 2U
                            cells_said :@@ (cast: (@@) said\\storage)
                            verdict := (cast: (@int) cells_said[1])@
                    else:
                        Platform\\text\\line("tool: the Thread of the checks of the build gave no verdict")
                    # THE CHECKS' THREAD IS STOPPED AND SETTLED BEFORE THE VERDICT IS RETURNED: it gives the turn back and then does one turn more, which reads the
                    # kernel's graph in the arena that the program's end releases, and no other Thread waits for it
                    if: ToolBuild\\build\\holder != 0U
                        holder :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) ToolBuild\\build\\holder))
                        made_in :@KernelArena (cast: (@KernelArena) (cast: (uintptr_t) ToolBuild\\build\\above))
                        ToolBuild\\build\\holder := 0U
                        if: Settle\\item_arena_deadline\\one_level(holder made_in Clock\\size_t\\now() + 10000U) != 0 || ThreadMail\\arena_item\\close(made_in holder) != 0
                            Platform\\text\\line("tool: the Thread of the checks of the build is still at work: its memory is not given back")
                            c.exit(verdict)
                        else:
                            Ownership\\arena\\release(made_in)
                    if: verdict != 0
                        Platform\\text_code\\line("tool: exit", verdict)
                    return: verdict
"""
text = text[:start] + new_block + text[finish:]

for old, new in [
    # the words of no memory were said at every build that runs checks, not only where memory is missing
    ("""                        c.printf("tool: no memory for the Thread that runs the checks of the build\\n")
                        result := 3
""", """                        if: above = 0 || side = 0 || donor = 0
                            c.printf("tool: no memory for the Thread that runs the checks of the build\\n")
                        result := 3
"""),
    ("""        stage :int 0
        verdict :int 0
""", """        stage :int 0
"""),
    ("""                            verdict_at :@int @(ToolBuild\\build\\verdict)
                            verdict_address :size_t (cast: (size_t) (cast: (uintptr_t) verdict_at))
                            held :@byte Records\\arena_description_source\\write(donor, Types\\arena_to_ref_lmx\\size(donor), @verdict_address)
""", """                            # the number of the request, which the verdict's letter says back
                            asked_number :size_t 1U
                            held :@byte Records\\arena_description_source\\write(donor, Types\\arena_to_ref_lmx\\size(donor), @asked_number)
"""),
    ("""                                    # the checks stay in the arena of this Thread while their letter waits: that arena is not collected at endturn, for the root of the tool has no post box
                                    # (kernel/stub.lm2 takes Turn finish, and so the collection, only with one); a box given to it needs them retained (ExecutionRoots arena_value retain)
""", """                                    # the turn is lent: kernel/stub.lm2 goes back to the entry before the end of a turn, so nothing of this arena is collected while the checks stand in it
"""),
]:
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)
tool.write_bytes(text.replace("\n", nl).encode("utf-8"))

patch("interpreter.lm2", [
    ("""            # the checks of a request run in their order; the reply is {service, number, code, rule, name} of the first that did not return 1, or code 0
""", """            # the checks of a request run in their order; the reply is {service, number, code, rule, name} of the first that did not return 1, or code 0; to a
            # lender the reply is {number, code}, a letter into its box before the turn goes back: one arena has one writer
"""),
    ("""                # A TURN LENT (PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md, the last section): a request of three cells is {the lender, the tests, the record of the
                # verdict}. The checks then stand on the LENDER's arena, which nothing else touches while its turn is lent; the verdict goes into the record and the
                # turn is given back. A request of two cells is {number, tests}: the checks of this Thread's own arena, answered by a letter
""", """                # A TURN LENT (PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md, the last section): a request of three cells is {the lender, the tests, the number of the
                # request}. The checks then stand on the LENDER's arena, which nothing else touches while its turn is lent; the verdict goes to the lender by a
                # letter and the turn is given back. A request of two cells is {number, tests}: the checks of this Thread's own arena, answered by a letter
"""),
    ("""                    # the verdict goes into the lender's place, whose address the request holds, and what a check did is said here as the long way says it
                    verdict_at :@int (cast: (@int) (cast: (uintptr_t) ((cast: (@size_t) asked[2]))@))
                    verdict_at@ := code
                    if: code != 0
""", """                    # the verdict is a letter into the lender's box, there before the turn is; what a check did is said here as the long way says it
                    home :@KernelArena Message\\canonical_chunk_size\\open(Types\\arena_to_ref_KernelArena\\canonical(arena), arena\\chunk_size)
                    sent :@KernelLmx 0
                    if: home != 0
                        answer_graph :@KernelLmx Graph\\arena_parent_count\\create(home 0 2U)
                        @byte:
                            number_said := Records\\arena_description_source\\write(home, Types\\arena_to_ref_lmx\\size(home), (cast: (@size_t) asked[2]))
                            code_said := Records\\arena_description_source\\write(home, Types\\arena_to_ref_lmx\\integer(home), @code)
                        if: answer_graph != 0 && number_said != 0 && code_said != 0
                            answered_cells :@@ (cast: (@@) answer_graph\\storage)
                            answered_cells[0] := number_said
                            answered_cells[1] := code_said
                            sent := Deliver\\arena_destination_payload\\create(home lender answer_graph)
                        if: sent = 0 || ThreadMail\\arena_item_target_donor_queue\\accept(Thread\\item_to_ref_KernelArena\\arena(lender), lender, sent, home, Post\\lane\\inbox) != Post\\status\\ok
                            Ownership\\arena\\release(home)
                            sent := 0
                    if: sent = 0
                        Platform\\text\\line("tool: the verdict of the checks of the build could not be sent")
                    if: code != 0
"""),
])
print("applied 231 verdict")
