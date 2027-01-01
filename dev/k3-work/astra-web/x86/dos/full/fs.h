#ifndef LMX_DOS_FS_H
#define LMX_DOS_FS_H
#include <pthread.h>
#include <crt0.h>
#include <dirent.h>
#include <dir.h>
#include <errno.h>
#include <ctype.h>
#include <fcntl.h>
#include <unistd.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stdarg.h>
#include <limits.h>
#include <sys/stat.h>
#include <libc/fd_props.h>
#include <dos.h>
#include <dpmi.h>
#include <sys/movedata.h>
#include <go32.h>
#include <utime.h>

/* ZIP timestamps have second precision. DJGPP records the absolute
   path on the descriptor even when extraction uses a directory fd. */
static inline int dos_file_times(int fd,time_t access_time,time_t write_time) {
    const char *path=fd>=0?__get_fd_name(fd):NULL;
    if (!path) { errno=EBADF; return -1; }
    struct utimbuf stamp={access_time,write_time};
    return utime(path,&stamp);
}
#define futimens(fd,t) dos_file_times((fd),(t)[0].tv_sec,(t)[1].tv_sec)

/* DJGPP exposes a directory as an open descriptor and keeps its DOS
   path, including the drive. Never change the process cwd to open a file. */
typedef struct stat CmdFsStat;
#define O_DIRECTORY 0x40000
#define NC_DIR_TRAVERSE O_RDONLY
#define O_CLOEXEC O_NOINHERIT
#define AT_FDCWD (-100)
#define AT_SYMLINK_NOFOLLOW 256
#define AT_REMOVEDIR 512
#define F_DUPFD_CLOEXEC F_DUPFD
#ifndef ENOTSUP
#define ENOTSUP ENOSYS
#endif
#ifndef ESTALE
#define ESTALE 70
#endif
static inline struct timespec nc_dos_stamp(time_t t) {
    struct timespec r={t,0}; return r;
}
static const char *dos_path(const char *s) {
    if (s && s[0]=='/' && s[1] && s[2]==':') return s+1;
    return s;
}
static int dos_join(char *path,int base,const char *part) {
    if (!part || !*part) { errno=ENOENT; return -1; }
    const char *dir="";
    if (base!=AT_FDCWD) {
        if (base<0 || !(dir=__get_fd_name(base))) { errno=EBADF;return -1; }
        if (strpbrk(part,"/\\:") || !strcmp(part,"..")) {errno=EINVAL;return -1;}
    } else part=dos_path(part);
    int n=snprintf(path,PATH_MAX,"%s%s%s",dir,*dir && dir[strlen(dir)-1]!='\\'?"/":"",part);
    if (n<0 || n>=PATH_MAX) {errno=ENAMETOOLONG;return -1;}
    return 0;
}
static int openat(int base,const char *part,int flags,...) {
    char path[PATH_MAX]; int mode=0;
    /* Only the copy/move ancestor check may request a parent directory.
       Keep ".." unavailable to create, rename, delete and all file opens. */
    if (base!=AT_FDCWD && (flags&O_DIRECTORY) &&
        !(flags&(O_CREAT|O_TRUNC|O_WRONLY|O_RDWR)) && part && !strcmp(part,"..")) {
        const char *dir=base<0?NULL:__get_fd_name(base);
        if (!dir || strlen(dir)>=sizeof path) {errno=EBADF;return -1;}
        strcpy(path,dir);
        for (char *p=path;*p;p++) if (*p=='\\') *p='/';
        char *cut=strrchr(path,'/');
        if (!cut) {errno=ENOTDIR;return -1;}
        cut[cut==path || cut[-1]==':']=0;
        return open(path,(flags&~O_DIRECTORY)|O_BINARY);
    }
    if (dos_join(path,base,part)) return -1;
    if (flags&O_CREAT) {
        va_list ap;va_start(ap,flags);mode=va_arg(ap,int);va_end(ap);
    }
    int fd=open(path,(flags&~O_DIRECTORY)|O_BINARY,mode);
    if (fd>=0 && (flags&O_DIRECTORY)) {
        struct stat st;
        if (fstat(fd,&st) || !S_ISDIR(st.st_mode)) {close(fd);errno=ENOTDIR;return -1;}
    }
    return fd;
}
/* /dev/c is a DJGPP drive designator. It cannot be traversed as two
   real FAT directories. The L2 walker still validates each later component. */
static int nc_dos_prefix(const char *path) {
    if (!strncmp(path,"/dev/",5) && isalpha((unsigned char)path[5]) && path[6]=='/') return 6;
    if (path[0]=='/' && isalpha((unsigned char)path[1]) && path[2]==':' && path[3]=='/') return 3;
    return 0;
}
static int nc_dos_root(const char *path) {
    int n=nc_dos_prefix(path);
    char root[]="c:/";
    if (n) root[0]=path[n==6?5:1];
    int fd=openat(AT_FDCWD,n?root:"/",O_RDONLY|O_DIRECTORY|O_CLOEXEC|O_NOFOLLOW);
    return fd<0?-errno:fd;
}
/* On FreeDOS, DJGPP fstat can manufacture an inode even when the
   directory entry reports a real first cluster. Use the FAT lookup for
   identity, retaining the descriptor's live size, mode and timestamps. */
static int dos_fstat(int fd,struct stat *st) {
    if (fstat(fd,st)) return -1;
    const char *name=__get_fd_name(fd);
    if (name && (S_ISDIR(st->st_mode) || S_ISREG(st->st_mode))) {
        struct stat entry;
        if (lstat(name,&entry)) return -1;
        if (st->st_dev!=entry.st_dev || ((st->st_mode^entry.st_mode)&S_IFMT)) {
            errno=ESTALE;return -1;
        }
        st->st_ino=entry.st_ino;
    }
    return 0;
}
/* A zero-length FAT file has no first cluster. Snapshot the first
   allocation once, while the exclusively created output is still open.
   Later writes cannot change the first cluster or the saved identity. */
static ssize_t nc_dos_write_part(int fd, const void *data, size_t n, CmdFsStat *created) {
    ssize_t count=write(fd,data,n);
    if (count>0 && !created->st_size) {
        struct stat updated;
        if (fsync(fd) || dos_fstat(fd,&updated)) return -1;
        if (updated.st_dev!=created->st_dev || updated.st_size!=count ||
            !S_ISREG(updated.st_mode)) {errno=ESTALE;return -1;}
        *created=updated;
    }
    return count;
}
#define fstat dos_fstat
static int fstatat(int base,const char *part,struct stat *st,int flags) {
    char p[PATH_MAX]; if (dos_join(p,base,part)) return -1;
    return (flags&AT_SYMLINK_NOFOLLOW)?lstat(p,st):stat(p,st);
}
static int mkdirat(int base,const char *part,mode_t mode) {
    char p[PATH_MAX]; if (dos_join(p,base,part)) return -1; return mkdir(p,mode);
}
static int unlinkat(int base,const char *part,int flags) {
    char p[PATH_MAX]; if (dos_join(p,base,part)) return -1;
    return (flags&AT_REMOVEDIR)?rmdir(p):unlink(p);
}
static int renameat(int a,const char *src,int b,const char *dst) {
    char s[PATH_MAX],d[PATH_MAX];
    if (dos_join(s,a,src)||dos_join(d,b,dst)) return -1;
    return rename(s,d);
}
static int readlinkat(int dir,const char *name,char *out,size_t size) {
    char p[PATH_MAX]; if (dos_join(p,dir,name)) return -1;return readlink(p,out,size);
}
static int symlinkat(const char *target,int dir,const char *name) {
    char p[PATH_MAX]; if (dos_join(p,dir,name)) return -1;return symlink(target,p);
}
/* FAT has no hard links. The exclusive DOS rename below must succeed
   before the original can disappear. */
static int linkat(int a,const char *s,int b,const char *d,int flags) {
    (void)a;(void)s;(void)b;(void)d;(void)flags;errno=ENOTSUP;return -1;
}
/* INT 21 / 56h refuses existing destinations. Never call the POSIX
   replacement routine for "create new" operations. */
static int nc_rename_exclusive(int a,const char *s,int b,const char *d) {
    char src[PATH_MAX],dst[PATH_MAX];
    if (dos_join(src,a,s)||dos_join(dst,b,d)) return -1;
    for (char *p=src;*p;p++) if (*p=='/') *p='\\';
    for (char *p=dst;*p;p++) if (*p=='/') *p='\\';
    size_t n=strlen(src)+1, m=strlen(dst)+1;
    if(n+m>_go32_info_block.size_of_transfer_buffer){errno=ENAMETOOLONG;return -1;}
    dosmemput(src,n,__tb);dosmemput(dst,m,__tb+n);
    __dpmi_regs r={0};r.h.ah=0x56;r.x.ds=r.x.es=__tb>>4;r.x.dx=__tb&15;r.x.di=r.x.dx+n;
    if (__dpmi_int(0x21,&r)) {errno=EIO;return -1;}
    if (!(r.x.flags&1)) return 0;
    if (r.x.ax==17) errno=EXDEV;
    else if (r.x.ax==80 || !access(dst,F_OK)) errno=EEXIST;
    else errno=r.x.ax==2?ENOENT:EACCES;
    return -1;
}
typedef struct { DIR *d; int fd; } DosScan;
static DosScan dos_scans[128];
static DIR *fdopendir(int fd) {
    const char *p=fd>=0?__get_fd_name(fd):NULL;
    if(!p){errno=EBADF;return NULL;}
    for(int i=0;i<128;i++) if(!dos_scans[i].d) {
        DIR *d=opendir(p);
        if(d)dos_scans[i]=(DosScan){d,fd};
        return d;
    }
    errno=EMFILE;return NULL;
}
static int dirfd(DIR *d) {
    for(int i=0;d && i<128;i++) if(dos_scans[i].d==d)return dos_scans[i].fd;
    errno=EBADF;return -1;
}
static DIR *dos_opendir(const char *path){
    int fd=openat(AT_FDCWD,path,O_RDONLY|O_NOFOLLOW|O_DIRECTORY);
    if(fd<0)return NULL;
    DIR *d=fdopendir(fd);if(!d)close(fd);return d;
}
static int dos_closedir(DIR *d){
    for(int i=0;d && i<128;i++) if(dos_scans[i].d==d) {
        close(dos_scans[i].fd);dos_scans[i].d=NULL;break;
    }
    return closedir(d);
}
static int scandir(const char *path,struct dirent ***out,void *filter,void *order) {
    (void)filter;(void)order;
    DIR *d=opendir(dos_path(path)); if (!d) return -1;
    struct dirent **items=NULL,*e; int n=0,cap=0;
    while ((e=readdir(d))) {
        if(n==cap) {
            if (cap>INT_MAX/2/(int)sizeof(*items)) goto fail;
            cap=cap?cap*2:32;
            void *v=realloc(items,cap*sizeof *items); if(!v) goto fail;
            items=v;
        }
        items[n]=malloc(sizeof *e); if(!items[n]) goto fail;
        *items[n++]=*e;
    }
    closedir(d);*out=items;return n;
fail:
    closedir(d);while(n)free(items[--n]);free(items);return -1;
}
/* Keep the DOS drive in absolute paths. /dev/c/... is a native DJGPP
   spelling with the initial slash needed by Commander and by SQLite. */
static char *dos_absolute(const char *name,char *out) {
    char path[PATH_MAX];if(!name || !realpath(dos_path(name),path))return NULL;
    if (!out && !(out=malloc(strlen(path)+7)))return NULL;
    if(path[0] && path[1]==':') sprintf(out,"/dev/%c%s",path[0],path+2);
    else strcpy(out,path);
    return out;
}
#ifndef LMX_APP_ROOT_H
#define LMX_APP_ROOT_H
static int lmx_app_root(char *out,size_t cap) {
    char path[PATH_MAX+8];
    if(!__dos_argv0||!dos_absolute(__dos_argv0,path))return 0;
    char *tail=strrchr(path,'/');if(!tail || (size_t)(tail-path)>=cap)return 0;
    *tail=0;strcpy(out,path);return 1;
}
#endif
#define NC_PORT_DATA_H
static int nc_data_open(char *out,size_t cap,int create) {
    if(!lmx_app_root(out,cap) || strlen(out)+sizeof "/data">cap)return -1;
    strcat(out,"/data");
    if(create && mkdir(out,0700) && errno!=EEXIST)return -1;
    return openat(AT_FDCWD,out,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
}
static int nc_data_dir(char *out,size_t cap) {
    int d=nc_data_open(out,cap,1);if(d<0)return 0;close(d);return 1;
}
static int nc_data_file(char *out,size_t cap,const char *name) {
    if(!nc_data_dir(out,cap))return 0;
    size_t n=strlen(out);
    int m=snprintf(out+n,cap-n,"/%s",name);
    return m>0 && (size_t)m<cap-n;
}
#define LMX_COMMANDER_PORT_OPERATIONS_H
#define LMX_OS_RENAME_EXCLUSIVE_H
#include <math.h>
#define WATT32_NO_OLDIES
static inline double fmin(double a,double b){return a<b || isnan(b)?a:b;}
static inline double fmax(double a,double b){return a>b || isnan(b)?a:b;}
static inline ssize_t pread(int fd,void *p,size_t n,off_t at) {
    off_t old=lseek(fd,0,SEEK_CUR);
    if(old<0||lseek(fd,at,SEEK_SET)<0)return -1;
    ssize_t got=read(fd,p,n);
    if(lseek(fd,old,SEEK_SET)<0)return -1;
    return got;
}
#define realpath dos_absolute
#define opendir dos_opendir
#define closedir dos_closedir
#define open(...) openat(AT_FDCWD,__VA_ARGS__)
#endif
