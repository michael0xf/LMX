# lexer_record.py PATH...: the two hashes of tests/lexer-reference.txt by a model of the rules of its ten answers written from the grammar's words, not by the program; the rule of a word before
# this change and the new one («a dot of a word may be followed by an exact name, which ends the word»). For small texts of ASCII with no marks
import sys
SIGN='=:.\\?+-*/%!<>&|^~'; NOWORD=' \t\r\n,;()[]{}#`"\''
def word(c): return c.isalnum() or c=='_' or (c not in SIGN and c not in NOWORD and c!='\0')
def start(c): return word(c) and not c.isdigit()
def brk(t,n,i): return 0 if i>=n else (2 if t[i:i+2]=='\r\n' and i+1<n else 1) if t[i] in '\r\n' else 0
def multi(t,n,i):
    if i+2>=n or t[i] not in '"\'': return 0
    r=0
    while i+r<n and t[i+r]==t[i]: r+=1
    return r if r>=3 else 0
def quoted(t,n,i):
    if i>=n or t[i] not in '"\'': return i
    k=i+1
    while k<n:
        if t[k]=='\\' and k+1<n: k+=1+(brk(t,n,k+1) or 1); continue
        if t[k]==t[i]: return k+1
        if t[k] in '\r\n': return i+1
        k+=1
    return i+1
def prefixed(t,n,i): return int(i+1<n and t[i]=='L' and t[i+1] in '"\'')
def number(t,n,i):
    if not (i<n and (t[i].isdigit() or (t[i]=='.' and i+1<n and t[i+1].isdigit()))): return 0,i
    k=i+1
    while k<n and (word(t[k]) or (t[k]=='.' and (k+1>=n or t[k+1]!='(')) or (t[k] in '+-' and t[k-1] in 'eEpP')): k+=1
    return 1,k
def registry(t,n,i):
    if i>=n: return i
    if i+1>=n: return i+1
    a,b=t[i],t[i+1]
    if a==b and a in '<>*' and i+2<n and t[i+2]=='=': return i+3
    if (b=='=' and a in ':!<>+-*/%&|^') or (a==b and a in '&|+-<>:*') or a+b in('->','[]'): return i+2
    if a+b=='.:' and (i+2>=n or t[i+2] not in ':='): return i+2
    return i+1
def pquote(t,n,i):
    if not prefixed(t,n,i): return i
    e=quoted(t,n,i+1); return e if e>i+2 else i+1
def piece(t,n,i,exact):
    if i>=n: return i
    if prefixed(t,n,i): return pquote(t,n,i)
    if start(t[i]):
        k=i+1
        while k<n:
            if exact and t[k]=='.' and k+1<n and t[k+1]=='`':
                e=k+2
                while e<n and t[e]!='`': e+=1     # (no doubled backquote in these texts)
                if e<n: return e+1
            if word(t[k]) or (t[k]=='.' and (k+1>=n or t[k+1]=='.' or (t[k+1]!='(' and t[k+1] not in SIGN))): k+=1; continue
            break
        return k
    if number(t,n,i)[0]: return number(t,n,i)[1]
    if t[i]=="'" and not multi(t,n,i): return quoted(t,n,i)
    return registry(t,n,i)
def fnv(values):
    h=2166136261
    for v in values: h=((h^(v&0xffffffff))*16777619)&0xffffffff
    return '%08x'%h
def answers(t,exact):
    n=len(t)
    for i,c in enumerate(t):
        yield (c in ' \t')+2*(c in '\r\n')+4*(c in ' \t\r\n')+8*(c in ',;')+16*(c in ' \t\r\n,;()#')+32*c.isdigit()+64*start(c)+128*word(c)+256*(c in '0123456789abcdefABCDEF')
        for m in [min(i+x,n) for x in range(4)]+[n]:
            yield from (brk(t,m,i),multi(t,m,i),quoted(t,m,i),quoted(t,m,i) if i<m and t[i]=="'" else i,pquote(t,m,i),prefixed(t,m,i),*number(t,m,i),registry(t,m,i),piece(t,m,i,exact))
def tokens(t,exact):
    i=0; r=[]
    while i<len(t):
        e=piece(t,len(t),i,exact); r.append(t[i:e]); i=e
    return r
for p in sys.argv[1:]:
    b=open(p,'rb').read(); t=b.decode('ascii'); a,z=list(answers(t,0)),list(answers(t,1))
    print(p.split('/')[-1],'source',fnv(b)); print('   before',fnv(a),tokens(t,0)); print('   now   ',fnv(z),tokens(t,1))
    print('   answers that changed:',[(k//51,'answer %d of its 51'%(k%51),x,y) for k,(x,y) in enumerate(zip(a,z)) if x!=y])
