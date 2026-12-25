# apply.py KERNELFOLDER: a finished number written with a suffix, `9LL`, keeps the TYPE of its suffix. fold.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'fold.lm2'); t=open(p,encoding='utf-8').read()
o='''                    if: family = Types\\arena_to_ref_lmx\\written_decimal(arena)
                        value\\type := 0
                    if: family = Types\\arena_to_ref_lmx\\quoted(arena)
'''; assert t.count(o)==1
t=t.replace(o,'''                    # one that was written with a suffix, `9LL`, and stands finished in its place bears the suffix in its name: it is of its TYPE
                    if: family = Types\\arena_to_ref_lmx\\written_decimal(arena) && (Names\\arena_address\\lookup(arena (cast: (@) held)) = 0 || Static\\arena_record_to_int\\open(arena held) != 0)
                        value\\type := 0
                    if: family = Types\\arena_to_ref_lmx\\quoted(arena)
'''); open(p,'w',encoding='utf-8').write(t); print('fold.lm2 1')
