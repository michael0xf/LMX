#ifndef NC_SHARE_POSIX_H
#define NC_SHARE_POSIX_H
#include <sys/types.h>
#include <sys/stat.h>
#include <dirent.h>
#include <unistd.h>
#include <errno.h>
#include <fcntl.h>

typedef struct { int fd; } NcsDir;
typedef struct {
    int parent,fd;
    char name[48];
    uint64_t keep;
    NcsMark interrupted;
} NcsTemp;
static void ncs_close(NcsDir *d) { close(d->fd); }
static int ncs_enter(NcsDir *d,const char *name) {
    int fd=openat(d->fd,name,O_RDONLY|O_CLOEXEC|O_DIRECTORY|O_NOFOLLOW);
    if (fd<0) return 0;
    close(d->fd); d->fd=fd;
    return 1;
}
static int ncs_root(NcsDir *d,const char *root) {
    if (*root!='/' || strlen(root)>NCS_PATH) return 0;
    d->fd=open("/",O_RDONLY|O_CLOEXEC|O_DIRECTORY);
    if (d->fd<0) return 0;
    ++root;
    while (*root) {
        char part[256];
        size_t n=strcspn(root,"/");
        if (!n || n>=sizeof part) break;
        memcpy(part,root,n); part[n]=0;
        if (!strcmp(part,".") || !strcmp(part,"..") || !ncs_enter(d,part)) break;
        root+=n+(root[n]=='/');
    }
    if (!*root) return 1;
    ncs_close(d);
    return 0;
}
static int ncs_mark(const struct stat *st,NcsMark *m) {
    int dir=S_ISDIR(st->st_mode);
    if (!dir && (!S_ISREG(st->st_mode) || st->st_nlink!=1 ||
                 st->st_size<0 || st->st_size>NCS_MAX)) return -1;
#ifdef __APPLE__
    struct timespec mt=st->st_mtimespec, ct=st->st_ctimespec;
#else
    struct timespec mt=st->st_mtim, ct=st->st_ctim;
#endif
    *m=(NcsMark){st->st_dev,st->st_ino,st->st_size,mt.tv_sec,mt.tv_nsec,ct.tv_sec,ct.tv_nsec,dir};
    return 1;
}
static int ncs_stat(NcsDir *d,const char *leaf,NcsMark *m) {
    struct stat st;
    if (fstatat(d->fd,leaf,&st,AT_SYMLINK_NOFOLLOW)) return errno==ENOENT?0:-1;
    return ncs_mark(&st,m);
}
static int ncs_opened(int fd,NcsMark *m) {
    struct stat st;
    return !fstat(fd,&st) && ncs_mark(&st,m)==1;
}
static int ncs_scan(NcsDir *d,NcsList *page) {
    int fd=fcntl(d->fd,F_DUPFD_CLOEXEC,0);
    if (fd<0) return 0;
    DIR *dir=fdopendir(fd);
    if (!dir) { close(fd); return 0; }
    int ok=1;
    for (;;) {
        errno=0;
        struct dirent *e=readdir(dir);
        if (!e) { ok=!errno; break; }
        NcsMark m;
        if (!ncs_name(e->d_name) || ncs_stat(d,e->d_name,&m)!=1) continue;
        int ret=ncs_entry(page,e->d_name,&m);
        if (ret<=0) { ok=ret==0; break; }
    }
    closedir(dir);
    return ok;
}
static int ncs_load(NcsDir *d,const char *leaf,const NcsMark *expected,long long offset,
                    unsigned char *bytes,size_t n) {
    int fd=openat(d->fd,leaf,O_RDONLY|O_NOFOLLOW|O_CLOEXEC|O_NONBLOCK);
    if (fd<0) return 0;
    NcsMark m;
    int ok=ncs_opened(fd,&m) && !memcmp(&m,expected,sizeof m);
    size_t done=0;
    while (ok && done<n) {
        ssize_t r=pread(fd,bytes+done,n-done,(off_t)(offset+done));
        if (r<0 && errno==EINTR) continue;
        if (r<=0) { ok=0; break; }
        done+=(size_t)r;
    }
    ok=ok && ncs_opened(fd,&m) && !memcmp(&m,expected,sizeof m);
    close(fd);
    return ok;
}
static int ncs_mkdir(NcsDir *d,const char *name) {
    return !mkdirat(d->fd,name,0700);
}
static int ncs_delete(NcsDir *d,const char *name,const NcsMark *m) {
    return !unlinkat(d->fd,name,m->directory?AT_REMOVEDIR:0);
}
static int ncs_move(NcsDir *src,const char *from,NcsDir *dst,const char *to) {
#ifdef __APPLE__
    return !renameatx_np(src->fd,from,dst->fd,to,RENAME_EXCL);
#else
    return !renameat2(src->fd,from,dst->fd,to,RENAME_NOREPLACE);
#endif
}
/* Only a complete staging name from the owner journal is valid. Never
 * discover or discard a transfer by scanning the directory for prefixes. */
static int ncs_temp_name(const char *name) {
    return name && !strncmp(name,".lmx-part-",10) && strlen(name)==42 &&
           strspn(name+10,"0123456789abcdef")==32;
}
static void ncs_temp_close(NcsTemp *t) {
    if (t->fd>=0) close(t->fd);
    if (t->parent>=0) close(t->parent);
    t->fd=t->parent=-1;
}
static int ncs_stage(NcsTemp *t,NcsDir *d,const char *name) {
    t->fd=t->parent=-1;
    t->keep=t->interrupted.size=0;
    if (!ncs_temp_name(name)) return 0;
    t->parent=fcntl(d->fd,F_DUPFD_CLOEXEC,0);
    if (t->parent<0) return 0;
    memmove(t->name,name,43);
    t->fd=openat(t->parent,t->name,O_RDWR|O_NOFOLLOW|O_CLOEXEC|O_CREAT|O_EXCL,0600);
    if (t->fd>=0) return 1;
    ncs_temp_close(t);
    return 0;
}
static int ncs_part(NcsTemp *t,const unsigned char *bytes,size_t n,long long offset) {
    NcsMark m;
    if (!ncs_opened(t->fd,&m) || m.size!=(uint64_t)offset) return 0;
    size_t done=0;
    while (done<n) {
        ssize_t w=pwrite(t->fd,bytes+done,n-done,(off_t)(offset+done));
        if (w<0 && errno==EINTR) continue;
        if (w<=0) return 0;
        done+=(size_t)w;
    }
    return 1;
}
static int ncs_temp_mark(NcsTemp *t,NcsMark *m) {
    NcsDir d={t->parent};
    NcsMark named;
    return ncs_opened(t->fd,m) && !m->directory && ncs_stat(&d,t->name,&named)==1 &&
           !memcmp(m,&named,sizeof named);
}
static int ncs_current(NcsTemp *t) {
    NcsMark m;
    return ncs_temp_mark(t,&m);
}
static int ncs_temp_sync(NcsTemp *t) {
    return !fsync(t->fd) && !fsync(t->parent) && ncs_current(t);
}
/* Recovery reopens an existing file only. Check the directory entry before
 * openat and the descriptor and directory entry together afterwards. */
static int ncs_reopen(NcsTemp *t,NcsDir *d,const char *name,const NcsMark *expected,
                      size_t slack) {
    NcsMark m,now;
    struct stat st;
    t->fd=t->parent=-1;
    if (!ncs_temp_name(name) || !expected || expected->directory ||
        ncs_stat(d,name,&m)!=1 || m.directory || !m.inode || !ncs_same(&m,expected) ||
        m.size<expected->size || m.size-expected->size>slack) return 0;
    t->parent=fcntl(d->fd,F_DUPFD_CLOEXEC,0);
    if (t->parent<0) return 0;
    memmove(t->name,name,43);
    t->fd=openat(t->parent,t->name,O_RDWR|O_NOFOLLOW|O_CLOEXEC|O_NONBLOCK);
    if (t->fd<0 || fstat(t->fd,&st) || st.st_uid!=geteuid() || (st.st_mode&077) ||
        !ncs_temp_mark(t,&now) || memcmp(&now,&m,sizeof m)) {
        ncs_temp_close(t);
        return 0;
    }
    t->keep=expected->size;
    t->interrupted=m;
    return 1;
}
static int ncs_resume(NcsTemp *t,NcsDir *d,const char *name,const NcsMark *expected) {
    return ncs_reopen(t,d,name,expected,0);
}
static int ncs_resume_tail(NcsTemp *t,NcsDir *d,const char *name,const NcsMark *expected) {
    return ncs_reopen(t,d,name,expected,NCS_CHUNK);
}
static int ncs_temp_tail(NcsTemp *t,unsigned char *buf,size_t n,long long offset) {
    NcsMark m,now;
    if (offset<0 || n>NCS_CHUNK || !ncs_temp_mark(t,&m) ||
        (uint64_t)offset+n>m.size) return 0;
    size_t done=0;
    while (done<n) {
        ssize_t r=pread(t->fd,buf+done,n-done,(off_t)(offset+done));
        if (r<0 && errno==EINTR) continue;
        if (r<=0) return 0;
        done+=(size_t)r;
    }
    return ncs_temp_mark(t,&now) && !memcmp(&m,&now,sizeof m);
}
/* Only trim the one incomplete write seen when reopening this file. */
static int ncs_temp_truncate(NcsTemp *t,long long n) {
    NcsMark m;
    if (n<0 || (uint64_t)n!=t->keep || t->interrupted.size<=t->keep ||
        !ncs_temp_mark(t,&m) || memcmp(&m,&t->interrupted,sizeof m) ||
        ftruncate(t->fd,(off_t)n)) return 0;
    t->interrupted.size=0;
    return ncs_temp_sync(t);
}
static int ncs_published(NcsDir *d,const char *leaf,const NcsMark *expected,NcsMark *actual) {
    NcsMark m;
    if (!leaf || !ncs_name(leaf) || !expected || expected->directory ||
        ncs_stat(d,leaf,&m)!=1 || m.directory || !m.inode || !ncs_same(&m,expected) ||
        m.size!=expected->size) return 0;
    if (actual) *actual=m;
    return 1;
}
static void ncs_drop(NcsTemp *t) {
    if (ncs_current(t)) unlinkat(t->parent,t->name,0);
    ncs_temp_close(t);
}
static int ncs_publish(NcsTemp *t,NcsDir *d,const char *name,int replace) {
    NcsDir parent={t->parent};
    NcsMark a,b;
    if (fsync(t->fd) || !ncs_opened(t->parent,&a) || !ncs_opened(d->fd,&b) ||
        !ncs_same(&a,&b) || !ncs_current(t)) return 0;
    int ok=replace?!renameat(parent.fd,t->name,d->fd,name):ncs_move(&parent,t->name,d,name);
    if (ok) ncs_temp_close(t);
    return ok;
}
#endif
