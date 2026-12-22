# show.py DUMPS: each probe source (c*.lmx) with its dump on one line
import io, sys
for b in io.open(sys.argv[1], encoding='utf-8').read().replace('\r\n', '\n').split('\n\n'):
    l = b.strip('\n').split('\n')
    if not l[0]:
        continue
    src = io.open('dev/k3-work/fifth/probe/' + l[0].split('/')[-1], encoding='utf-8').read().strip()
    print('%-24r %s' % (src, ' '.join(x.strip().replace('structure fields=', 'S').replace('body=S', '') for x in l[1:])[:200]))
