#ifndef LMX_POSIX_VAULT_H
#define LMX_POSIX_VAULT_H
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/file.h>
#include <unistd.h>
#include <arpa/inet.h>
#include <port_operations.h>

static int mv_lock(const char *path,int slot,int fresh) {
    (void)slot; (void)fresh;
    if (!path) return -1;
    int fd=open(path,O_DIRECTORY|O_CLOEXEC|O_RDONLY|O_NOFOLLOW);
    if (fd<0) return -1;
    struct stat st;
    if (!fstat(fd,&st) && st.st_uid==geteuid() && (st.st_mode&07777)==0700 &&
        !flock(fd,LOCK_EX|LOCK_NB)) return fd;
    close(fd);
    return -1;
}
static int mv_open(int dir,const char *name,int create,int length) {
    int flags=O_NONBLOCK|O_CLOEXEC|O_NOFOLLOW;
    if (create) flags|=O_CREAT|O_EXCL;
    if (create || length<0) flags|=O_RDWR|O_APPEND;
    int fd=openat(dir,name,flags,0600);
    if (fd<0) return -1;
    struct stat st;
    if (!fstat(fd,&st) && S_ISREG(st.st_mode) && st.st_uid==geteuid() &&
        (st.st_mode&07777)==0600 && st.st_nlink==1 &&
        (length<0 || st.st_size==length)) return fd;
    close(fd);
    return -1;
}
static int mv_named(int dir,int fd,const char *name) {
    struct stat opened,named;
    return !fstat(fd,&opened) && !fstatat(dir,name,&named,AT_SYMLINK_NOFOLLOW) &&
           opened.st_dev==named.st_dev && opened.st_ino==named.st_ino && opened.st_nlink==1;
}
static int mv_absent(int dir,const char *name) {
    struct stat st;
    return fstatat(dir,name,&st,AT_SYMLINK_NOFOLLOW)<0 && errno==ENOENT;
}
static int mv_discard(int dir,const char *name) {
    return !unlinkat(dir,name,0) || errno==ENOENT;
}
static int mv_publish(int dir) {
    return !renameat(dir,"vault.next",dir,"vault.head");
}
static int mv_sync(int fd) {
#ifdef __APPLE__
    return fcntl(fd,F_FULLFSYNC);
#else
    return fsync(fd);
#endif
}
static int mv_read(int fd,void *p,int n) {
    ssize_t r;
    do r=read(fd,p,n); while (r<0 && errno==EINTR);
    return (int)r;
}
#define mv_out_of_space (errno == ENOSPC || errno == EDQUOT)
static int mv_write(int fd,const void *p,int n) {
    ssize_t r;
    do r=write(fd,p,n); while (r<0 && errno==EINTR);
    return (int)r;
}
#define mv_length strnlen
#define mv_seek lseek
#define mv_truncate ftruncate
#define mv_sync_dir fsync
#define mv_close close
#define mv_wrapped 0
#define mv_key_store(dir,data) 0
#define mv_key_load(dir,data) 0
#endif
