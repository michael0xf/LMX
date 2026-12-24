# profile.py SAMPLE...: of a `sample` of the counting program: the share of each method with all it calls, inside of the interpreter's run
import re,sys,collections
for p in sys.argv[1:]:
    t=open(p,errors='replace').read(); i=t.index('Call graph:'); j=t.index('Total number in stack',i); st=[]; incl=collections.Counter(); own=collections.Counter(); whole=0
    for l in t[i:j].split('\n')[1:]:
        m=re.match(r'^([ +!:|]*)(\d+) (\S+)',l)
        if not m: continue
        d=len(m.group(1)); n=int(m.group(2)); f=re.sub(r'_[0-9a-f]{16}$','',m.group(3))
        while st and st[-1][0]>=d: st.pop()
        up=[x[1] for x in st]
        if any('AcceptanceRun_case' in x for x in up+[f]):
            if 'AcceptanceRun_case' in f and not any('AcceptanceRun_case' in x for x in up): whole+=n
            if f not in up: incl[f]+=n
            own[f]+=n
            if st: own[st[-1][1]]-=n
        st.append((d,f))
    print('==',p.split('/')[-1],whole)
    print('  with all it calls:',', '.join('%s %d%%'%(re.sub('^l_','',a),100*b//max(whole,1)) for a,b in incl.most_common(60) if b*100<whole*93 and b*100>=whole*6))
    print('  itself:',', '.join('%s %d%%'%(re.sub('^l_','',a),100*b//max(whole,1)) for a,b in own.most_common(9)))
