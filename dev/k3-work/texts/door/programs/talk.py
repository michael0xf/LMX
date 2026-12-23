import subprocess,time,threading,sys
p=subprocess.Popen(['./lmx'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
got=[]
def rd():
    for l in p.stdout: got.append((time.time(),l))
threading.Thread(target=rd,daemon=True).start()
def ask(text,wait=2.0):
    n=len(got); t=time.time(); p.stdin.write(text); p.stdin.flush()
    name=None
    while time.time()-t<wait:
        if any(l.startswith('end: ') for _,l in got[n:]): break
        time.sleep(0.0005)
    ls=got[n:]; print(''.join(l for _,l in ls).rstrip(), '   <- %.1f ms'%((ls[-1][0]-t)*1000) if ls else '   <- NO ANSWER',flush=True)
time.sleep(1.2)
look="look:\n    return: int\n    run:\n        return: Counter\\n\nend: look\n"
ask(look); time.sleep(0.3); ask(look)
ask("change:\n    return: int\n    run:\n        Counter\\n := 5\n        return: Counter\\n\nend: change\n"); ask(look)
ask("\n# a comment\n\nstray words\n")
ask("bad:\n    return: int\n    run:\n        Counter\\n := (7\nend: bad\n")
ask("nested:\n    inner:\n        a :int 1\n    end: inner\n    return: int\n    run:\n        return: 12\nend: nested\n")
ask("stop:\n    return: int\n    run:\n        Counter\\n := -5\n        return: 0\nend: stop\n")
print('exit',p.wait(10)); time.sleep(0.2); print(''.join(l for _,l in got[-1:]).rstrip())
