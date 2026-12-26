#ifndef NC_SHARE_RECEIPTS_H
#define NC_SHARE_RECEIPTS_H
/* One serial owner, one private uploads/ directory, 32 independent slots.
   The envelope identifies the *file*, including on interrupted replacement.
   The caller validates its own version and digest before applying a payload.
   No scan of the exported files or deletion by filename prefix. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
enum { NCR_SLOTS=32, NCR_MAX=8192, NCR_HEAD=24 };
static int ncr_ready;

#ifdef _WIN32
/* Reuse the key store's owner-only DACL and ownership checks. */
#include "../win/port_tree_keys.h"
#include <wchar.h>
typedef HANDLE NcrFile;
#define NCR_INVALID INVALID_HANDLE_VALUE
static MixPinDir *ncr_parent, *ncr_dir;
static HANDLE ncr_lock=INVALID_HANDLE_VALUE;
static WCHAR ncr_path[MAX_PATH];

static void ncr_close(void) {
    ncr_ready=0;
    if (ncr_lock!=INVALID_HANDLE_VALUE) CloseHandle(ncr_lock);
    ncr_lock=INVALID_HANDLE_VALUE;
    lmx_pins_close(ncr_dir); ncr_dir=NULL;
    lmx_pins_close(ncr_parent); ncr_parent=NULL;
}
static int ncr_real(HANDLE h,WCHAR *path) {
    typedef DWORD (WINAPI *FinalName)(HANDLE,LPWSTR,DWORD,DWORD);
    FinalName fn=(FinalName)GetProcAddress(GetModuleHandleW(L"kernel32.dll"),
                                           "GetFinalPathNameByHandleW");
    WCHAR out[MAX_PATH+4];
    DWORD n=fn?fn(h,out,MAX_PATH+4,0):0;
    if (n<7 || n>=MAX_PATH+4 || wcsncmp(out,L"\\\\?\\",4) || out[5]!=L':') return 0;
    wcscpy(path,out+4);
    return 1;
}
static int ncr_inside(const WCHAR *a,const WCHAR *b) {
    size_t n=wcslen(a);
    return !_wcsnicmp(a,b,n) && (!b[n] || b[n]==L'\\' || a[n-1]==L'\\');
}
static int ncr_leaf(const char *name,WCHAR *out) {
    WCHAR path[MAX_PATH];
    size_t n=wcslen(ncr_path);
    if (n+strlen(name)+2>MAX_PATH || !mix_pin_check(ncr_dir,ncr_dir->folder,1) ||
        !ncr_real(ncr_dir->folder,path) || wcscmp(path,ncr_path)) return 0;
    wcscpy(out,path); out[n++]=L'\\';
    while (*name) out[n++]=(WCHAR)*name++;
    out[n]=0;
    return 1;
}
static int ncr_start(const char *parent,const char *root) {
    WCHAR src[MAX_PATH],exported[MAX_PATH];
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,root,-1,src,MAX_PATH) ||
        src[1]!=L':' || (src[2]!=L'\\' && src[2]!=L'/')) return 0;
    HANDLE h=CreateFileW(src,FILE_READ_ATTRIBUTES,FILE_SHARE_READ|FILE_SHARE_WRITE,NULL,
                         OPEN_EXISTING,FILE_FLAG_BACKUP_SEMANTICS,NULL);
    if (h==INVALID_HANDLE_VALUE) return 0;
    BY_HANDLE_FILE_INFORMATION info;
    int ok=GetFileInformationByHandle(h,&info) && (info.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY)
           && ncr_real(h,exported);
    CloseHandle(h);
    if (!ok) return 0;
    ncr_parent=lmx_pins_open(parent,0);
    if (!ncr_parent || !ncr_real(ncr_parent->folder,ncr_path) ||
        ncr_inside(exported,ncr_path) || ncr_inside(ncr_path,exported) ||
        wcslen(ncr_path)+9>MAX_PATH) return 0;
    wcscat(ncr_path,L"\\uploads");
    char dir[4*MAX_PATH];
    if (!WideCharToMultiByte(CP_UTF8,0,ncr_path,-1,dir,sizeof dir,NULL,NULL)) return 0;
    ncr_dir=lmx_pins_open(dir,1);
    if (!ncr_dir) ncr_dir=lmx_pins_open(dir,0);
    WCHAR path[MAX_PATH];
    if (!ncr_dir || !ncr_leaf("writer.lock",path)) return 0;
    SECURITY_ATTRIBUTES sa={sizeof sa,&ncr_dir->sd,FALSE};
    ncr_lock=CreateFileW(path,GENERIC_READ|GENERIC_WRITE,0,&sa,OPEN_ALWAYS,
                         FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    return ncr_lock!=INVALID_HANDLE_VALUE && mix_pin_check(ncr_dir,ncr_lock,0) &&
           GetFileInformationByHandle(ncr_lock,&info) && !info.nFileSizeHigh && !info.nFileSizeLow;
}
static NcrFile ncr_file(const char *name,int create,int *absent) {
    WCHAR path[MAX_PATH];
    *absent=0;
    if (!ncr_leaf(name,path)) return NCR_INVALID;
    SECURITY_ATTRIBUTES sa={sizeof sa,&ncr_dir->sd,FALSE};
    HANDLE h=CreateFileW(path,GENERIC_READ|(create?GENERIC_WRITE:0),0,&sa,
                         create?CREATE_NEW:OPEN_EXISTING,
                         FILE_FLAG_OPEN_REPARSE_POINT|FILE_FLAG_WRITE_THROUGH,NULL);
    if (h==NCR_INVALID) *absent=GetLastError()==ERROR_FILE_NOT_FOUND;
    return h;
}
static int ncr_meta(NcrFile h,uint64_t *id,size_t *length) {
    BY_HANDLE_FILE_INFORMATION info;
    if (!mix_pin_check(ncr_dir,h,0) || !GetFileInformationByHandle(h,&info) ||
        info.nFileSizeHigh || info.nFileSizeLow>NCR_MAX+NCR_HEAD) return 0;
    *id=((uint64_t)info.nFileIndexHigh<<32)|info.nFileIndexLow;
    *length=info.nFileSizeLow;
    return 1;
}
static int ncr_io(NcrFile h,void *buf,size_t n,int write_mode) {
    DWORD count;
    return (write_mode ? WriteFile(h,buf,(DWORD)n,&count,NULL)
                       : ReadFile(h,buf,(DWORD)n,&count,NULL)) && count==n;
}
static int ncr_sync(NcrFile h) { return FlushFileBuffers(h)!=0; }
static int ncr_done(NcrFile h) { return CloseHandle(h)!=0; }
static int ncr_remove(const char *name) {
    WCHAR path[MAX_PATH];
    return ncr_leaf(name,path) && DeleteFileW(path);
}
static int ncr_replace(const char *from,const char *to,int exists) {
    WCHAR a[MAX_PATH],b[MAX_PATH];
    return ncr_leaf(from,a) && ncr_leaf(to,b) &&
           MoveFileExW(a,b,MOVEFILE_WRITE_THROUGH|(exists?MOVEFILE_REPLACE_EXISTING:0));
}
#else
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <unistd.h>
typedef int NcrFile;
#define NCR_INVALID (-1)
static int ncr_parent=-1,ncr_dir=-1;
static void ncr_close(void) {
    ncr_ready=0;
    if (ncr_dir>=0) close(ncr_dir);
    if (ncr_parent>=0) close(ncr_parent);
    ncr_dir=ncr_parent=-1;
}
static int ncr_inside(const char *a,const char *b) {
    size_t n=strlen(a);
    return !strncmp(a,b,n) && (!b[n] || b[n]=='/' || n==1);
}
static int ncr_private(int fd) {
    struct stat st;
    return fd>=0 && !fstat(fd,&st) && S_ISDIR(st.st_mode) && st.st_uid==geteuid() &&
           (st.st_mode&07777)==0700;
}
static int ncr_attached(void) {
    struct stat a,b;
    return ncr_private(ncr_parent) && ncr_private(ncr_dir) && !fstat(ncr_dir,&a) &&
           !fstatat(ncr_parent,"uploads",&b,AT_SYMLINK_NOFOLLOW) &&
           a.st_dev==b.st_dev && a.st_ino==b.st_ino;
}
static int ncr_start(const char *parent,const char *root) {
    char base[PATH_MAX],target[PATH_MAX];
    struct stat dir;
    if (*parent!='/' || *root!='/' || !realpath(parent,base) || !realpath(root,target) ||
        stat(target,&dir) || !S_ISDIR(dir.st_mode) ||
        ncr_inside(base,target) || ncr_inside(target,base)) return 0;
    int flags=O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC|O_RDONLY;
    ncr_parent=open(parent,flags);
    if (!ncr_private(ncr_parent)) return 0;
    if (mkdirat(ncr_parent,"uploads",0700) && errno!=EEXIST) return 0;
    ncr_dir=openat(ncr_parent,"uploads",flags);
    return ncr_attached() && !flock(ncr_dir,LOCK_EX|LOCK_NB) && !fsync(ncr_parent);
}
static NcrFile ncr_file(const char *name,int create,int *absent) {
    *absent=0;
    if (!ncr_attached()) return NCR_INVALID;
    int flags=O_CLOEXEC|O_NOFOLLOW|O_NONBLOCK;
    int fd=openat(ncr_dir,name,flags|(create?O_RDWR|O_CREAT|O_EXCL:O_RDONLY),0600);
    if (fd<0) *absent=errno==ENOENT;
    return fd;
}
static int ncr_meta(NcrFile h,uint64_t *id,size_t *length) {
    struct stat st;
    if (fstat(h,&st) || !S_ISREG(st.st_mode) || st.st_nlink!=1 ||
        st.st_uid!=geteuid() || (st.st_mode&07777)!=0600 ||
        st.st_size<0 || st.st_size>NCR_MAX+NCR_HEAD) return 0;
    *id=(uint64_t)st.st_ino;
    *length=(size_t)st.st_size;
    return 1;
}
static int ncr_io(NcrFile h,void *buf,size_t n,int write_mode) {
    unsigned char *p=buf;
    while (n) {
        ssize_t count=write_mode?write(h,p,n):read(h,p,n);
        if (count<0 && errno==EINTR) continue;
        if (count<=0) return 0;
        n-=(size_t)count;
        p+=count;
    }
    return 1;
}
static int ncr_sync(NcrFile h) {
#ifdef __APPLE__
    return fcntl(h,F_FULLFSYNC)==0;
#else
    return fsync(h)==0;
#endif
}
static int ncr_done(NcrFile h) { return close(h)==0; }
static int ncr_remove(const char *name) {
    return ncr_attached() && !unlinkat(ncr_dir,name,0) && !fsync(ncr_dir);
}
static int ncr_replace(const char *from,const char *to,int exists) {
    if (!ncr_attached()) return 0;
    int rc;
    if (exists) rc=renameat(ncr_dir,from,ncr_dir,to);
#ifdef __APPLE__
    else rc=renameatx_np(ncr_dir,from,ncr_dir,to,RENAME_EXCL);
#else
    else rc=renameat2(ncr_dir,from,ncr_dir,to,RENAME_NOREPLACE);
#endif
    return !rc && !fsync(ncr_dir);
}
#endif

static void ncr_header(unsigned char *dst,int slot,size_t size,uint64_t id) {
    memcpy(dst,"LMX-UPLOAD-1",12);
    dst[12]=(unsigned char)slot;
    dst[13]=0;
    dst[14]=(unsigned char)(size>>8);
    dst[15]=(unsigned char)size;
    memcpy(dst+16,&id,8);
}
static void ncr_name(char *name,int slot,int tail) {
    snprintf(name,16,"%02d.%s",slot,tail?"next":"save");
}
/* Return -1 for anything unexpected. Only an exact, private, singly
   linked staging file with our own header can be discarded at startup. */
static int ncr_read(int slot,int tail,void *data,size_t size,uint64_t *file_id) {
    int absent;
    char name[16];
    ncr_name(name,slot,tail);
    NcrFile h=ncr_file(name,0,&absent);
    if (h==NCR_INVALID) return absent?0:-1;
    unsigned char head[NCR_HEAD],expected[NCR_HEAD];
    size_t n;
    uint64_t id;
    int ok=ncr_meta(h,&id,&n) && n>=NCR_HEAD && ncr_io(h,head,sizeof head,0);
    if (ok) {
        size_t stored=(size_t)head[14]*256+head[15];
        ncr_header(expected,slot,stored,id);
        ok=stored && stored<=NCR_MAX && (!size || size==stored) &&
           n<=NCR_HEAD+stored && ((tail && !size) || n==NCR_HEAD+stored) &&
           !memcmp(head,expected,NCR_HEAD);
        if (ok && data) ok=n==NCR_HEAD+stored && ncr_io(h,data,stored,0);
    }
    if (!ncr_done(h) || !ok) return -1;
    if (file_id) *file_id=id;
    return 1;
}
static int ncr_open(const char *private_parent,const char *export_root) {
    if (ncr_ready || !private_parent || !*private_parent || !export_root || !*export_root) return 0;
    if (!ncr_start(private_parent,export_root)) { ncr_close(); return 0; }
    for (int slot=0;slot<NCR_SLOTS;slot++) {
        int tail=ncr_read(slot,1,NULL,0,NULL);
        if (tail) {
            char name[16];
            ncr_name(name,slot,1);
            if (tail<0 || !ncr_remove(name)) { ncr_close(); return 0; }
        }
    }
    ncr_ready=1;
    return 1;
}
static int ncr_get(int slot,void *data,size_t size) {
    if (!ncr_ready || slot<0 || slot>=NCR_SLOTS || !data || !size || size>NCR_MAX) return -1;
    return ncr_read(slot,0,data,size,NULL);
}
static int ncr_put(int slot,const void *data,size_t size) {
    if (!ncr_ready || slot<0 || slot>=NCR_SLOTS || !data || !size || size>NCR_MAX) return 0;
    char from[16],to[16];
    ncr_name(from,slot,1); ncr_name(to,slot,0);
    uint64_t previous=0,observed=0,id;
    int exists=ncr_read(slot,0,NULL,size,&previous);
    if (exists<0) return 0;
    int absent;
    NcrFile h=ncr_file(from,1,&absent);
    if (h==NCR_INVALID) return 0;
    size_t n;
    unsigned char head[NCR_HEAD];
    int ok=ncr_meta(h,&id,&n) && !n;
    if (ok) {
        ncr_header(head,slot,size,id);
        ok=ncr_io(h,head,sizeof head,1) && ncr_io(h,(void *)data,size,1) && ncr_sync(h);
    }
    if (!ncr_done(h) || !ok) return 0;
    if (ncr_read(slot,1,NULL,size,&observed)!=1 || observed!=id ||
        ncr_read(slot,0,NULL,size,&observed)!=exists || (exists && observed!=previous)) return 0;
    return ncr_replace(from,to,exists);
}
#endif
