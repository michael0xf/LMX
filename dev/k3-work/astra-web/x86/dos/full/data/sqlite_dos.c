/* File backend for the unchanged SQLite amalgamation under DJGPP.
   SQLite runs outside the scheduler's instrumented code. The VFS shares one
   DOS handle per file and arbitrates SQLite locks between panel connections.
   Cross-machine access and files larger than signed off_t are not supported. */
#include <sqlite3.h>
#include <errno.h>
#include <fcntl.h>
#include <io.h>
#include <limits.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/time.h>
#include <unistd.h>

typedef struct Disk Disk;
typedef struct Handle Handle;
struct Disk {
    int fd, readonly;
    char path[PATH_MAX];
    Disk *next;
    Handle *users;
};
struct Handle {
    sqlite3_file base;
    Disk *file;
    Handle *next;
    int lock, readonly, remove;
};
static Disk *files;
static int dos_close(sqlite3_file *file)
{
    Handle *h=(Handle *) file;
    Disk *d=h->file;
    Handle **user=&d->users;
    while (*user!=h) user=&(*user)->next;
    *user=h->next;
    if (d->users) return SQLITE_OK;
    Disk **link=&files;
    while (*link!=d) link=&(*link)->next;
    *link=d->next;
    int status=close(d->fd)==0 ? SQLITE_OK : SQLITE_IOERR_CLOSE;
    if (h->remove && unlink(d->path)) status=SQLITE_IOERR_DELETE;
    free(d);
    return status;
}
static int seek_to(int fd,sqlite3_int64 off,int n)
{
    return off>=0 && n>=0 && off<=LONG_MAX-n && lseek(fd,(off_t)off,SEEK_SET)==off;
}
static int dos_read(sqlite3_file *file,void *ptr,int n,sqlite3_int64 off)
{
    int fd=((Handle *)file)->file->fd;
    unsigned char *p=ptr;
    if (!seek_to(fd,off,n)) return SQLITE_IOERR_SEEK;
    while (n>0) {
        ssize_t got=read(fd,p,n);
        if (got<0) return SQLITE_IOERR_READ;
        if (!got) { memset(p,0,n); return SQLITE_IOERR_SHORT_READ; }
        p+=got; n-=got;
    }
    return SQLITE_OK;
}
static int dos_write(sqlite3_file *file,const void *ptr,int n,sqlite3_int64 off)
{
    Handle *h=(Handle *)file;
    int fd=h->file->fd;
    const unsigned char *p=ptr;
    if (h->readonly) return SQLITE_READONLY;
    if (!seek_to(fd,off,n)) return SQLITE_IOERR_SEEK;
    while (n>0) {
        ssize_t put=write(fd,p,n);
        if (put<=0) return !put || errno==ENOSPC ? SQLITE_FULL : SQLITE_IOERR_WRITE;
        p+=put; n-=put;
    }
    return SQLITE_OK;
}
static int dos_truncate(sqlite3_file *file,sqlite3_int64 n)
{
    Handle *h=(Handle *)file;
    if (h->readonly) return SQLITE_READONLY;
    if (n<0 || n>LONG_MAX || ftruncate(h->file->fd,(off_t)n)) return SQLITE_IOERR_TRUNCATE;
    return SQLITE_OK;
}
static int dos_sync(sqlite3_file *file,int flags)
{
    (void)flags;
    return fsync(((Handle *)file)->file->fd)==0?SQLITE_OK:SQLITE_IOERR_FSYNC;
}
static int dos_size(sqlite3_file *file,sqlite3_int64 *size)
{
    *size=filelength(((Handle *)file)->file->fd);
    return *size>=0 ? SQLITE_OK:SQLITE_IOERR_FSTAT;
}
static int dos_lock(sqlite3_file *file,int lock)
{
    Handle *self=(Handle *)file;
    if (self->lock>=lock) return SQLITE_OK;
    for (Handle *h=self->file->users;h;h=h->next) {
        if (h==self) continue;
        if (h->lock>=SQLITE_LOCK_PENDING) return SQLITE_BUSY;
        if (lock>=SQLITE_LOCK_RESERVED && h->lock>=SQLITE_LOCK_RESERVED) return SQLITE_BUSY;
        if (lock==SQLITE_LOCK_EXCLUSIVE && h->lock>=SQLITE_LOCK_SHARED) return SQLITE_BUSY;
    }
    self->lock=lock;
    return SQLITE_OK;
}
static int dos_unlock(sqlite3_file *file,int lock)
{
    ((Handle *)file)->lock=lock;
    return SQLITE_OK;
}
static int dos_reserved(sqlite3_file *file,int *out)
{
    *out=0;
    for (Handle *h=((Handle *)file)->file->users;h;h=h->next)
        if (h->lock>=SQLITE_LOCK_RESERVED) *out=1;
    return SQLITE_OK;
}
static int dos_control(sqlite3_file *file,int op,void *arg)
{
    if (op!=SQLITE_FCNTL_LOCKSTATE) return SQLITE_NOTFOUND;
    *(int *)arg=((Handle *)file)->lock;
    return SQLITE_OK;
}
static int dos_sector(sqlite3_file *file) { (void)file; return 512; }
static int dos_flags(sqlite3_file *file) { (void)file; return 0; }
static const sqlite3_io_methods methods={
    .iVersion=1, .xClose=dos_close, .xRead=dos_read, .xWrite=dos_write,
    .xTruncate=dos_truncate, .xSync=dos_sync, .xFileSize=dos_size,
    .xLock=dos_lock, .xUnlock=dos_unlock, .xCheckReservedLock=dos_reserved,
    .xFileControl=dos_control, .xSectorSize=dos_sector, .xDeviceCharacteristics=dos_flags
};
static int dos_path(sqlite3_vfs *vfs,const char *name,int n,char *out)
{
    (void)vfs;
    char path[2*PATH_MAX+4];
    if (!name || !*name || strlen(name)>=PATH_MAX) return SQLITE_CANTOPEN;
    _fixpath(name,path);
    if (!*path || strlen(path)>=(size_t)n || strlen(path)>=PATH_MAX) return SQLITE_CANTOPEN;
    strcpy(out,path);
    return SQLITE_OK;
}
static int dos_open(sqlite3_vfs *vfs,const char *name,sqlite3_file *file,int flags,int *out)
{
    Handle *h=(Handle *)file;
    char path[PATH_MAX];
    memset(h,0,sizeof *h);
    if (dos_path(vfs,name,sizeof path,path)!=SQLITE_OK) return SQLITE_CANTOPEN;
    h->readonly=(flags&SQLITE_OPEN_READWRITE)==0;
    h->remove=!!(flags&SQLITE_OPEN_DELETEONCLOSE);
    Disk *d=files;
    while (d && strcasecmp(d->path,path)) d=d->next;
    if (d) {
        if ((flags&SQLITE_OPEN_EXCLUSIVE) || h->remove || d->users->remove) return SQLITE_BUSY;
        if (d->readonly) h->readonly=1;
    } else {
        d=calloc(1,sizeof *d);
        if (!d) return SQLITE_NOMEM;
        strcpy(d->path,path);
        int mode=O_BINARY|O_NOFOLLOW|O_NOINHERIT;
        if (flags&SQLITE_OPEN_CREATE) mode|=O_CREAT;
        if (flags&SQLITE_OPEN_EXCLUSIVE) mode|=O_EXCL;
        d->fd=sopen(path,mode|(h->readonly?O_RDONLY:O_RDWR),SH_DENYRW,0600);
        if (d->fd<0 && !h->readonly && !(flags&SQLITE_OPEN_EXCLUSIVE) && errno==EACCES) {
            h->readonly=1;
            d->fd=sopen(path,O_RDONLY|O_BINARY|O_NOFOLLOW|O_NOINHERIT,SH_DENYWR,0600);
        }
        struct stat st;
        if (d->fd<0 || fstat(d->fd,&st) || !S_ISREG(st.st_mode) || filelength(d->fd)<0) {
            if (d->fd>=0) close(d->fd);
            free(d);
            return SQLITE_CANTOPEN;
        }
        d->readonly=h->readonly;
        d->next=files;
        files=d;
    }
    h->file=d;
    h->next=d->users;
    d->users=h;
    h->base.pMethods=&methods;
    if (out) *out=h->readonly?SQLITE_OPEN_READONLY:SQLITE_OPEN_READWRITE;
    return SQLITE_OK;
}
static int dos_delete(sqlite3_vfs *vfs,const char *name,int sync)
{
    (void)vfs; (void)sync;
    if (!unlink(name)) return SQLITE_OK;
    return errno==ENOENT?SQLITE_IOERR_DELETE_NOENT:SQLITE_IOERR_DELETE;
}
static int dos_access(sqlite3_vfs *vfs,const char *name,int flags,int *out)
{
    (void)vfs;
    int mode=flags==SQLITE_ACCESS_READWRITE?R_OK|W_OK:flags==SQLITE_ACCESS_READ?R_OK:F_OK;
    *out=!access(name,mode);
    return SQLITE_OK;
}
extern int lmx_dos_random(void *,size_t);
static int dos_entropy(sqlite3_vfs *vfs,int n,char *out)
{
    (void)vfs;
    return lmx_dos_random(out,n)==0 ? n : 0;
}
static int dos_sleep(sqlite3_vfs *vfs,int usec)
{
    (void)vfs;
    return usleep(usec)==0 ? usec : 0;
}
static int dos_time(sqlite3_vfs *vfs,double *date)
{
    (void)vfs;
    struct timeval now;
    if (gettimeofday(&now,NULL)) return SQLITE_ERROR;
    *date=2440587.5+(now.tv_sec+now.tv_usec/1000000.0)/86400.0;
    return SQLITE_OK;
}
int sqlite3_os_init(void)
{
    static sqlite3_vfs vfs={
        .iVersion=1, .szOsFile=sizeof(Handle), .mxPathname=PATH_MAX-1,
        .zName="freedos", .xOpen=dos_open, .xDelete=dos_delete, .xAccess=dos_access,
        .xFullPathname=dos_path, .xRandomness=dos_entropy, .xSleep=dos_sleep,
        .xCurrentTime=dos_time
    };
    return sqlite3_vfs_register(&vfs,1);
}
int sqlite3_os_end(void) { return SQLITE_OK; }
