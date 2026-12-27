#ifndef NC_MACHINE_IO_H
#define NC_MACHINE_IO_H

/* Local side of the adjacent-machine panel. Paths are Commander paths.
 * Only a complete file can be published. Keep the viewer's private copy
 * alive across a second transfer that saves the edited text. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <fcntl.h>
#ifdef _WIN32
#include <port_files.h>
#else
#include <unistd.h>
#include <port_operations.h>
#endif

enum { NM_BLOCK=16384, NM_PATH=4096 };
typedef struct {
    int dir,fd,upload,preview;
    char leaf[1024],part[48];
    long long received;
    CmdFsStat stamp;
} NmFile;
typedef struct {
    int parent,dir,published;
    char path[NM_PATH],name[48],leaf[32];
} NmPreview;
static NmFile nm_file={.dir=-1,.fd=-1};
static NmPreview nm_view={.parent=-1,.dir=-1};
static const char nm_digits[]="0123456789abcdef";
static void nm_hex(char *hex,const unsigned char *data,int n) {
    for (int i=0;i<n;++i) {
        hex[2*i]=nm_digits[data[i]>>4];
        hex[2*i+1]=nm_digits[data[i]&15];
    }
    hex[2*n]=0;
}
static int nm_name(char out[48]) {
    unsigned char data[16];
#ifdef _WIN32
    typedef BOOLEAN (WINAPI *Random)(void *,ULONG);
    HMODULE dll=LoadLibraryW(L"advapi32.dll");
    if (!dll) return 0;
    Random fill=(Random)GetProcAddress(dll,"SystemFunction036");
    int ok=fill && fill(data,sizeof data);
    FreeLibrary(dll);
    if (!ok) return 0;
#else
    int fd=open("/dev/urandom",O_RDONLY|O_CLOEXEC);
    if (fd<0) return 0;
    ssize_t n=read(fd,data,sizeof data);
    close(fd);
    if (n!=(ssize_t)sizeof data) return 0;
#endif
    strcpy(out,".lmx-part-");
    nm_hex(out+10,data,sizeof data);
    return 1;
}
static int nm_directory(const char *path) {
    const int flags=O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC;
    if (!path || *path!='/') return -1;
#ifdef _WIN32
    /* nc_walk in port_files opens each component relative to its parent. */
    int fd=openat(AT_FDCWD,path,flags);
    return fd==NC_DRIVES?-1:fd;
#else
    int fd=open("/",flags);
    const char *p=path+1;
    while (fd>=0 && *p) {
        char name[256];
        size_t n=strcspn(p,"/");
        if (!n || n>=sizeof name) { close(fd); return -1; }
        memcpy(name,p,n);
        name[n]=0;
        if (!strcmp(name,".") || !strcmp(name,"..")) { close(fd); return -1; }
        int child=openat(fd,name,flags);
        close(fd);
        fd=child;
        p+=n+(p[n]=='/');
    }
    return fd;
#endif
}
static int nm_identity(const CmdFsStat *a,const CmdFsStat *b) {
    return a->st_dev==b->st_dev && a->st_ino==b->st_ino;
}
static int nm_equal(const CmdFsStat *a,const CmdFsStat *b) {
    return nm_identity(a,b) && a->st_size==b->st_size &&
           a->st_mtim.tv_sec==b->st_mtim.tv_sec && a->st_mtim.tv_nsec==b->st_mtim.tv_nsec &&
           a->st_ctim.tv_sec==b->st_ctim.tv_sec && a->st_ctim.tv_nsec==b->st_ctim.tv_nsec;
}
static int nm_unchanged(void) {
    NmFile *f=&nm_file;
    CmdFsStat now;
    return f->upload && f->fd>=0 && !fstat(f->fd,&now) && nm_equal(&f->stamp,&now);
}
static int nm_named(int dir,const char *name,int fd) {
    CmdFsStat opened,named;
    return !fstat(fd,&opened) && !fstatat(dir,name,&named,AT_SYMLINK_NOFOLLOW) &&
           nm_identity(&opened,&named);
}
static void nm_abandon(void) {
    NmFile *f=&nm_file;
    if (f->fd>=0) {
        if (!f->upload && f->part[0] && nm_named(f->dir,f->part,f->fd))
            unlinkat(f->dir,f->part,0);
        close(f->fd);
    }
    if (f->dir>=0) close(f->dir);
    memset(f,0,sizeof *f);
    f->dir=f->fd=-1;
}
static void nm_release(void) {
    NmPreview *v=&nm_view;
    nm_abandon();
    if (v->dir>=0) {
        /* The editor atomically replaces its own file on save. Only
         * remove this one leaf, never clean a folder recursively. */
        if (v->published) unlinkat(v->dir,v->leaf,0);
        if (nm_named(v->parent,v->name,v->dir))
            unlinkat(v->parent,v->name,AT_REMOVEDIR);
        close(v->dir);
    }
    if (v->parent>=0) close(v->parent);
    memset(v,0,sizeof *v);
    v->parent=v->dir=-1;
}
static int nm_parent(const char *path) {
    static int cleanup;
    nm_abandon();
    if (!cleanup) {
        if (atexit(nm_release)) return 0;
        cleanup=1;
    }
    const char *p=path?strrchr(path,'/'):NULL;
    if (!p || !p[1] || strlen(p+1)>=sizeof nm_file.leaf ||
        !strcmp(p+1,".") || !strcmp(p+1,"..") || strchr(p+1,'\\')) return 0;
    char folder[NM_PATH];
    size_t n=p==path?1:(size_t)(p-path);
    if (n>=sizeof folder) return 0;
    memcpy(folder,path,n);
    folder[n]=0;
    strcpy(nm_file.leaf,p+1);
    nm_file.dir=nm_directory(folder);
    return nm_file.dir>=0;
}
static int nm_source(const char *path) {
    NmFile *f=&nm_file;
    if (!nm_parent(path)) return 0;
    f->upload=1;
    f->fd=openat(f->dir,f->leaf,O_RDONLY|O_CLOEXEC|O_NOFOLLOW|O_NONBLOCK);
    if (f->fd<0 || fstat(f->fd,&f->stamp) || !S_ISREG(f->stamp.st_mode) ||
        f->stamp.st_size<0 || f->stamp.st_size>9007199254740991LL) {
        nm_abandon();
        return 0;
    }
    return 1;
}
static long long nm_size(void) {
    return nm_unchanged()?nm_file.stamp.st_size:-1;
}
static char *nm_read(long long offset) {
    static char result[2*NM_BLOCK+1];
    unsigned char bytes[NM_BLOCK];
    long long total=nm_size();
    if (offset<0 || total<offset) return NULL;
    int n=total-offset>NM_BLOCK?NM_BLOCK:(int)(total-offset);
    int got=0;
    while (got<n) {
        int r=(int)pread(nm_file.fd,bytes+got,n-got,offset+got);
        if (r<0 && errno==EINTR) continue;
        if (r<=0) return NULL;
        got+=r;
    }
    if (!nm_unchanged()) return NULL;
    nm_hex(result,bytes,got);
    return result;
}
static int nm_erase_source(void) {
    NmFile *f=&nm_file;
    return nm_unchanged() && nm_named(f->dir,f->leaf,f->fd) && !unlinkat(f->dir,f->leaf,0);
}
static int nm_target(const char *path) {
    NmFile *f=&nm_file;
    if (!nm_parent(path)) return 0;
    CmdFsStat st;
    if (!fstatat(f->dir,f->leaf,&st,AT_SYMLINK_NOFOLLOW) || errno!=ENOENT || !nm_name(f->part)) {
        nm_abandon();
        return 0;
    }
    f->fd=openat(f->dir,f->part,O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW|O_CLOEXEC,0600);
    if (f->fd<0) { nm_abandon(); return 0; }
    return 1;
}
static int nm_append(long long offset,const char *hex) {
    NmFile *f=&nm_file;
    if (f->fd<0 || f->upload || offset!=f->received || !hex) return 0;
    size_t len=strlen(hex);
    if (len>2*NM_BLOCK || len%2) return 0;
    unsigned char bytes[NM_BLOCK];
    for (size_t i=0;i<len;i+=2) {
        const char *a=strchr(nm_digits,hex[i]),*b=strchr(nm_digits,hex[i+1]);
        if (!a || !b) return 0;
        bytes[i/2]=(unsigned char)(((a-nm_digits)<<4)|(b-nm_digits));
    }
    size_t done=0;
    while (done<len/2) {
#ifdef _WIN32
        int n=_write(f->fd,bytes+done,(unsigned)(len/2-done));
#else
        int n=(int)write(f->fd,bytes+done,len/2-done);
#endif
        if (n<0 && errno==EINTR) continue;
        if (n<=0) { nm_abandon(); return 0; }
        done+=n;
    }
    f->received+=(long long)done;
    return 1;
}
static CmdFsStat nm_receipt;
static int nm_recorded;
static int nm_verified(const char *path) {
    CmdFsStat check;
    int ok=nm_recorded && nm_parent(path) &&
           !fstatat(nm_file.dir,nm_file.leaf,&check,AT_SYMLINK_NOFOLLOW) &&
           nm_equal(&nm_receipt,&check);
    nm_abandon();
    return ok;
}
static int nm_publish(void) {
    NmFile *f=&nm_file;
    CmdFsStat st;
    if (f->fd<0 || f->upload || fsync(f->fd) || fstat(f->fd,&st) ||
        st.st_size!=f->received || !nm_named(f->dir,f->part,f->fd) ||
        nc_rename_exclusive(f->dir,f->part,f->dir,f->leaf)) return 0;
    if (f->preview) nm_view.published=1;
    f->part[0]=0;
    /* Windows finalizes the write time on close. Bind the receipt to the
       published name and the file we actually wrote. */
    close(f->fd);
    f->fd=-1;
    nm_recorded=!fstatat(f->dir,f->leaf,&nm_receipt,AT_SYMLINK_NOFOLLOW) &&
                nm_identity(&st,&nm_receipt) && nm_receipt.st_size==f->received;
    nm_abandon();
    return 1;
}
static char *nm_scratch(const char *extension) {
    NmPreview *v=&nm_view;
    nm_release();
    if (!extension) extension="";
    const char *dot=strrchr(extension,'.');
    if (dot) extension=dot+1;
    if (strlen(extension)>16 || strspn(extension,"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789")!=strlen(extension))
        extension="";
    snprintf(v->leaf,sizeof v->leaf,"view%s%.16s",*extension?".":"",extension);
    char base[NM_PATH];
#ifdef _WIN32
    WCHAR temp[MAX_PATH];
    DWORD n=GetTempPathW(MAX_PATH,temp);
    if (!n || n>=MAX_PATH) return NULL;
    base[0]='/';
    if (!WideCharToMultiByte(CP_UTF8,0x80,temp,-1,base+1,sizeof base-1,NULL,NULL)) return NULL;
    for (char *p=base;*p;++p) if (*p=='\\') *p='/';
#else
    const char *env=getenv("TMPDIR");
    char *tmp=realpath(env && *env?env:"/tmp",NULL);
    if (!tmp || strlen(tmp)>=sizeof base) { free(tmp); return NULL; }
    strcpy(base,tmp);
    free(tmp);
#endif
    size_t len=strlen(base);
    while (len>1 && base[len-1]=='/') base[--len]=0;
    if (!nm_name(v->name)) return NULL;
    int count=snprintf(v->path,sizeof v->path,"%s/%s/%s",base,v->name,v->leaf);
    if (count<0 || (size_t)count>=sizeof v->path) return NULL;
    v->parent=nm_directory(base);
    if (v->parent<0 || mkdirat(v->parent,v->name,0700)) { nm_release(); return NULL; }
    v->dir=openat(v->parent,v->name,O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC);
    if (v->dir<0 || !nm_target(v->path) || !nm_named(v->parent,v->name,nm_file.dir)) {
        nm_release();
        return NULL;
    }
    nm_file.preview=1;
    return v->path;
}
#endif
