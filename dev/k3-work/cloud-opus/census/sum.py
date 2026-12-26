# sum.py OUTDIR : a census in one table, from the out folder of the acceptance driver: the outcomes, then the refused forms by how many programs each holds up
import glob,os,re,sys,collections
o=sys.argv[1]; out=collections.Counter(); per=collections.defaultdict(list); forms=collections.defaultdict(set); first=collections.Counter(); slow=[]
for f in sorted(glob.glob(o+'/*/result.tsv')):
    d=os.path.dirname(f); n=os.path.basename(d); r=open(f).read().rstrip('\n').split('\t')[1]
    def rd(x):
        try: return open(d+'/'+x,errors='replace').read()
        except OSError: return ''
    run=rd('run.out'); err=rd('run.err')
    if r=='PASS': k='right'
    elif 'exit 124' in r: k='over the limit'
    elif 'SLJIT-OTHER' in run: k='WRONG'
    elif 'SLJIT-REFUSED' in run: k='refused by sys.translate'
    elif 'SLJIT-NOCODE' in run: k='refused by the emitter'
    else: k='other: '+r[:90]
    out[k]+=1; per[k].append(n[2:])
    if k=='refused by the emitter':
        for l in set(re.findall(r'a form is not written yet: (.*) in \S+',err)):
            l=re.sub(r'(l_\w+?)_[0-9a-f]{16}',r'\1',l)
            g=re.match(r'(a [^;]*?(?:TYPE|owner|row|pointer|literal|number|power|C|prototype of|input|places|levels|scope|unit|TYPEs|value))\b',l)
            forms[g.group(1) if g else l].add(n[2:])
    if k=='refused by sys.translate':
        w=re.search(r'SLJIT-REFUSED (.*)',run); forms['T: '+w.group(1)[:130]].add(n[2:])
for k,v in out.most_common(): print('%4d %s'%(v,k), '' if k=='right' else ' '.join(per[k]) if k!='refused by the emitter' and k!='refused by sys.translate' else '')
print()
for k,v in sorted(forms.items(),key=lambda x:-len(x[1])): print('%4d %-90s %s'%(len(v),k,' '.join(sorted(v)[:6])))
