# lost.py [SINCE]: shares (`[agent] …`) that took back a change another author had made in the agent's folder: the share gives a file the form it had just before that change. Told only where it still stands so on main
import subprocess,sys,re
g=lambda *a:subprocess.run(['git',*a],capture_output=True,text=True).stdout
since=sys.argv[1] if len(sys.argv)>1 else '2026-12-20 00:00'
hist={}; n=0
raw=g('log','--first-parent','--reverse','--since='+since,'--format=@%H\t%h\t%an\t%ad\t%s','--date=format:%d.%m %H:%M','--raw','--no-abbrev','--no-renames','origin/main','--','dev/k3-work')
for l in raw.split('\n'):
    if l.startswith('@'):
        H,h,an,ad,s=l[1:].split('\t',4); m=re.match(r'\[([\w-]+)\]',s); by=m.group(1) if m and an==m.group(1) else an
    elif l.startswith(':'):
        meta,f=l.split('\t',1); _,_,old,new,_=meta.split(' ')
        last=hist.get(f)
        if last and last['by']!=by and f.startswith('dev/k3-work/%s/'%by) and new==last['old'] and old==last['new']:
            now=g('rev-parse','-q','--verify','origin/main:'+f).strip() or '0'*40
            n+=1
            kind='a removal undone' if last['new']=='0'*40 else 'an added file gone' if last['old']=='0'*40 else 'AN EDIT UNDONE'
            print(kind+(', stands' if now==new else ', repaired'),h[:9],ad,by,'over',last['h'][:9],'of',last['by'],f)
        hist[f]={'old':old,'new':new,'by':by,'h':h}
print(n,'found since',since)
