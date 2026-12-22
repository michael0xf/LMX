import io,re,sys
ref=sys.argv[1]
RECS={69,84,85,86,87,88,93,104,124,426,427,428,437,445,446,449}
def transform(n,tree):
    lines=tree.decode().split('\n')
    i=0
    while i<len(lines):
        ind=len(lines[i])-len(lines[i].lstrip(' '))
        if lines[i].strip()=='atom "%"' and i+1<len(lines) and lines[i+1].lstrip().startswith('frame head="') and len(lines[i+1])-len(lines[i+1].lstrip(' '))==ind:
            lines[i+1]=lines[i+1].replace('frame head="','frame head="#',1)
            del lines[i]
            j=i-1
            while j>=0 and not (len(lines[j])-len(lines[j].lstrip(' '))<ind and 'fields=' in lines[j]):
                j-=1
            if j<0:
                raise SystemExit('no parent in %d'%n)
            lines[j]=re.sub(r'fields=(\d+)',lambda k:'fields=%d'%(int(k.group(1))-1),lines[j])
            continue
        i+=1
    text='\n'.join(lines)
    text=re.sub(r'REFUSED 33 1:(\d+)',lambda k:'REFUSED 33 1:%d'%(int(k.group(1))-1),text)
    if n in (426,427,428):
        text=text.replace('MIX at 9 ','MIX at 6 ').replace('MIX at 24 ','MIX at 21 ')
    return text.encode()
data=io.open(ref,'rb').read()
out=b'';at=0;moved=[]
while at<len(data):
    end=data.index(b'\n',at);head=data[at:end].split()
    number,p,t=int(head[1]),int(head[2]),int(head[3]);s=end+1
    path=data[s:s+p];tree=data[s+p:s+p+t]
    if number in RECS:
        new=transform(number,tree)
        if new!=tree: moved.append(number)
        tree=new;head[3]=str(len(tree)).encode()
    out+=b' '.join(head)+b'\n'+path+tree
    at=s+p+t
io.open(ref,'wb').write(out)
print('moved',moved)
