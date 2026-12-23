# apply_platform.py FILE: the bytes of the standard input in platform.lm2, for the text door
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(o,n,c=1):
    global t
    assert t.count(o)==c,(t.count(o),o[:70]); t=t.replace(o,n)
r('        include: "<unistd.h>"\n','        include: "<unistd.h>"\n        include: "<errno.h>"\n',2)
word="""                # what stands at the standard input, up to count bytes: how many came, 0 where the input is over, -1 where it failed. It waits till there is something. Not by the stream `stdin`: a lane that waits in
                # it holds its lock, and the end of the program in another lane would wait for that lock
                bytes_count_to_longlong:
                    bytes :@
                    count :size_t
                    return: longlong
                    input:
"""
r("""                ms:
                    ms :uint
                    return: int
                    returned:
                        return: int
                        yield:
                            c.Sleep(0U)
""",word+"""                        came :c.DWORD 0
                        # a pipe whose writer is gone is the end of the input
                        if: c.ReadFile(c.GetStdHandle(c.STD_INPUT_HANDLE) bytes (cast: (c.DWORD) count) @came c.NULL) = 0
                            if: c.GetLastError() = c.ERROR_BROKEN_PIPE
                                return: 0LL
                            return: -1LL
                        return: (cast: (longlong) came)
                    ---
                ms:
                    ms :uint
                    return: int
                    returned:
                        return: int
                        yield:
                            c.Sleep(0U)
""")
r("""                ms:
                    ms :uint
                    return: int
                    returned:
                        return: int
                        yield:
                            return: c.sched_yield()
""",word+"""                        while: 1
                            came :longlong (cast: (longlong) c.read(0 bytes count))
                            if: came >= 0LL || c.errno != c.EINTR
                                return: came
                        return: -1LL
                    ---
                ms:
                    ms :uint
                    return: int
                    returned:
                        return: int
                        yield:
                            return: c.sched_yield()
""")
open(p,'w',encoding='utf-8').write(t)
