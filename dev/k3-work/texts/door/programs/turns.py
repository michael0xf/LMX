# turns.py PROGRAM: speaks with turns.lm2 through a pipe; every line says what is wanted and what came
import subprocess,sys,time,threading,queue
def start(args):
    p=subprocess.Popen([sys.argv[1]]+args,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    q=queue.Queue()
    def rd():
        block=[]
        for l in iter(p.stdout.readline,b''):
            block.append(l.decode()); 
            if block[-1].startswith('end: '): q.put((time.time(),''.join(block))); block=[]
        q.put((time.time(),None))
    threading.Thread(target=rd,daemon=True).start(); return p,q
bad=0
def say(what,ok,got,ms=None):
    global bad
    if not ok: bad+=1
    print('ok ' if ok else 'BAD',what,'' if ms is None else '%.1f ms'%ms,'' if ok else repr(got),flush=True)
def ask(p,q,name,body,want,what,ret='int',wait=8):
    t=time.time(); d=name+':\n'+('    return: %s\n'%ret if ret else '')+'    run:\n'+''.join('        '+l+'\n' for l in body)+'end: '+name+'\n'
    p.stdin.write(d.encode()); p.stdin.flush()
    try: at,got=q.get(timeout=wait)
    except queue.Empty: at,got=time.time(),'NOTHING'
    say(what,got is not None and got.startswith(name+':') and want in got,got,(at-t)*1000); return got
p,q=start(['--door'])
ask(p,q,'first',['return: Counter\\go'],'value :int 1','a look, no line in the program')
ask(p,q,'more',['return: Counter\\go'],'value :int 1','a second look')
post=lambda c:['asked :@ Turns\\worker','post:','    ask:','        asked\\'+c]
ask(p,q,'far',post('state\\of(7)'),'value :int 71','the value of another Thread, by a post with no answer',None)
ask(p,q,'far2',post('state\\of(7)'),'value :int 72','again, and its state is kept',None)
ask(p,q,'nobody',post('state\\none(7)'),'refused','a method that is not there',None)
ask(p,q,'none',['x :int 1'],'none:','a document that gives nothing',None)
ask(p,q,'stops',post('ill\\bad()'),'no catch for','a declared failure with no catch: refused, not run',None)
ask(p,q,'caught',post('ill\\bad()')+['    catch:','        Bad:','            y :int 1'],'the method threw Bad','a failure that the document catches',None)
ask(p,q,'after',post('state\\of(1)'),'value :int 13','the Thread lives on',None)
ask(p,q,'still',['return: Counter\\go'],'value :int 1','the program goes on')
t=''.join('n%d:\n    return: int\n    run:\n        return: %d\nend: n%d\n'%(i,i,i) for i in range(100)); s=time.time(); p.stdin.write(t.encode()); p.stdin.flush()
got=[q.get(timeout=10)[1] for i in range(100)]; say('a hundred at once, in order',all('value :int %d\n'%i in g and g.startswith('n%d:'%i) for i,g in enumerate(got)),got[:2],(time.time()-s)*1000)
ask(p,q,'stop',['Counter\\go := 0','return: Counter\\go'],'value :int 0','the document ends the program')
say('exit 5',p.wait(10)==5,p.returncode)
p,q=start(['--door']); p.stdin.write(b'cut:\n    run:\n        x :int 1\n'); p.stdin.close(); at,got=q.get(timeout=8); say('cut short, refused, the program goes on',got and 'refused' in got and p.poll() is None,got); p.kill()
p,q=start([]); p.stdin.write(b'look:\n    return: int\n    run:\n        return: Counter\\go\nend: look\n'); p.stdin.flush()
try: at,got=q.get(timeout=4)
except queue.Empty: got='NOTHING'
say('without the word there is no door',got=='NOTHING' and p.poll() is None,got); p.kill()
print('bad:',bad); sys.exit(bad!=0)
