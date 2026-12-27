# A STAND-IN for coder's `filled`, only to run the road of by_row before it is on main: it fills a call with no inputs of a group with
# no DATA fields, and says "not so" (1) for every other, which goes the interpreter's road. Usage: python3 -I stub_filled.py KERNELFOLDER
import pathlib, sys
p = pathlib.Path(sys.argv[1]) / 'calls.lm2'
t = p.read_text(encoding='utf-8')
old = '        arena_formals_count_actuals_codes_to_int:\n'
assert t.count(old) == 1
t = t.replace(old, '''        arena_group_actuals_places_words_to_int:
            arena :@KernelArena
            @KernelLmx: group actuals
            places :@@
            words :@@char
            return: int
            filled:
                if: actuals != 0 && length(actuals) != 0U
                    return: 1
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    if: Printer\\arena_place\\field(arena cells + at) != Printer\\field\\frame
                        return: 1
                    at := at + 1U
                places[0] := 0
                return: 0
        ---
''' + old)
p.write_text(t, encoding='utf-8')
