# stress.py TURNS: documents whose handlers run long after them, with hundreds of documents between, so that what the collector of the root's arena gave back is written over. Every handler must still say its own word
import subprocess,sys,threading,collections,time
p=subprocess.Popen([sys.argv[1],'Door.answered()'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
got=collections.defaultdict(list); other=[]
def rd():
    block=[]
    for l in iter(p.stdout.readline,b''):
        l=l.decode(errors='replace'); block.append(l)
        if l.startswith('end: '): got[l[5:].strip()].append(''.join(block)); block=[]
    other.extend(block)
threading.Thread(target=rd,daemon=True).start()
def send(t): p.stdin.write(t.encode()); p.stdin.flush()
N=30
for i in range(N):
    send(f'''w{i}:
    run:
        asked :@ Turns\\worker
        post:
            ask:
                asked\\slow\\of(20000)
            answer:
                Door.tell
            timeout:
                ms:
                    time :int {40+i}
            unanswered:
                time :int
                Door.tell("late {i} of {N}, a text of its own")
end: w{i}
''')
for i in range(N):
    send(f'''u{i}:
    run:
        asked :@ Turns\\worker
        post:
            ask:
                asked\\state\\none{i}(7)
            undelivered:
                Door.tell("not gone {i}")
end: u{i}
''')
    send(f'''c{i}:
    run:
        asked :@ Turns\\worker
        post:
            ask:
                asked\\ill\\bad()
            catch:
                Bad:
                    Door.tell("caught {i}")
end: c{i}
''')
for i in range(400): send(f'l{i}:\n    return: int\n    run:\n        a :[]char "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx{i}"\n        b :int {i}\n        return: b + 1\nend: l{i}\n')
end=time.time()+90
want=lambda: all(len(got[f'w{i}'])>=2 for i in range(N)) and all(any('not gone' in x for x in got[f'u{i}']) for i in range(N)) and all(any('caught' in x for x in got[f'c{i}']) for i in range(N)) and len(got['l399'])>0
while time.time()<end and p.poll() is None and not want(): time.sleep(0.05)
bad=0
for i in range(N):
    for name,word in ((f'w{i}',f'late {i} of {N}, a text of its own'),(f'u{i}',f'not gone {i}'),(f'c{i}',f'caught {i}')):
        if not any(f'"{word}"' in x for x in got[name]):
            bad+=1
            if bad<6: print('BAD',name,repr(got[name])[:200])
    if not any('value :int 20000' in x for x in got[f'w{i}']): bad+=1; print('BAD no value',i) if bad<8 else None
for i in range(400):
    if f'value :int {i+1}\n' not in ''.join(got[f'l{i}']): bad+=1; print('BAD l',i,repr(got[f'l{i}'])[:120]) if bad<10 else None
print('bad:',bad,'exit:',p.poll(),'took %.1f s'%(time.time()-end+90),'other:',''.join(other)[-300:]); p.kill(); sys.exit(bad!=0)
