# edges.py PROGRAM: the text door by hard inputs; the program is counts.lm2 made
import subprocess,sys,time
def run(data,parts=None):
    p=subprocess.Popen([sys.argv[1]],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    for d in (parts or [data]): p.stdin.write(d); p.stdin.flush(); time.sleep(0.02 if parts else 0)
    p.stdin.close(); o=p.stdout.read(); p.wait(); return o.decode(),p.returncode
stop=b"stop:\n    return: int\n    run:\n        Counter\\n := -5\n        return: 0\nend: stop\n"; bye="stop:\n    value :int 0\nend: stop\nthe program ends at -5\n"
one=lambda n,v:("%s:\n    return: int\n    run:\n        return: %d\nend: %s\n"%(n,v,n)).encode(); ans=lambda n,v:"%s:\n    value :int %d\nend: %s\n"%(n,v,n)
rows=[
 ("a line of 100000 bytes",one("long",1).replace(b"    run:\n",b"    # "+b"x"*100000+b"\n    run:\n")+stop,None,ans("long",1)+bye),
 ("CR LF",(one("crlf",2)+stop).replace(b"\n",b"\r\n"),None,ans("crlf",2)+bye),
 ("the last line has no end",one("a",3)+stop[:-1],None,ans("a",3)+bye),
 ("byte by byte",None,[bytes([b]) for b in one("slow",4)]+[stop],ans("slow",4)+bye),
 ("two hundred at once",b"".join(one("d%d"%i,i) for i in range(200))+stop,None,"".join(ans("d%d"%i,i) for i in range(200))+bye),
 ("a NUL inside",b"nul:\n    # \0\n    return: int\nend: nul\n"+stop,None,None),
]
bad=0
for n,d,ps,due in rows:
    o,c=run(d,ps); ok=c==0 and (due is None or o==due); bad+=not ok; print("PASS" if ok else "FAIL",n,"" if ok and due else repr(o[:200]),c)
sys.exit(bad)
