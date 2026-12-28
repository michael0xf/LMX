#ifndef NC_RENAME_H
#define NC_RENAME_H

#include "port_local.h"
#include <stdint.h>
#ifndef _WIN32
#include <strings.h>
#include <signal.h>
#if defined(__linux__) && !defined(__TINYC__)
#include <sys/ioctl.h>
#include <linux/fs.h>
#endif
#endif

/* Binding to the local filesystem, its name comparisons and the durable
 * undo receipt. L2 owns the plan and the order of every forward/reverse
 * transition. The descriptor for a source directory lives for one call. */
typedef struct {
    uint64_t volume, folder, dev, ino, size, mtime, mns, ctime, cns;
} NcRnVersion;

typedef struct {
    NcRnVersion file;
    int status, other, stage, fold;
    const char *dir, *src, *dst;
    char *names;
    char temp[48];
} NcRnRow;
typedef struct {
    NcRnRow *rows;
    NcRnRow **keys;
    int count, parent, log;
    char detail[10400];
} NcRnIO;

static const char nc_rn_leaf[]=".lmx-rename.pending";

static NcRnIO *nc_rn_new(int n) {
    if(n<0||n>1000000) return NULL;
    NcRnIO *s=calloc(1,sizeof *s);
    if(!s) return NULL;
    s->parent=s->log=-1;
    if(n && !(s->rows=calloc((size_t)n,sizeof *s->rows))) { free(s); return NULL; }
    s->count=n;
    return s;
}
static NcRnRow *nc_rn_at(NcRnIO *s,int i) {
    return s && i>=0 && i<s->count ? s->rows+i : NULL;
}
static void nc_rn_release(NcRnIO *s) {
    if(!s) return;
    if(s->log>=0) close(s->log);
    if(s->parent>=0) close(s->parent);
    for(int i=0;i<s->count;i++) free(s->rows[i].names);
    free(s->rows); free(s->keys); free(s);
}
static int nc_rn_home(void) {
#ifdef _WIN32
    char path[8192];
    const char *home=getenv("USERPROFILE");
    if(!home || !*home || home[1]!=':' || strlen(home)>sizeof path-2) return -1;
    path[0]='/'; strcpy(path+1,home);
    for(char *p=path;*p;p++) if(*p=='\\') *p='/';
    return nm_directory(path);
#else
    return nm_directory(getenv("HOME"));
#endif
}
static int nc_rn_pending(void) {
    int dir=nc_rn_home();
    if(dir<0) return 0;
    CmdFsStat st;
    int ok=!fstatat(dir,nc_rn_leaf,&st,AT_SYMLINK_NOFOLLOW);
    close(dir);
    return ok;
}
static int nc_rn_valid(const char *name) {
    if(!name || !*name || !strcmp(name,".") || !strcmp(name,"..") ||
       strchr(name,'/') || strchr(name,'\\') || strlen(name)>1023) return 0;
#ifdef _WIN32
    WCHAR w[256];
    size_t n=strlen(name);
    if(name[n-1]==' ' || name[n-1]=='.' || strpbrk(name,"<>\":|?*")) return 0;
    if(nc_wide_leaf(w,name)!=0) return 0;
    for(size_t i=0;w[i];i++) if(w[i]<32) return 0;
    w[wcscspn(w,L".")]=0;
    if(!_wcsicmp(w,L"CON") || !_wcsicmp(w,L"NUL") ||
       !_wcsicmp(w,L"AUX") || !_wcsicmp(w,L"PRN")) return 0;
    if(wcslen(w)==4 && w[3]>='1' && w[3]<='9' &&
       (!_wcsnicmp(w,L"COM",3) || !_wcsnicmp(w,L"LPT",3))) return 0;
    return 1;
#else
    return 1;
#endif
}
static int nc_rn_dir(NcRnRow *r,const char *path,int capture) {
    CmdFsStat st;
    int dir=nm_directory(path);
    if(dir<0) return -1;
    if(!fstat(dir,&st)) {
        if(capture) {
            r->file.volume=st.st_dev;
            r->file.folder=st.st_ino;
        }
#ifdef _WIN32
            r->fold=1;
#elif defined(__APPLE__) && defined(_PC_CASE_SENSITIVE)
            r->fold=fpathconf(dir,_PC_CASE_SENSITIVE)==0;
#elif defined(FS_IOC_GETFLAGS) && defined(FS_CASEFOLD_FL)
            unsigned long flags=0;
            r->fold=!ioctl(dir,FS_IOC_GETFLAGS,&flags) && (flags&FS_CASEFOLD_FL);
#endif
        if(r->file.volume==(uint64_t)st.st_dev && r->file.folder==(uint64_t)st.st_ino)
            return dir;
    }
    close(dir);
    return -1;
}
static int nc_rn_stat(int dir,const char *name,NcRnVersion *v,int capture,int after) {
    CmdFsStat st;
    if(fstatat(dir,name,&st,AT_SYMLINK_NOFOLLOW) || !S_ISREG(st.st_mode)) return 0;
    if(capture) {
        v->dev=st.st_dev;
        v->ino=st.st_ino;
        v->size=st.st_size;
        v->mtime=st.st_mtim.tv_sec;
        v->mns=st.st_mtim.tv_nsec;
    }
    if(v->dev!=(uint64_t)st.st_dev || v->ino!=(uint64_t)st.st_ino ||
       v->size!=(uint64_t)st.st_size || v->mtime!=(uint64_t)st.st_mtim.tv_sec ||
       v->mns!=(uint64_t)st.st_mtim.tv_nsec) return 0;
    if(after || capture) {
        v->ctime=st.st_ctim.tv_sec;
        v->cns=st.st_ctim.tv_nsec;
    }
    return v->ctime==(uint64_t)st.st_ctim.tv_sec && v->cns==(uint64_t)st.st_ctim.tv_nsec;
}
static int nc_rn_source(NcRnRow *r,const char *dir,const char *src,const char *dst,int capture) {
    if(!nc_rn_valid(src) || strlen(dir)>=8192) return 0;
    if(!capture && !strcmp(dst,nc_rn_leaf)) {
        int home=nc_rn_home();
        CmdFsStat st;
        int reserved=home>=0 && !fstat(home,&st) &&
            r->file.volume==(uint64_t)st.st_dev && r->file.folder==(uint64_t)st.st_ino;
        if(home>=0) close(home);
        if(reserved) return -1;
    }
    int fd=nc_rn_dir(r,dir,capture);
    if(fd<0) return 0;
    int ok=nc_rn_stat(fd,src,&r->file,capture,0);
    if(ok) {
        r->src=src; r->dir=dir; r->dst=dst;
        if(!capture && !nc_rn_valid(dst)) ok=-1;
#ifndef _WIN32
        long max=fpathconf(fd,_PC_NAME_MAX);
        if(!capture && max>0 && strlen(dst)>(size_t)max) ok=-1;
#endif
    }
    close(fd);
    return ok;
}

/* Preflight must include filtered-out rows. Sort auxiliary references
 * rather than rearranging the document or comparing every pair. */
static int nc_rn_same_dir(NcRnRow *a,NcRnRow *b) {
    return a->file.volume==b->file.volume && a->file.folder==b->file.folder;
}
static int nc_rn_cmp(NcRnRow *a,const char *x,NcRnRow *b,const char *y) {
    if(a->file.volume!=b->file.volume) return a->file.volume<b->file.volume?-1:1;
    if(a->file.folder!=b->file.folder) return a->file.folder<b->file.folder?-1:1;
#ifdef _WIN32
    WCHAR left[256],right[256];
    if(!nc_wide_leaf(left,x)&&!nc_wide_leaf(right,y)) {
        int rc=CompareStringOrdinal(left,-1,right,-1,TRUE);
        if(rc) return rc-CSTR_EQUAL;
    }
    return strcmp(x,y);
#else
    return a->fold?strcasecmp(x,y):strcmp(x,y);
#endif
}
static int nc_rn_src_cmp(const void *a,const void *b) {
    NcRnRow *l=*(NcRnRow *const *)a,*r=*(NcRnRow *const *)b;
    return nc_rn_cmp(l,l->src,r,r->src);
}
static int nc_rn_dst_cmp(const void *a,const void *b) {
    NcRnRow *l=*(NcRnRow *const *)a,*r=*(NcRnRow *const *)b;
    return nc_rn_cmp(l,l->dst,r,r->dst);
}
static int nc_rn_sort(NcRnIO *s,int by_dest) {
    if(!s->keys) s->keys=malloc((size_t)s->count*sizeof *s->keys);
    if(!s->keys) return -1;
    int n=0;
    for(int i=0;i<s->count;i++)
        if(s->rows[i].status>=0 && s->rows[i].status<=2) s->keys[n++]=s->rows+i;
    qsort(s->keys,(size_t)n,sizeof *s->keys,by_dest?nc_rn_dst_cmp:nc_rn_src_cmp);
    return n;
}
static int nc_rn_key(NcRnIO *s,int i) { return (int)(s->keys[i]-s->rows); }
static int nc_rn_same(NcRnIO *s,int i) {
    return nc_rn_dst_cmp(s->keys+i-1,s->keys+i)==0;
}
/* -1 absent, -2 occupied outside the enabled set, otherwise physical id. */
static int nc_rn_target(NcRnIO *s,NcRnRow *r,int n) {
    int dir=nc_rn_dir(r,r->dir,0);
    if(dir<0) return -2;
    CmdFsStat st;
    int rc=fstatat(dir,r->dst,&st,AT_SYMLINK_NOFOLLOW),e=errno;
    close(dir);
    if(rc) return e==ENOENT?-1:-2;
    int lo=0,hi=n;
    while(lo<hi) {
        int i=(lo+hi)/2;
        NcRnRow *item=s->keys[i];
        int cmp=nc_rn_cmp(r,r->dst,item,item->src);
        if(cmp>0) lo=i+1;
        else if(cmp<0) hi=i;
        else return item->file.dev==(uint64_t)st.st_dev && item->file.ino==(uint64_t)st.st_ino ?
                    (int)(item-s->rows):-2;
    }
    return -2;
}

/* A journal begins as an unpublished file. No source may be moved until
 * the complete name map is durable and has been published exclusively. */
static int nc_rn_sync(int fd) {
#ifdef _WIN32
    (void)fd;
    return 1;
#else
    return !fsync(fd);
#endif
}
static int nc_rn_put(int fd,const void *p,unsigned n) {
    return write(fd,p,n)==(int)n;
}
static int nc_rn_get(int fd,void *p,unsigned n) {
    return read(fd,p,n)==(int)n;
}
static int nc_rn_save_row(int fd,NcRnRow *r) {
    if(r->status!=1 && r->status!=2) return 1;
    int dir=nc_rn_dir(r,r->dir,0);
    if(dir<0) return 0;
    CmdFsStat st;
    int ok=nm_name(r->temp) && fstatat(dir,r->temp,&st,AT_SYMLINK_NOFOLLOW)<0 && errno==ENOENT;
#ifndef _WIN32
    /* With NOREPLACE, self-rename must not replace an existing name. */
    if(ok && nc_rename_exclusive(dir,r->src,dir,r->src)<0 && errno!=EEXIST) ok=0;
#endif
    close(dir);
    if(!ok) return 0;
    uint32_t sizes[3]={(uint32_t)strlen(r->dir)+1,(uint32_t)strlen(r->src)+1,(uint32_t)strlen(r->dst)+1};
    unsigned size=sizes[0]+sizes[1]+sizes[2];
    char *names=malloc(size);
    if(!names) return 0;
    memcpy(names,r->dir,sizes[0]);
    memcpy(names+sizes[0],r->src,sizes[1]);
    memcpy(names+sizes[0]+sizes[1],r->dst,sizes[2]);
    free(r->names);
    r->names=names;
    r->dir=names;
    r->src=names+sizes[0];
    r->dst=r->src+sizes[1];
    r->stage=0;
    return nc_rn_put(fd,&r->file,sizeof r->file) && nc_rn_put(fd,r->temp,sizeof r->temp) &&
           nc_rn_put(fd,sizes,sizeof sizes) && nc_rn_put(fd,names,size);
}
static uint32_t nc_rn_pid(void) {
#ifdef _WIN32
    return (uint32_t)GetCurrentProcessId();
#else
    return (uint32_t)getpid();
#endif
}
static int nc_rn_alive(uint32_t pid) {
    if(!pid || pid==nc_rn_pid()) return 0;
#ifdef _WIN32
    HANDLE proc=OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION,FALSE,pid);
    if(!proc) return GetLastError()!=ERROR_INVALID_PARAMETER;
    DWORD code=0;
    int alive=!GetExitCodeProcess(proc,&code) || code==STILL_ACTIVE;
    CloseHandle(proc);
    return alive;
#else
    return pid<=2147483647 && (!kill((pid_t)pid,0) || errno!=ESRCH);
#endif
}
static int nc_rn_start(NcRnIO *s,int n) {
    char part[48];
    s->detail[0]=0;
    s->parent=nc_rn_home();
    if(s->parent<0 || !nm_name(part)) return 0;
    s->log=openat(s->parent,part,O_CREAT|O_EXCL|O_WRONLY|O_CLOEXEC|O_NOFOLLOW,0600);
    if(s->log<0) return 0;
    uint32_t header[3]={0x314d4e52U,(uint32_t)n,nc_rn_pid()};
    int ok=nc_rn_put(s->log,header,sizeof header);
    for(int i=0;i<s->count && ok;i++) ok=nc_rn_save_row(s->log,s->rows+i);
    if(ok && !fsync(s->log) && nm_named(s->parent,part,s->log) &&
       !nc_rename_exclusive(s->parent,part,s->parent,nc_rn_leaf))
        return nc_rn_sync(s->parent);
    if(nm_named(s->parent,part,s->log)) unlinkat(s->parent,part,0);
    return 0;
}
static void nc_rn_detach(NcRnIO *s) {
    if(s->log>=0) close(s->log);
    if(s->parent>=0) close(s->parent);
    s->log=s->parent=-1;
}
static int nc_rn_remove(NcRnIO *s) {
    int ok=nm_named(s->parent,nc_rn_leaf,s->log) && !unlinkat(s->parent,nc_rn_leaf,0);
    if(ok) nc_rn_sync(s->parent);
    nc_rn_detach(s);
    return ok;
}
static int nc_rn_step(NcRnIO *s,NcRnRow *r,int to) {
    const char *names[]={r->src,r->temp,r->dst};
    const char *a=names[r->stage],*b=names[to];
    int fd=nc_rn_dir(r,r->dir,0);
    int moved=fd>=0 && nm_named(s->parent,nc_rn_leaf,s->log) && nc_rn_stat(fd,a,&r->file,0,0) &&
              !nc_rename_exclusive(fd,a,fd,b);
    int ok=0;
    if(moved) {
        r->stage=to;
        uint32_t mark[2]={(uint32_t)(r-s->rows),(uint32_t)to};
        ok=nc_rn_stat(fd,b,&r->file,0,1) && nc_rn_sync(fd) &&
           nc_rn_put(s->log,mark,sizeof mark) && !fsync(s->log);
    }
    if(fd>=0) close(fd);
    if(!ok)
        snprintf(s->detail,sizeof s->detail,"%s/%s -> %s",r->dir,a,b);
    return ok;
}


/* The committed map is the source of truth after a crash. A crash can
 * leave one more rename on disk than there are appended receipt marks.
 * Locate the same object under exactly one of the three known names. */
#ifndef _WIN32
#include <dirent.h>
#endif
static int nc_rn_exact(int fd,const char *name) {
    int copy=fcntl(fd,F_DUPFD_CLOEXEC,0);
    if(copy<0) return 0;
    DIR *dir=fdopendir(copy);
    if(!dir) { close(copy); return 0; }
    struct dirent *e;
    int found=0;
    while((e=readdir(dir))!=NULL)
        if(!strcmp(e->d_name,name)) { found=1; break; }
    closedir(dir);
    return found;
}
static int nc_rn_load_row(int fd,NcRnRow *r) {
    uint32_t size[3];
    if(!nc_rn_get(fd,&r->file,sizeof r->file) || !nc_rn_get(fd,r->temp,sizeof r->temp) ||
       !nc_rn_get(fd,size,sizeof size) || !size[0] || size[0]>8192 ||
       !size[1] || size[1]>1024 || !size[2] || size[2]>1024 ||
       !memchr(r->temp,0,sizeof r->temp) || strncmp(r->temp,".lmx-part-",10) ||
       !nc_rn_valid(r->temp)) return 0;
    unsigned n=size[0]+size[1]+size[2];
    r->names=malloc(n);
    if(!r->names || !nc_rn_get(fd,r->names,n)) return 0;
    r->dir=r->names;
    r->src=r->names+size[0];
    r->dst=r->src+size[1];
    if(memchr(r->dir,0,size[0])!=r->src-1 || memchr(r->src,0,size[1])!=r->dst-1 ||
       memchr(r->dst,0,size[2])!=r->names+n-1 || !nc_rn_valid(r->src) ||
       !nc_rn_valid(r->dst) || !strcmp(r->src,r->dst)) return 0;
    r->status=1;
    return 1;
}
static int nc_rn_locate(NcRnRow *r) {
    int fd=nc_rn_dir(r,r->dir,0);
    if(fd<0) return 0;
    const char *names[]={r->src,r->temp,r->dst};
    int hits=0;
    for(int i=0;i<3;i++) {
        if(nc_rn_stat(fd,names[i],&r->file,0,1)) {
            r->stage=i;
            ++hits;
        }
    }
    close(fd);
    if(hits==2 && !nc_rn_cmp(r,r->src,r,r->dst)) {
        fd=nc_rn_dir(r,r->dir,0);
        if(fd<0) return 0;
        int orig=nc_rn_exact(fd,r->src);
        close(fd);
        fd=nc_rn_dir(r,r->dir,0);
        if(fd<0) return 0;
        int end=nc_rn_exact(fd,r->dst);
        close(fd);
        if(orig+end!=1) return 0;
        r->stage=end?2:0;
        return 1;
    }
    return hits==1;
}
static NcRnIO *nc_rn_load(void) {
    int home=nc_rn_home();
    if(home<0) return NULL;
    int fd=openat(home,nc_rn_leaf,O_RDONLY|O_NOFOLLOW|O_CLOEXEC|O_NONBLOCK);
    CmdFsStat st;
    uint32_t head[3];
    int ok=fd>=0 && !fstat(fd,&st) && S_ISREG(st.st_mode);
#ifndef _WIN32
    if(ok && (st.st_uid!=geteuid() || (st.st_mode&0077) || st.st_nlink!=1)) ok=0;
#endif
    if(!ok || !nc_rn_get(fd,head,sizeof head) || head[0]!=0x314d4e52U ||
       nc_rn_alive(head[2]) || head[1]==0 || head[1]>1000000 || (uint64_t)st.st_size<(uint64_t)head[1]*132) {
        if(fd>=0) close(fd);
        close(home);
        return NULL;
    }
    NcRnIO *s=nc_rn_new((int)head[1]);
    if(!s) {close(fd);close(home);return NULL;}
    s->parent=home;
    for(int i=0;i<s->count && ok;i++) ok=nc_rn_load_row(fd,s->rows+i);
    if(ok) {
        s->log=openat(home,nc_rn_leaf,O_WRONLY|O_CLOEXEC|O_NOFOLLOW|O_NONBLOCK);
        ok=s->log>=0 && nm_named(home,nc_rn_leaf,fd) && nm_named(home,nc_rn_leaf,s->log) &&
           lseek(s->log,0,SEEK_END)>=0;
    }
    close(fd);
    if(!ok) { nc_rn_release(s); return NULL; }
    return s;
}
static char *nc_rn_detail(NcRnIO *s) { return s?s->detail:NULL; }
static void nc_rn_lost(NcRnIO *s,NcRnRow *r) {
    snprintf(s->detail,sizeof s->detail,"%s/%s · %s · %s",r->dir,r->src,r->temp,r->dst);
}
#endif
