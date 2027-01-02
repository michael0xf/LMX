#ifndef NC_WASI_POSIX_PORT
#define NC_WASI_POSIX_PORT
#include <setjmp.h>
#include <sys/wait.h>
#include <sys/ioctl.h>
#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>
#include <dirent.h>
#include <pwd.h>
#include <grp.h>
#include <stdarg.h>
#include <time.h>

/* Only the spawn patterns used by Commander reach this adapter. The guest
 * prepares the child file actions and environment in the calling thread.
 * The actual child is created by the host at exec, never by cloning Node. */
#define NC_IMPORT(name) __attribute__((import_module("lmx_posix"),import_name(#name)))
NC_IMPORT(utc_offset) int nc_utc_offset(time_t);
NC_IMPORT(sys) int nc_sys(int,int,int,int,int);
NC_IMPORT(start) int nc_start(const char*, char *const*,char *const*,const char*,int*,int,unsigned);
NC_IMPORT(metadata) int nc_meta(int,const char*,int,uint64_t*);
NC_IMPORT(workdir) int nc_cwd(char*,size_t);
NC_IMPORT(account) int nc_account(unsigned,int,char*,size_t);
int nc_posix_begin(void);
extern jmp_buf nc_return_to_parent;
extern int nc_spawn_pid;
void nc_spawn_exit(int) __attribute__((noreturn));
int nc_posix_dup2(int,int);
int nc_posix_setsid(void);
int nc_posix_chdir(const char *);
int nc_posix_close(int);
int nc_posix_fcntl(int,int,...);
int nc_posix_stat(int,const char*,struct stat*,int);
int nc_posix_ioctl(int,unsigned long,void*);
int nc_posix_poll(struct pollfd*,nfds_t,int);
int nc_posix_rename(int,const char*,int,const char*,unsigned);
pid_t nc_getpid(void);
int nc_posix_execv(const char *, char *const[]);
int nc_posix_execl(const char *, const char *, ...);
#ifndef NC_IMPLEMENTATION
/* Preview 1 has no local timezone. Query the host for this file's instant
 * (including historical DST), leaving stat and the UTC clock unchanged. */
static inline struct tm *nc_localtime_r(const time_t *stamp, struct tm *local) {
    int offset=nc_utc_offset(*stamp);
    time_t adjusted;
    if (offset==INT_MAX || __builtin_add_overflow(*stamp,offset,&adjusted)) {
        errno=EOVERFLOW;
        return NULL;
    }
    if (!gmtime_r(&adjusted,local)) return NULL;
    local->tm_isdst=-1;
    local->tm_gmtoff=offset;
    local->tm_zone=NULL;
    return local;
}
#define localtime_r(stamp,local) nc_localtime_r(stamp,local)

/* wasi-libc calls qsort even with a null comparator. The Commander
 * sorts its own directory list after selecting the visible entries. */
static inline int nc_scandir(const char *path,struct dirent ***rows,
        int (*filter)(const struct dirent *),
        int (*order)(const struct dirent **,const struct dirent **)) {
    return scandir(path,rows,filter,order?order:alphasort);
}
#define scandir(...) nc_scandir(__VA_ARGS__)
/* Preview 1 does not carry permission bits in path_open or mkdir.
 * Preserve the requested creation mode until the synchronous host call. */
static inline int nc_protect(int fd, mode_t mode) {
    int rc=nc_sys(36,fd,mode,0,0);
    if (rc<0) {errno=-rc;return -1;}
    return 0;
}
static inline int nc_open_mode(int parent,const char *path,int flags,...) {
    if (!(flags&O_CREAT)) return openat(parent,path,flags);
    va_list args;
    va_start(args,flags);
    int mode=va_arg(args,int);
    va_end(args);
    nc_sys(37,mode,0,0,0);
    int rc=openat(parent,path,flags,mode);
    nc_sys(37,-1,0,0,0);
    return rc;
}
static inline int nc_mkdir_mode(int parent,const char *path,mode_t mode) {
    nc_sys(37,mode,0,0,0);
    int rc=mkdirat(parent,path,mode);
    nc_sys(37,-1,0,0,0);
    return rc;
}
#define fchmod(fd,mode) nc_protect(fd,mode)
#define open(...) nc_open_mode(AT_FDCWD,__VA_ARGS__)
#define openat(...) nc_open_mode(__VA_ARGS__)
#define mkdir(path,mode) nc_mkdir_mode(AT_FDCWD,path,mode)
#define mkdirat(dir,path,mode) nc_mkdir_mode(dir,path,mode)
#define fork() (setjmp(nc_return_to_parent) ? nc_spawn_pid : nc_posix_begin())
#define _exit(code) nc_spawn_exit(code)
#define getpid() nc_getpid()
#define dup2(a,b) nc_posix_dup2(a,b)
#define setsid() nc_posix_setsid()
#define chdir(a) nc_posix_chdir(a)
#define close(a) nc_posix_close(a)
#define fcntl(...) nc_posix_fcntl(__VA_ARGS__)
#define execl(...) nc_posix_execl(__VA_ARGS__)
#define execv(file,args) nc_posix_execv(file,args)
#define stat(path,s) nc_posix_stat(AT_FDCWD,path,s,0)
#define lstat(path,s) nc_posix_stat(AT_FDCWD,path,s,AT_SYMLINK_NOFOLLOW)
#define fstat(fd,s) nc_posix_stat(fd,NULL,s,0)
#define fstatat(fd,path,s,f) nc_posix_stat(fd,path,s,f)
#define renameat2(a,b,c,d,e) nc_posix_rename(a,b,c,d,e)
#undef ioctl
#define ioctl(fd,op,arg) nc_posix_ioctl(fd,op,(void*)(arg))
#undef poll
#define poll(fd,n,t) nc_posix_poll(fd,n,t)
#endif
#endif
