#!/bin/sh
# public_check.sh: every repository and every site as a stranger sees them, with no credentials. One line each, `ok` or `LOOK`; the exit is the number of LOOK
t=$(mktemp -d); n=0
one() { n=$((n+1)); f="$t/$n"; shift 0; ( "$@" > "$f" 2>&1 || echo "LOOK $*" > "$f" ) & }
repo() { r=$(GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote "$1" refs/heads/main refs/heads/master 2>/dev/null | head -1 | cut -c1-9); [ -n "$r" ] && echo "ok   repository $1 $r" || echo "LOOK repository $1: a stranger does not read it"; }
page() { c=$(curl -s -L -m 40 -o "$t/b$$.$3" -w '%{http_code} %{url_effective} %{size_download}' "$1"); s=${c%% *}; if [ "$s" = 200 ] && { [ -z "$2" ] || grep -q "$2" "$t/b$$.$3"; }; then echo "ok   site $1 (${c##* } bytes)"; else echo "LOOK site $1: $c"; fi; }
for u in https://github.com/michael0xf/LMX.git https://github.com/michael0xf/LastContact.git https://gitlab.com/michael0xf/lmx.git https://gitlab.com/michael0xf/lastcontact.git https://bitbucket.org/mtkravchenko/mtkravchenko.bitbucket.io.git; do one repo "$u"; done
k=0; for s in https://michael0xf.github.io/LMX https://michael0xf.gitlab.io/lmx https://mtkravchenko.bitbucket.io/lmx; do
    for p in / /html/read.html /html/LMX_semantics.ru.md /html/LMX_semantics.en.md /html/search-index/manifest.json /html/site-search-worker.mjs; do k=$((k+1)); one page "$s$p" "" "$k"; done; done
for s in https://michael0xf.github.io/lastcontact/ https://michael0xf.gitlab.io/lastcontact/; do k=$((k+1)); one page "$s" "" "$k"; done
# the search: the index of a site is the one its own manifest names: the routing and four shards, by their sha256
search() { python3 - "$1" <<'P'
import sys,json,hashlib,gzip,urllib.request as u
b=sys.argv[1]+'/html/search-index/'
g=lambda n: u.urlopen(u.Request(b+n,headers={'User-Agent':'curl/8'}),timeout=40).read()
try:
    m=json.loads(g('manifest.json')); s=m['shards']; bad=[]
    for f in [m['routing']]+[s[i*(len(s)-1)//3] for i in range(4)]:
        d=g(f['path'])
        if hashlib.sha256(d).hexdigest()!=f['sha256']: bad.append(f['path'])
        else: gzip.decompress(d)
    print(('LOOK ' if bad else 'ok  '),'search',sys.argv[1],m['coverage']['documents'],'documents',bad or '')
except Exception as e: print('LOOK search',sys.argv[1],e)
P
}
for s in https://michael0xf.github.io/LMX https://michael0xf.gitlab.io/lmx https://mtkravchenko.bitbucket.io/lmx; do one search "$s"; done
wait; cat "$t"/[0-9]* | sort; l=$(cat "$t"/[0-9]* | grep -c '^LOOK'); rm -rf "$t"; exit "$l"
