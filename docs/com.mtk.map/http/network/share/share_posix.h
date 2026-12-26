#ifndef NC_SHARE_POSIX_H
#define NC_SHARE_POSIX_H
#include <sys/types.h>
#include <sys/stat.h>
#include <dirent.h>
#include <unistd.h>
#include <errno.h>
#include <fcntl.h>

typedef struct { int fd; } NcsDir;
typedef struct { int parent,fd; char name[48]; } NcsTemp;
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
static int ncs_stage(NcsTemp *t,NcsDir *d,const char *name) {
    t->parent=fcntl(d->fd,F_DUPFD_CLOEXEC,0);
    if (t->parent<0) return 0;
    strcpy(t->name,name);
    t->fd=openat(t->parent,t->name,O_RDWR|O_NOFOLLOW|O_CLOEXEC|O_CREAT|O_EXCL,0600);
    if (t->fd>=0) return 1;
    close(t->parent);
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
static int ncs_current(NcsTemp *t) {
    NcsDir d={t->parent};
    NcsMark a,b;
    return ncs_opened(t->fd,&a) && ncs_stat(&d,t->name,&b)==1 && ncs_same(&a,&b);
}
static void ncs_drop(NcsTemp *t) {
    if (ncs_current(t)) unlinkat(t->parent,t->name,0);
    close(t->fd); close(t->parent);
}
static int ncs_publish(NcsTemp *t,NcsDir *d,const char *name,int replace) {
    NcsDir parent={t->parent};
    NcsMark a,b;
    if (fsync(t->fd) || !ncs_opened(t->parent,&a) || !ncs_opened(d->fd,&b) ||
        !ncs_same(&a,&b) || !ncs_current(t)) return 0;
    int ok=replace?!renameat(parent.fd,t->name,d->fd,name):ncs_move(&parent,t->name,d,name);
    if (ok) { close(t->fd); close(t->parent); }
    return ok;
}
#endif
