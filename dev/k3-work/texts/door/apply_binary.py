# apply_binary.py FOLDER: the answers of the door are the same bytes on Windows (platform.lm2, door.lm2)
import sys,os
d=sys.argv[1]
def rd(n): return open(os.path.join(d,n),encoding='utf-8').read()
def wr(n,t): open(os.path.join(d,n),'w',encoding='utf-8').write(t)
t=rd('platform.lm2'); o='        include: "<direct.h>"\n'; assert t.count(o)==1
t=t.replace(o,o+'        include: "<io.h>"\n        include: "<fcntl.h>"\n')
mark='                # what stands at the standard input, up to count bytes:'; assert t.count(mark)==2
i=t.index(mark); j=t.index(mark,i+10)
win='''                # the standard output takes bytes as they are: in the text mode of the C library a line would end in CR LF here and in LF elsewhere. 0, or 1 where it cannot
                output_to_int:
                    return: int
                    binary:
                        c.fflush(c.stdout)
                        if: c._setmode(c._fileno(c.stdout) c._O_BINARY) = -1
                            return: 1
                        return: 0
                    ---
'''
other='''                # the standard output takes bytes as they are: it has no other mode here
                output_to_int:
                    return: int
                    binary:
                        return: 0
                    ---
'''
t=t[:i]+win+t[i:j]+other+t[j:]; wr('platform.lm2',t)
t=rd('door.lm2'); o='                arena\\door := input\n' if '                arena\\door := input\n' in t else '            arena\\door := input\n'
o="                arena\\door := input\n"; assert t.count(o)==1
t=t.replace(o,o+"                # an agent reads one text on every platform\n                Platform\\output_to_int\\binary()\n"); wr('door.lm2',t); print('laid')
