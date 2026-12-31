#ifndef NC_STATE_PORT_H
#define NC_STATE_PORT_H
#include <port_links.h>
/* Session input is a regular local file. No command interpreter, directory
   changes, or name lookups outside its parent during reads or replacement. */
#define NC_STATE_NAME "lastState.lmx"
#define NC_STATE_LIMIT (1024*1024)
/* Reserve a named root row. Other .lmx documents pass through unchanged. */
static int nc_state_marker(const char *s) {
    const char title[]="\"LMX Commander\"";
    for (; s; s=strchr(s,'\n')) {
        if (*s=='\n') ++s;
        if (!strncmp(s,"workspace:",10)) {
            const char *p=s+10;
            p+=strspn(p," \t");
            if (!strncmp(p,title,sizeof title-1)) return 1;
        }
    }
    return 0;
}
static char *nc_state_read(const char *folder,const char *name) {
    char path[8192];
    if (folder) {
        const char *suffix=name?strrchr(name,'.'):NULL;
        if (!suffix || strcasecmp(suffix,".lmx") || strchr(name,'/')) return NULL;
    } else name=NC_STATE_NAME;
    int dir=folder?open(folder,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC):nc_profile_open(path,0);
    if (dir<0) return NULL;
    int fd=openat(dir,name,O_RDONLY|O_NOFOLLOW|O_NONBLOCK|O_CLOEXEC);
    close(dir);
    if (fd<0) return NULL;
    CmdFsStat st;
    char *s=NULL;
    if (!fstat(fd,&st) && S_ISREG(st.st_mode) && st.st_size>0) {
        int n=st.st_size>NC_STATE_LIMIT?NC_STATE_LIMIT:(int)st.st_size;
        s=malloc(n+1);
        if (s) {
            int pos=0;
            while (pos<n) {
                int count=(int)read(fd,s+pos,n-pos);
                if (count<0 && errno==EINTR) continue;
                if (count<=0) break;
                pos+=count;
            }
            s[pos]=0;
            if (!nc_state_marker(s)) { free(s); s=NULL; }
            /* A reserved but invalid document is still not a program. */
            else if (pos!=st.st_size || memchr(s,0,pos)) s[0]=0;
        }
    }
    close(fd);
    return s;
}
static int nc_state_write(const void *bytes,size_t n) {
    char path[8192],tmp[96];
    if (!n || n>NC_STATE_LIMIT || getenv("LMX_LEFT") || getenv("LMX_RIGHT")) return 0;
    int dir=nc_profile_open(path,1);
    if (dir<0) return 0;
    int fd=-1,ok=0;
    for (int i=0;i<32;i++) {
        snprintf(tmp,sizeof tmp,".lastState-%lu-%d.tmp",(unsigned long)getpid(),i);
        fd=openat(dir,tmp,O_CREAT|O_EXCL|O_WRONLY|O_CLOEXEC|O_NOFOLLOW,0600);
        if (fd>=0 || errno!=EEXIST) break;
    }
    if (fd>=0) {
        ok=write(fd,bytes,(unsigned)n)==(int)n && fsync(fd)==0;
        if (close(fd)<0) ok=0;
        if (ok) ok=renameat(dir,tmp,dir,NC_STATE_NAME)==0;
        if (!ok) unlinkat(dir,tmp,0);
    }
    close(dir);
    return ok;
}
/* Recognise the two old automatic Android panels, including profiles
 * other than user 0. Never match a folder named Download further down. */
static int nc_state_legacy_pair(const char *left,const char *right) {
#if defined(__ANDROID__) || defined(NC_SDL_TEST)
#ifndef __ANDROID__
    if (!getenv("LMX_SDL_ANDROID_STATE")) return 0;
#endif
    const char prefix[]="/storage/emulated/";
    const char *leaf;
    if (!strncmp(left,prefix,sizeof prefix-1)) {
        const char *id=left+sizeof prefix-1;
        leaf=id+strspn(id,"0123456789");
        if (leaf==id || *leaf!='/') return 0;
        ++leaf;
    } else if (!strncmp(left,"/sdcard/",8)) {
        leaf=left+8;
    } else return 0;
    char path[8192];
    return (!strcmp(leaf,"Download") || !strcmp(leaf,"Downloads")) &&
           nc_link_path(path) && !strcmp(right,path);
#else
    (void)left;
    (void)right;
    return 0;
#endif
}
static int nc_state_number(const char *s) {
    char *end;
    long i=strtol(s,&end,10);
    if (!*s || *end || i<0 || i>100000000) return 0;
    return (int)i;
}
static int nc_state_suffix(const char *s,int suffix) {
    size_t n=strlen(s);
    return suffix>=0 && (size_t)suffix<=n && ((unsigned char)s[n-suffix]&0xc0)!=0x80;
}
static int nc_state_calc_line(const char *s) {
    size_t lines=1;
    for (size_t i=0;s[i];i++)
        if (i>=65535 || (s[i]=='\n' && ++lines>4096)) return 0;
    return 1;
}
#endif
