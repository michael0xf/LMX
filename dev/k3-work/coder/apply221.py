# `name :@ @X`: the bare `@` writes no TYPE of its own, so the record takes the TYPE of what it names (the author's four conditions, 25 December; one rule with `:@T @X`, opus)
#   python3 -I apply221.py BUILDER.lm2
import sys
p=sys.argv[1]
b=open(p,'rb').read(); nl='\r\n' if b'\r\n' in b else '\n'
s=b.decode('utf-8').replace('\r\n','\n')
def one(old,new):
    global s
    assert s.count(old)==1,(old[:90],s.count(old)); s=s.replace(old,new)
a=s.index('            aimed:\n'); z=s.index('        ---\n',a); g=s[a:z]
def two(old,new):
    global g
    assert g.count(old)==1,(old[:90],g.count(old)); g=g.replace(old,new)
two('''                if: word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0
                    return: 0
''','''                # the bare `@` writes no TYPE of its own: the record takes the TYPE of what it names (LMX_blog/2026-12-25-builder-computes-static-addresses.md)
                bare :int 0
                if: word = 0 && Printer\\arena_place\\field(arena cells + 1U) != Printer\\field\\frame
                    written :@KernelLmx Names\\arena_slot\\lookup(arena cells + 1U)
                    if: written != 0 && Printer\\arena_name_word\\equals(arena written "@") != 0
                        bare := 1
                        marks := 1U
                if: bare = 0 && (word = 0 || marks != 1U || CDoor\\arena_name_to_int\\door(arena word) != 0)
                    return: 0
''')
two('''                told_type :int 0
                named_type :@KernelLmx Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 word @told_type)
''','''                told_type :int 0
                named_type :@KernelLmx 0
                if: bare != 0
                    named_type := reached
                    told_type := 1
                else:
                    named_type := Builder\\arena_level_name_told_to_ref_lmx\\lexical(arena structure at 0 1 word @told_type)
''')
s=s[:a]+g+s[z:]
open(p,'wb').write(s.replace('\n',nl).encode('utf-8')); print('ok')
