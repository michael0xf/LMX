# relink.py SITEREPO TIP PROJECTREPO PROJECTCOMMIT MESSAGE: a commit over TIP in which the links of the Bitbucket site to the repository lead to GitLab, and the links to an old commit lead to GitHub. Works on objects and an index of its own: neither the working tree nor the index of SITEREPO is touched. Prints the commit
import subprocess,sys,re,os,tempfile,collections,gzip
site,tip,proj,pc,msg=sys.argv[1:6]
def g(*a,inp=None,env=None): return subprocess.run(['git','-C',site,*a],input=inp,capture_output=True,check=True,env=env).stdout
kinds={}
for l in subprocess.run(['git','-C',proj,'ls-tree','-r','-t','-z',pc],capture_output=True,check=True).stdout.split(b'\0'):
    if l: m,p=l.split(b'\t',1); kinds[p]=m.split(b' ')[1]
B=rb'https://bitbucket\.org/mtkravchenko/lmx'; GL=b'https://gitlab.com/michael0xf/lmx'; n=collections.Counter(); absent=collections.Counter()
from urllib.parse import unquote_to_bytes
def main(m):
    raw=m.group(1); p=unquote_to_bytes(re.split(rb'[#?]',raw)[0]).rstrip(b'/.,;')
    k=kinds.get(p)
    if k is None and p: absent[p]+=1
    n['folder' if k==b'tree' or not p else 'file']+=1
    return GL+(b'/-/tree/main/' if k==b'tree' or not p else b'/-/blob/main/')+raw
def fix(t):
    t,c=re.subn(B+rb'/(blob|tree|src)/([0-9a-f]{40})(?![0-9a-f])',lambda m:b'https://github.com/michael0xf/LMX/'+(b'tree' if m.group(1)==b'tree' else b'blob')+b'/'+m.group(2),t); n['by commit']+=c
    t=re.sub(B+rb'/(?:src|blob|tree)/main/([^"\'<> )\]\\`]*)',main,t)
    t,c=re.subn(B+rb'(?![\w-])',GL,t); n['root and other']+=c
    return t
names=[x for x in subprocess.run(['git','-C',site,'grep','-l','-z','-a','bitbucket.org/mtkravchenko/lmx',tip],capture_output=True).stdout.split(b'\0') if x]
rows=[]
for x in names:
    p=x.split(b':',1)[1]; mode=g('ls-tree',tip,'--',p.decode()).split(b' ')[0]
    t=g('cat-file','blob',tip+':'+p.decode()); u=fix(t)
    if u!=t: rows.append(mode+b' '+g('hash-object','-w','--stdin',inp=u).strip()+b'\t'+p)
ix=tempfile.mktemp(); env=dict(os.environ,GIT_INDEX_FILE=ix)
g('read-tree',tip,env=env); g('update-index','--index-info',inp=b'\n'.join(rows)+b'\n',env=env); tree=g('write-tree',env=env).strip().decode(); os.unlink(ix)
left=subprocess.run(['git','-C',site,'grep','-c','-a','bitbucket.org/mtkravchenko/lmx',tree],capture_output=True).stdout
zipped=[]
for l in g('ls-tree','-r','-z',tree).split(b'\0'):
    if l.endswith(b'.gz'):
        m,p=l.split(b'\t',1)
        if b'bitbucket.org/mtkravchenko/lmx' in gzip.decompress(g('cat-file','blob',m.split(b' ')[2].decode())): zipped.append(p.decode())
print(len(rows),'files changed;',dict(n),'; paths not in the project:',len(absent),[a.decode() for a in list(absent)[:5]],file=sys.stderr)
print('left in files:',left.decode()[:300] or 0,'; left inside .gz:',len(zipped),zipped[:4],file=sys.stderr)
print(g('commit-tree',tree,'-p',tip,'-m',msg).decode().strip())
