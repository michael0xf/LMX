"""Adapt the common terminal headers in a private build directory for FAT."""
from pathlib import Path
import re, sys
src, dest = map(Path,sys.argv[1:])
dest.mkdir(exist_ok=True, parents=True)
for header in src.glob("port_*.h"):
    if header.name in ("port_db_demo.h","port_apps.h","port_tasks.h","port_sessions.h","port_operations.h","port_linux.h","port_data.h","port_api.h","port_roots_posix.h"):
        continue
    s=header.read_text()
    s=re.sub(r'st_([mc])tim\.tv_sec',r'st_\1time',s)
    s=re.sub(r'(?:\w+\.)?\w+(?:->|\.)st_[mc]tim\.tv_nsec', '0L',s)
    if header.name=="port_eval.h":
        s=s.replace('#include <fenv.h>', '''#include <float.h>
#define FE_DIVBYZERO SW_ZERODIVIDE
#define feclearexcept(mask) ((void)_clear87())
#define fetestexcept(mask) (_status87() & (mask))''')
        s=s.replace('calculator-right.vars','calc-r.var').replace('calculator-left.vars','calc-l.var')
    if header.name=="port_links.h":
        s=s.replace('!strncmp(base,path,n)','!strncasecmp(base,path,n)')
        s=s.replace('n<212','n<8').replace('folder+n,sizeof folder-n," (%d)",i', 'folder+(n<5?n:5),4,"%03d",i')
        s=s.replace('"group-%.230s",folder','"%.8s.grp",folder')
        s=s.replace('".imported"','"imported"').replace('n>5 && !strcmp(name+n-5,".link")','n>4 && !strcasecmp(name+n-4,".lnk")')
        s=s.replace('"%016llx.lmx",hash','"%08lx.lmx",(unsigned long)hash')
        s=s.replace("size_t n=nc_link_label(file,label);",'''size_t n=0;
    const char *base=!strcmp(kind,"desktop")?label:id;
    for(;*base && n<8;base++) {
        unsigned char ch=(unsigned char)*base;
        if (isalnum(ch) && ch<128) file[n++]=toupper(ch);
    }
    if(!n && !strcmp(kind,"desktop")) { memcpy(file,"APP",3); n=3; }
    file[n]=0;''')
        s=s.replace('strcpy(file+n,".link");','strcpy(file+n,".lnk");').replace('snprintf(file+n,sizeof file-n," (%d).link",i);','snprintf(file+(n<5?n:5),8,"%03d.lnk",i);')
    if header.name=="port_item.h":
        s=s.replace('#include <pwd.h>','').replace('#include <grp.h>','')
        s=re.sub(r'        struct passwd user,.*?gr->gr_name : gid\);','        /* FAT has no user or group names. */',s,flags=re.S)
    if header.name=="port_state.h":
        s=s.replace('lastState.lmx','state.lmx').replace('.lastState-%lu-%d.tmp','s%04lx%03x.tmp')
    if header.name=="port_rename.h":
        s=s.replace('.lmx-rename.pending','RENAME.LOG')
        s=s.replace('strncmp(r->temp,".lmx-part-",10)', 'strncmp(r->temp,"LP",2) || strlen(r->temp)!=12 || strspn(r->temp+2,nm_digits)!=6 || strcmp(r->temp+8,".tmp")')
    if header.name=="port_local.h":
        # Only a collision-resistant temporary *name* is required. All
        # writers reserve it with O_EXCL or a no-clobber DOS rename.
        start=s.index('static int nm_name(')
        end=s.index('static int nm_identity(',start)
        s=s[:start]+'''static int nm_name(char out[48]) {
    static unsigned long next;
    snprintf(out,48,"LP%06lx.tmp",++next & 0xffffffUL);
    return 1;
}
static int nm_directory(const char *path) {
    if (!path || *path!='/') return -1;
    return open(path,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
}
'''+s[end:]
    s=s.replace('ssh.sqlite3','SSH.DB')
    if s!=header.read_text() or header.name in ('port_machine.h','port_machine_io.h','port_roots.h','port_batch.h'):
        (dest/header.name).write_text(s)
