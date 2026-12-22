import sys,os
b,k=sys.argv[1:]; tot=0; odd=[]
for f in sorted(os.listdir(k)):
    B=open(os.path.join(b,f),encoding="utf-8",newline="").read().replace("\r","").split("\n"); N=open(os.path.join(k,f),encoding="utf-8",newline="").read().replace("\r","").split("\n")
    n=sum(l=="immutable:" for l in N); M=[l for l in N if l!="immutable:"]; i=j=0
    while i<len(B) and j<len(M):
        if B[i] and M[j]=="    "+B[i]: i+=1;j+=1;tot+=1;continue
        if M[j]==B[i]:
            if B[i].startswith(" "): odd.append((f,i+1,B[i][:90]))
            i+=1;j+=1;continue
        if B[i].strip()=="": odd.append((f,i+1,"<blank dropped>")); i+=1; continue
        odd.append((f,i+1,"?? "+B[i][:60]+" => "+M[j][:60])); break
    if n!=1: odd.append((f,0,"%d marks"%n))
print("shifted",tot,"; to look at",len(odd))
for o in odd[:40]: print(o)
