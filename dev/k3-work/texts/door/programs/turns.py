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
bad=0; DOOR='Door.answered()'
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
p,q=start([DOOR])
ask(p,q,'first',['return: Counter\\go'],'value :int 1','a look, no line in the program')
ask(p,q,'more',['return: Counter\\go'],'value :int 1','a second look')
post=lambda c:['asked :@ Turns\\worker','post:','    ask:','        asked\\'+c,'    answer:','        Door.tell']
ask(p,q,'far',post('state\\of(7)'),'value :int 71','the value of another Thread, by a post whose answer is Door.tell',None)
ask(p,q,'far2',post('state\\of(7)'),'value :int 72','again, and its state is kept',None)
ask(p,q,'nobody',post('state\\none(7)'),'refused','a method that is not there',None)
ask(p,q,'none',['x :int 1'],'none:','a document that gives nothing',None)
ask(p,q,'stops',post('ill\\bad()'),'no catch for','a declared failure with no catch: refused, not run',None)
ask(p,q,'caught',post('ill\\bad()')+['    catch:','        Bad:','            y :int 1'],'the method threw Bad','a failure that the document catches',None)
ask(p,q,'mute',['asked :@ Turns\\worker','post:','    ask:','        asked\\state\\of(0)'],'mute: \nend: mute','an ask with no answer: the document is over',None)
try: got=q.get(timeout=1)[1]
except queue.Empty: got='NOTHING'
say('  and nothing is written for it',got=='NOTHING',got)
ask(p,q,'own',post('ill\\bad()')+['    catch:','        Bad:','            Door.tell("I have caught it")'],'I have caught it','`catch:` of the document tells the agent',None)
ask(p,q,'lost',post('state\\none(7)')+['    undelivered:','        Door.tell("it did not go")'],'it did not go','`undelivered:` tells the agent',None)
ask(p,q,'tell',['Door.tell(Counter\\go + 4)'],'value :int 5','a document that tells a number itself',None)
ask(p,q,'frac',['Door.tell(0.1)'],'value(0.1)','a fraction as it was written',None)
ask(p,q,'text',['Door.tell("abc")'],'"abc"','a text',None)
ask(p,q,'after',post('state\\of(1)'),'value :int 14','the Thread lives on, and the ask with no answer was run',None)
ask(p,q,'late',post('slow\\of(60000)')+['    timeout:','        ms:','            time :int 20','    unanswered:','        time :int','        Door.tell("no answer yet")'],'no answer yet','`unanswered:` tells the agent',None)
got=q.get(timeout=20)[1]; say('  and the late value comes after it',got.startswith('late:') and 'value :int 60000' in got,got)
ask(p,q,'still',['return: Counter\\go'],'value :int 1','the program goes on')
t=''.join('n%d:\n    return: int\n    run:\n        return: %d\nend: n%d\n'%(i,i,i) for i in range(100)); s=time.time(); p.stdin.write(t.encode()); p.stdin.flush()
got=[q.get(timeout=10)[1] for i in range(100)]; say('a hundred at once, in order',all('value :int %d\n'%i in g and g.startswith('n%d:'%i) for i,g in enumerate(got)),got[:2],(time.time()-s)*1000)
ask(p,q,'stop',['Counter\\go := 0','return: Counter\\go'],'value :int 0','the document ends the program')
say('exit 5',p.wait(10)==5,p.returncode)
p,q=start([DOOR]); p.stdin.write(b'cut:\n    run:\n        x :int 1\n'); p.stdin.close(); at,got=q.get(timeout=8); say('cut short, refused, the program goes on',got and 'refused' in got and p.poll() is None,got); p.kill()
p,q=start([]); p.stdin.write(b'look:\n    return: int\n    run:\n        return: Counter\\go\nend: look\n'); p.stdin.flush()
try: at,got=q.get(timeout=4)
except queue.Empty: got='NOTHING'
say('without the word there is no door',got=='NOTHING' and p.poll() is None,got); p.kill()
p,q=start(['--door']); p.stdin.write(b'look:\n    return: int\n    run:\n        return: Counter\\go\nend: look\n'); p.stdin.flush()
try: at,got=q.get(timeout=4)
except queue.Empty: got='NOTHING'
say('--door is a word of the program, no door',got=='NOTHING' and p.poll() is None,got); p.kill()
look=b'look:\n    return: int\n    run:\n        return: Give\\n\nend: look\n'
if len(sys.argv)>3:
    for prog,want,what in ((sys.argv[2],'the program has ended','one long turn: the document is refused, not run'),(sys.argv[3],'value :int 8','the same with the line of the door at its end: answered')):
        sys.argv[1]=prog; p,q=start([DOOR]); p.stdin.write(look); p.stdin.flush(); at,got=q.get(timeout=20); say(what,got and got.startswith('look:') and want in got,got); say('  exit 8',p.wait(10)==8,p.returncode)
print('bad:',bad); sys.exit(bad!=0)
