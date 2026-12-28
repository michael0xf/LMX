# apply_roads.py TREE (over 230 or 231): which road each letter took (opus and fable_pc, 28 December; for 232). Only under the environment variable LMX_LETTER_ROADS, read
# once at start: one line a letter on the error output, «lmx letter: ask|reply machine|interpreter group/method», where the Exchange chooses the road; a product run
# without the variable pays one test of a flag a letter. The acceptance sets the variable and tells the totals at the end of the table, a list by rows beside them
import io, sys

def mend(path, pairs):
    raw = io.open(path, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    text = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert text.count(old) == 1, (path, text.count(old), old)
        text = text.replace(old, new)
    io.open(path, "w", encoding="utf-8", newline="").write(text.replace("\n", nl))

kernel = sys.argv[1] + "/lmx-dev/kernel-3/kernel/"
mend(kernel + "layout.lm2", [("""            catalogue_whole :int
""", """            catalogue_whole :int
            # LMX_LETTER_ROADS was set at start (the acceptance): each letter says its road on the error output (kernel/exchange.lm2); letter_ask is 1 while the call a
            # letter asks runs, so that its line is told from that of a reply
            letter_roads :int
            letter_ask :int
""")])
mend(kernel + "stub.lm2", [("""                arena\\program_graph := root
""", """                if: Platform\\name\\environment("LMX_LETTER_ROADS") != 0
                    roads :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                    if: roads != 0
                        roads\\letter_roads := 1
                arena\\program_graph := root
""")])
mend(kernel + "exchange.lm2", [
    ("""                thrown :@KernelLmx 0
                answer :int Exchange\\arena_method_inputs_value_words_thrown\\called(arena asked inputs value (cast: (int) (wait@ != 0ULL)) 0 @words @thrown)
""", """                thrown :@KernelLmx 0
                arena\\letter_ask := 1
                answer :int Exchange\\arena_method_inputs_value_words_thrown\\called(arena asked inputs value (cast: (int) (wait@ != 0ULL)) 0 @words @thrown)
                arena\\letter_ask := 0
"""),
    ("""                by_machine :int Exchange\\arena_method_group_inputs_value_words\\by_row(arena method group inputs value words)
""", """                by_machine :int Exchange\\arena_method_group_inputs_value_words\\by_row(arena method group inputs value words)
                roads :@KernelArena Types\\arena_to_ref_KernelArena\\canonical(arena)
                if: roads != 0 && roads\\letter_roads != 0
                    Exchange\\arena_method_int_to_int\\told(arena method (cast: (int) (by_machine >= 0)))
"""),
    ("""        arena_method_inputs_value_words_thrown:
""", """        # the line of LMX_LETTER_ROADS: the letter asks or replies, the road it took, the method by its own name and its group's
        arena_method_int_to_int:
            arena :@KernelArena
            method :@KernelLmx
            machine :int
            return: int
            told:
                kind :@char "reply"
                if: arena\\letter_ask != 0
                    kind := "ask"
                    arena\\letter_ask := 0
                road :@char "interpreter"
                if: machine != 0
                    road := "machine"
                name :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@byte) method))
                above :@KernelLmx 0
                if: method\\parent != 0
                    above := Names\\arena_address\\lookup(arena (cast: (@byte) method\\parent))
                first :@char ""
                first_length :int 0
                if: above != 0
                    first := (cast: (@char) above\\storage)
                    first_length := (cast: (int) length(above))
                second :@char ""
                second_length :int 0
                if: name != 0
                    second := (cast: (@char) name\\storage)
                    second_length := (cast: (int) length(name))
                c.fprintf(c.stderr "lmx letter: %s %s %.*s/%.*s\\n" kind road first_length first second_length second)
                return: 0
        ---
        arena_method_inputs_value_words_thrown:
"""),
])
mend(sys.argv[1] + "/tools/lmx_dev/acceptance_by_tool_wsl.sh", [
    ("""#        LMX_KEEP=0, the default:""", """#        LMX_LETTER_ROADS=1 (set here): each letter of a case says its road on the error output; the totals and a list by cases stand at the end
#        LMX_KEEP=0, the default:"""),
    ("""{ printf '# prepare: %s\\n' "$PREP_NOTE";""", """# which road the letters took (kernel/exchange.lm2 under LMX_LETTER_ROADS): the case, asked by the interpreter, asked by machine code, replies of both
for f in "$OUT"/*/run.err; do [ -f "$f" ] && awk -v c="$(basename "$(dirname "$f")")" '/^lmx letter: /{k[$3" "$4]++} END{if (length(k)) printf "%s\\t%d\\t%d\\t%d\\n", c, k["ask interpreter"], k["ask machine"], k["reply interpreter"] + k["reply machine"]}' "$f"; done > "$OUT/letter-roads.tsv"
awk -F'\\t' '{i += $2; m += $3; r += $4; n++} END{printf "=== letters: %d cases; asked: %d by the interpreter, %d by machine code; replies: %d (%s)\\n", n, i, m, r, FILENAME}' "$OUT/letter-roads.tsv"
{ printf '# prepare: %s\\n' "$PREP_NOTE";"""),
])
# the variable reaches the programs of the cases
mend(sys.argv[1] + "/tools/lmx_dev/acceptance_by_tool_wsl.sh", [("""chmod +x "$OUT/one.sh"
""", """chmod +x "$OUT/one.sh"
export LMX_LETTER_ROADS=1
""")])
print("ok the roads of the letters are told under LMX_LETTER_ROADS")
