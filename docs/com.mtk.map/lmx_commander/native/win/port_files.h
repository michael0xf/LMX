#ifndef NC_WIN_FILES_H
#define NC_WIN_FILES_H
/* Windows 10+, local drives. Include last, before the generated L2 code.
 * "/" lists drives. A panel path /C:/a/b is never passed to a narrow CRT
 * path API. Descriptor operations accept exactly one child component.
 * Open each component relative to its live parent, without following
 * junctions, symlinks or any other reparse point. */
#include <windows.h>
#include <io.h>
#include <process.h>
#include <fcntl.h>
#include <stdio.h>
#include <errno.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>
#include <dirent.h>
#include <sys/stat.h>
#ifndef ENOTSUP
#define ENOTSUP 129
#endif
#ifndef EOPNOTSUPP
#define EOPNOTSUPP ENOTSUP
#endif
#ifndef ELOOP
#define ELOOP 114
#endif
#ifndef ESTALE
#define ESTALE 151
#endif
#ifndef S_ISDIR
#define S_ISDIR(m) (((m)&_S_IFMT)==_S_IFDIR)
#define S_ISREG(m) (((m)&_S_IFMT)==_S_IFREG)
#endif
#ifndef S_ISLNK
#define S_ISLNK(m) (((m)&0170000)==0120000)
#endif
#define AT_FDCWD (-100)
#define AT_SYMLINK_NOFOLLOW 256
#define AT_REMOVEDIR 512
#define O_DIRECTORY 0x10000
#define O_CLOEXEC 0x20000
#define O_NOFOLLOW 0x40000
#define O_NONBLOCK 0x80000
#define F_DUPFD_CLOEXEC 1
#define NC_DRIVES 0x7ffffffe

/* TinyCC has no winternl.h. Use the NT ABI for operations for which
 * the Win32 path-only interface cannot pin a directory descriptor. */
typedef struct { USHORT length, capacity; WCHAR *data; } NcName;
typedef struct {
    ULONG size;
    HANDLE root;
    NcName *name;
    ULONG attributes;
    void *security, *qos;
} NcObject;
typedef struct { LONG_PTR status; ULONG_PTR bytes; } NcIos;
typedef struct {
    ULONG next, index;
    LARGE_INTEGER created, accessed, written, changed, size, allocation;
    ULONG attributes, length;
    WCHAR name[256];
} NcRow;
typedef struct {
    LARGE_INTEGER created, accessed, written, changed;
    ULONG attributes;
} NcBasic;
typedef struct {
    ULONG flags;
    HANDLE root;
    ULONG length;
    WCHAR name[256];
} NcRename;
typedef LONG (NTAPI *NcCreate)(HANDLE*,DWORD,NcObject*,NcIos*,void*,ULONG,ULONG,ULONG,ULONG,void*,ULONG);
typedef LONG (NTAPI *NcInfo)(HANDLE,NcIos*,void*,ULONG,ULONG);
typedef LONG (NTAPI *NcQueryDir)(HANDLE,HANDLE,void*,void*,NcIos*,void*,ULONG,ULONG,BOOLEAN,void*,BOOLEAN);
typedef DWORD (WINAPI *NcFinal)(HANDLE,WCHAR*,DWORD,DWORD);
typedef DWORD (NTAPI *NcDos)(LONG);
#define NC_NT(fn,t) ((t)GetProcAddress(GetModuleHandleW(L"ntdll.dll"), #fn))
#define NC_SHARE (FILE_SHARE_READ|FILE_SHARE_WRITE|FILE_SHARE_DELETE)
#define NC_DIR_ACCESS (FILE_LIST_DIRECTORY|FILE_TRAVERSE|FILE_READ_ATTRIBUTES|SYNCHRONIZE)
#define NC_DIRECTORY 1
#define NC_REGULAR 64
#define NC_OPEN 1
#define NC_CREATE 2
#define NC_FILE_BASIC 4
#define NC_FILE_RENAME 10
#define NC_FILE_DISPOSITION 13
#define NC_FILE_RENAME_EX 65
static int nc_fail(int e) { errno=e; return -1; }
static int nc_dos_fail(DWORD e) {
    switch(e) {
    case ERROR_PATH_NOT_FOUND: case ERROR_FILE_NOT_FOUND: return nc_fail(ENOENT);
    case ERROR_DIRECTORY: return nc_fail(ENOTDIR);
    case ERROR_FILE_EXISTS: case ERROR_ALREADY_EXISTS: return nc_fail(EEXIST);
    case ERROR_NOT_SAME_DEVICE: return nc_fail(EXDEV);
    case ERROR_DIR_NOT_EMPTY: return nc_fail(ENOTEMPTY);
    case ERROR_ACCESS_DENIED: return nc_fail(EACCES);
    case ERROR_LOCK_VIOLATION: case ERROR_SHARING_VIOLATION: return nc_fail(EBUSY);
    case ERROR_INVALID_PARAMETER: case ERROR_INVALID_NAME: return nc_fail(EINVAL);
    case ERROR_NOT_SUPPORTED: return nc_fail(ENOTSUP);
    case ERROR_DISK_FULL: return nc_fail(ENOSPC);
    case ERROR_FILENAME_EXCED_RANGE: return nc_fail(ENAMETOOLONG);
    default: return nc_fail(EIO);
    }
}
static int nc_nt_fail(LONG s) {
    NcDos convert=NC_NT(RtlNtStatusToDosError,NcDos);
    return convert?nc_dos_fail(convert(s)):nc_fail(EIO);
}
static int nc_drive(int c) {
    return (c>='a' && c<='z') || (c>='A' && c<='Z');
}
static int nc_leaf(const WCHAR *s) {
    if (!*s || !wcscmp(s,L".") || !wcscmp(s,L"..") || wcspbrk(s,L"\\/:"))
        return nc_fail(EINVAL);
    return wcslen(s)>255 ? nc_fail(ENAMETOOLONG) : 0;
}
static int nc_wide_leaf(WCHAR *out,const char *name) {
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,name,-1,out,256))
        return nc_fail(GetLastError()==ERROR_INSUFFICIENT_BUFFER?ENAMETOOLONG:EILSEQ);
    return nc_leaf(out);
}
/* Lexical panel navigation. Resolve "." using the wide current directory.
 * The synthetic "/" is represented by an empty wide string here only. */
static WCHAR *nc_normal(const char *name) {
    WCHAR *s,*out,*p;
    DWORD i,n=GetCurrentDirectoryW(0,NULL);
    int count;
    if (!name || !*name || !n) { errno=EINVAL; return NULL; }
    count=MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,name,-1,NULL,0);
    if (!count || count>32767) { errno=count?ENAMETOOLONG:EILSEQ; return NULL; }
    out=calloc(n+count+12,sizeof(WCHAR));
    if (!out) { errno=ENOMEM; return NULL; }
    s=out+4;
    if (*name=='/' || *name=='\\') name++;
    else if (!(nc_drive(name[0]) && name[1]==':')) {
        i=GetCurrentDirectoryW(n,s);
        if (!i || i>=n) goto bad;
        if (!wcsncmp(s,L"\\\\?\\",4)) { memmove(s,s+4,(i-3)*sizeof(WCHAR)); i-=4; }
        s+=i; *s++='\\';
    }
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,name,-1,s,count)) goto bad;
    s=out+4;
    for (p=s;*p;p++) if (*p=='/') *p='\\';
    if (*s=='\\') goto bad; /* UNC/device names are outside this namespace */
    i=0;
    while (*s) {
        p=wcschr(s,'\\');
        if (p) *p=0;
        if (!*s || !wcscmp(s,L".")) { /* no change */ }
        else if (!wcscmp(s,L"..")) {
            if (i<=7) i=0;
            else {
                while (i>7 && out[i-1]!='\\') i--;
                if (i>7) i--;
            }
        } else if (!i) {
            if (!nc_drive(*s) || s[1]!=':' || s[2]) goto bad;
            out[0]='\\'; out[1]='\\'; out[2]='?'; out[3]='\\';
            out[4]=(*s & ~32); out[5]=':'; out[6]='\\'; i=7;
        } else {
            size_t len=wcslen(s);
            if (nc_leaf(s)<0) { free(out); return NULL; }
            if (i>7) out[i++]='\\';
            memmove(out+i,s,len*sizeof(WCHAR)); i+=(DWORD)len;
        }
        if (!p) break;
        s=p+1;
    }
    if (i>=32767) { free(out); errno=ENAMETOOLONG; return NULL; }
    out[i]=0;
    return out;
bad:
    free(out); errno=EINVAL; return NULL;
}
static WCHAR *nc_win_path(const char *name) {
    WCHAR *s=nc_normal(name);
    if (s && !*s) { free(s); errno=ENODEV; return NULL; }
    return s;
}
static char *nc_realpath(const char *name,void *unused) {
    WCHAR *w=nc_normal(name);
    char *s;
    int n;
    (void)unused;
    if (!w) return NULL;
    if (!*w) { free(w); return _strdup("/"); }
    if (!w[7]) w[6]=0;
    for (n=3;w[n];n++) if (w[n]=='\\') w[n]='/';
    n=WideCharToMultiByte(CP_UTF8,0x80,w+3,-1,NULL,0,NULL,NULL);
    if (!n) { free(w); errno=EILSEQ; return NULL; }
    s=malloc(n);
    if (s) WideCharToMultiByte(CP_UTF8,0x80,w+3,-1,s,n,NULL,NULL);
    else errno=ENOMEM;
    free(w);
    return s;
}
static int nc_inspect(HANDLE h,BY_HANDLE_FILE_INFORMATION *b) {
    if (!GetFileInformationByHandle(h,b)) return nc_dos_fail(GetLastError());
    if (b->dwFileAttributes & FILE_ATTRIBUTE_REPARSE_POINT) return nc_fail(ELOOP);
    return 0;
}
static HANDLE nc_child(HANDLE parent,WCHAR *name,DWORD access,int kind,int disposition) {
    NcCreate create=NC_NT(NtCreateFile,NcCreate);
    NcName str;
    NcObject obj={0};
    NcIos io;
    HANDLE h=NULL;
    BY_HANDLE_FILE_INFORMATION b;
    LONG status;
    if (!create) { errno=ENOSYS; return NULL; }
    if (nc_leaf(name)<0) return NULL;
    str.length=(USHORT)(2*wcslen(name)); str.capacity=str.length+2; str.data=name;
    obj.size=sizeof obj; obj.root=parent; obj.name=&str; obj.attributes=0x40; /* OBJ_CASE_INSENSITIVE */
    /* FILE_OPEN_REPARSE_POINT | FILE_SYNCHRONOUS_IO_NONALERT */
    status=create(&h,access|FILE_READ_ATTRIBUTES|SYNCHRONIZE,&obj,&io,NULL,0,NC_SHARE,
                  disposition,kind|0x200020,NULL,0);
    if (status<0) { nc_nt_fail(status); return NULL; }
    if (nc_inspect(h,&b)<0) { CloseHandle(h); return NULL; }
    return h;
}
static HANDLE nc_walk(WCHAR *path) {
    HANDLE h,child;
    WCHAR save=path[7], *s=path+7, *p;
    BY_HANDLE_FILE_INFORMATION b;
    path[7]=0;
    h=CreateFileW(path,NC_DIR_ACCESS,NC_SHARE,NULL,OPEN_EXISTING,
                  FILE_FLAG_BACKUP_SEMANTICS|FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    path[7]=save;
    if (h==INVALID_HANDLE_VALUE) { nc_dos_fail(GetLastError()); return NULL; }
    if (nc_inspect(h,&b)<0) { CloseHandle(h); return NULL; }
    while (*s) {
        p=wcschr(s,'\\');
        if (p) *p=0;
        child=nc_child(h,s,NC_DIR_ACCESS,NC_DIRECTORY,NC_OPEN);
        CloseHandle(h);
        if (p) *p='\\';
        if (!child) return NULL;
        h=child;
        if (!p) break;
        s=p+1;
    }
    return h;
}
/* Used only by ancestor checks. Validate that the parent found by name
 * still contains this exact directory. A drive is its own parent here. */
static HANDLE nc_parent(HANDLE h) {
    NcFinal final=(NcFinal)GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"GetFinalPathNameByHandleW");
    BY_HANDLE_FILE_INFORMATION a,b;
    WCHAR *s,*tail;
    DWORD n,k;
    HANDLE parent=NULL,check;
    if (!final) { errno=ENOSYS; return NULL; }
    n=final(h,NULL,0,0);
    if (!n) { nc_dos_fail(GetLastError()); return NULL; }
    s=calloc(n+1,sizeof(WCHAR));
    if (!s) { errno=ENOMEM; return NULL; }
    k=final(h,s,n,0);
    if (k<7 || k>=n || wcsncmp(s,L"\\\\?\\",4) || !nc_drive(s[4]) || s[5]!=':' || s[6]!='\\')
        goto stale;
    if (k==7) {
        if (!DuplicateHandle(GetCurrentProcess(),h,GetCurrentProcess(),&parent,0,FALSE,DUPLICATE_SAME_ACCESS))
            goto stale;
    } else {
        WCHAR leaf[256];
        tail=wcsrchr(s,'\\');
        if (nc_leaf(tail+1)<0) goto stale;
        wcscpy(leaf,tail+1);
        if (tail==s+6) s[7]=0; else *tail=0;
        parent=nc_walk(s);
        if (!parent) goto stale;
        check=nc_child(parent,leaf,0,NC_DIRECTORY,NC_OPEN);
        if (!check) goto stale;
        k=nc_inspect(h,&a)==0 && nc_inspect(check,&b)==0 &&
          a.dwVolumeSerialNumber==b.dwVolumeSerialNumber &&
          a.nFileIndexHigh==b.nFileIndexHigh && a.nFileIndexLow==b.nFileIndexLow;
        CloseHandle(check);
        if (!k) goto stale;
    }
    free(s);
    return parent;
stale:
    if (parent) CloseHandle(parent);
    free(s);
    errno=ESTALE;
    return NULL;
}
static HANDLE nc_handle(int fd) {
    if (fd<0 || fd==NC_DRIVES) { errno=EBADF; return NULL; }
    return (HANDLE)_get_osfhandle(fd);
}
static int nc_fd(HANDLE h,int flags) {
    int fd;
    if (!h) return -1;
    fd=_open_osfhandle((intptr_t)h,_O_BINARY|_O_NOINHERIT|(flags&_O_ACCMODE));
    if (fd<0) CloseHandle(h);
    return fd;
}
static int nc_openat(int dir,const char *name,int flags,...) {
    HANDLE h;
    WCHAR leaf[256];
    int kind=(flags&O_DIRECTORY)?NC_DIRECTORY:NC_REGULAR;
    int create=(flags&(O_CREAT|O_EXCL))==(O_CREAT|O_EXCL);
    if (flags & ~(O_DIRECTORY|O_CLOEXEC|O_NONBLOCK|O_NOFOLLOW|O_CREAT|O_EXCL|O_WRONLY))
        return nc_fail(ENOTSUP);
    if ((flags&O_CREAT) && !create) return nc_fail(ENOTSUP);
    if (dir==AT_FDCWD || dir==NC_DRIVES) {
        WCHAR *path;
        if (kind!=NC_DIRECTORY || create) return nc_fail(ENOTSUP);
        if (dir==NC_DRIVES && !(nc_drive(*name) && name[1]==':' && !name[2])) return nc_fail(EINVAL);
        path=nc_normal(name);
        if (!path) return -1;
        if (!*path) { free(path); return NC_DRIVES; }
        h=nc_walk(path);
        free(path);
    } else if (kind==NC_DIRECTORY && !strcmp(name,"..") && !create) {
        h=nc_parent(nc_handle(dir));
    } else {
        DWORD access=(kind==NC_DIRECTORY)?NC_DIR_ACCESS:((flags&O_WRONLY)?GENERIC_WRITE:GENERIC_READ);
        if (nc_wide_leaf(leaf,name)<0) return -1;
        h=nc_child(nc_handle(dir),leaf,access,kind,create?NC_CREATE:NC_OPEN);
    }
    return nc_fd(h,flags);
}
static int nc_close(int fd) { return fd==NC_DRIVES?0:_close(fd); }
static int nc_dup(int fd,int cmd,int start) {
    HANDLE copy;
    if (cmd!=F_DUPFD_CLOEXEC || start) return nc_fail(ENOTSUP);
    if (fd==NC_DRIVES) return fd;
    if (!DuplicateHandle(GetCurrentProcess(),nc_handle(fd),GetCurrentProcess(),&copy,0,FALSE,DUPLICATE_SAME_ACCESS))
        return nc_dos_fail(GetLastError());
    return nc_fd(copy,O_RDONLY);
}
static int nc_pread(int fd,void *data,unsigned size,long long offset) {
    /* Commander owns its synchronous input descriptor on the UI thread. */
    long long old=_lseeki64(fd,0,SEEK_CUR);
    int n,saved;
    if (old<0 || _lseeki64(fd,offset,SEEK_SET)<0) return -1;
    n=_read(fd,data,size); saved=errno;
    if (_lseeki64(fd,old,SEEK_SET)<0) return -1;
    errno=saved;
    return n;
}
static void nc_time(struct timespec *t,LARGE_INTEGER v) {
    t->tv_sec=v.QuadPart/10000000LL-11644473600LL;
    t->tv_nsec=(long)(v.QuadPart%10000000LL)*100;
}
static int nc_hstat(HANDLE h,CmdFsStat *out) {
    NcInfo query=NC_NT(NtQueryInformationFile,NcInfo);
    NcBasic basic;
    NcIos io;
    BY_HANDLE_FILE_INFORMATION b;
    LONG status;
    if (!query) return nc_fail(ENOSYS);
    if (nc_inspect(h,&b)<0) return -1;
    status=query(h,&io,&basic,sizeof basic,NC_FILE_BASIC);
    if (status<0) return nc_nt_fail(status);
    out->st_dev=b.dwVolumeSerialNumber;
    out->st_ino=((unsigned long long)b.nFileIndexHigh<<32)|b.nFileIndexLow;
    /* A filesystem without usable file identifiers cannot satisfy the L2
     * identity checks for copying, deletion and editor publication. */
    if (!out->st_ino) return nc_fail(ENOTSUP);
    out->st_size=((long long)b.nFileSizeHigh<<32)|b.nFileSizeLow;
    out->st_mode=(b.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY)?(_S_IFDIR|0777):(_S_IFREG|0666);
    if (b.dwFileAttributes&FILE_ATTRIBUTE_READONLY) out->st_mode&=~0222;
    nc_time(&out->st_ctim,basic.changed);
    nc_time(&out->st_mtim,basic.written);
    return 0;
}
static int nc_atstat(int fd,const char *name,CmdFsStat *out,int flags) {
    WCHAR leaf[256];
    int rc;
    HANDLE h;
    if (flags!=AT_SYMLINK_NOFOLLOW || fd==NC_DRIVES) return nc_fail(ENOTSUP);
    if (nc_wide_leaf(leaf,name)<0) return -1;
    h=nc_child(nc_handle(fd),leaf,0,0,NC_OPEN);
    if (!h) return -1;
    rc=nc_hstat(h,out);
    CloseHandle(h);
    return rc;
}
static int nc_folder_stat(const char *name,CmdFsStat *out) {
    int rc,fd=nc_openat(AT_FDCWD,name,O_DIRECTORY);
    if (fd<0) return -1;
    if (fd==NC_DRIVES) { memset(out,0,sizeof *out); out->st_mode=_S_IFDIR|0555; return 0; }
    rc=nc_hstat(nc_handle(fd),out);
    nc_close(fd);
    return rc;
}
static int nc_set(HANDLE h,ULONG kind,void *data,ULONG size) {
    NcInfo set=NC_NT(NtSetInformationFile,NcInfo);
    NcIos io;
    LONG status;
    if (!set) return nc_fail(ENOSYS);
    status=set(h,&io,data,size,kind);
    /* Older kernels reject class 65. Retry only an unsupported operation,
       using the same source handle, parent and leaf. Never retry a sharing
       or access error. Class 10 uses a BOOLEAN instead of the flags word. */
    if (kind==NC_FILE_RENAME_EX &&
        (status==(LONG)0xc0000003 /* INVALID_INFO_CLASS */ ||
         status==(LONG)0xc0000002 /* NOT_IMPLEMENTED */ ||
         status==(LONG)0xc00000bb /* NOT_SUPPORTED */)) {
        ((NcRename *)data)->flags=1;
        status=set(h,&io,data,size,NC_FILE_RENAME);
    }
    return status<0?nc_nt_fail(status):0;
}
static int nc_mode(int fd,unsigned mode) {
    /* These are the only bits exposed by nc_hstat for regular files.
     * Access control remains the inherited Windows ACL. */
    NcBasic info={0};
    if ((mode&0777)==0666) return 0; /* a newly created file is writable */
    if ((mode&0777)!=0444) return nc_fail(ENOTSUP);
    info.attributes=FILE_ATTRIBUTE_READONLY;
    return nc_set(nc_handle(fd),NC_FILE_BASIC,&info,sizeof info);
}
static int nc_make(int dir,const char *name) {
    WCHAR leaf[256];
    HANDLE h;
    if (dir==NC_DRIVES) return nc_fail(EACCES);
    if (nc_wide_leaf(leaf,name)<0) return -1;
    h=nc_child(nc_handle(dir),leaf,NC_DIR_ACCESS,NC_DIRECTORY,NC_CREATE);
    if (!h) return -1;
    CloseHandle(h);
    return 0;
}
static int nc_remove(int dir,const char *name,int flags) {
    WCHAR leaf[256];
    HANDLE h;
    BOOLEAN remove=TRUE;
    int result;
    if (dir==NC_DRIVES) return nc_fail(EACCES);
    if (flags && flags!=AT_REMOVEDIR) return nc_fail(EINVAL);
    if (nc_wide_leaf(leaf,name)<0) return -1;
    h=nc_child(nc_handle(dir),leaf,DELETE,flags?NC_DIRECTORY:NC_REGULAR,NC_OPEN);
    if (!h) return -1;
    result=nc_set(h,NC_FILE_DISPOSITION,&remove,sizeof remove);
    CloseHandle(h);
    return result;
}
static int nc_move(int src,const char *from,int dst,const char *to,int replace) {
    NcRename info={0};
    WCHAR leaf[256];
    HANDLE h;
    int result;
    if (src==NC_DRIVES || dst==NC_DRIVES) return nc_fail(EACCES);
    if (nc_wide_leaf(leaf,from)<0 || nc_wide_leaf(info.name,to)<0) return -1;
    info.root=nc_handle(dst);
    info.length=(ULONG)wcslen(info.name)*sizeof(WCHAR);
    /* Only the editor explicitly requests replacement. Require a regular
     * target and prefer POSIX semantics for an open text document.
     * Never emulate a rename by deleting the destination. */
    if (replace) {
        CmdFsStat existing;
        if (nc_atstat(dst,to,&existing,AT_SYMLINK_NOFOLLOW)<0) return -1;
        if (!S_ISREG(existing.st_mode)) return nc_fail(EISDIR);
        info.flags=3; /* FILE_RENAME_REPLACE_IF_EXISTS | FILE_RENAME_POSIX_SEMANTICS */
    }
    h=nc_child(nc_handle(src),leaf,DELETE,replace?NC_REGULAR:0,NC_OPEN);
    if (!h) return -1;
    result=nc_set(h,replace?NC_FILE_RENAME_EX:NC_FILE_RENAME,&info,sizeof info);
    CloseHandle(h);
    return result;
}

struct nc_win_dir {
    int fd, first;
    DWORD drives;
    struct dirent row;
};
static DIR *nc_fdopendir(int fd) {
    DIR *d;
    if (fd<0) { errno=EBADF; return NULL; }
    d=calloc(1,sizeof *d);
    if (!d) { errno=ENOMEM; return NULL; }
    d->fd=fd; d->first=1;
    if (fd==NC_DRIVES) {
        d->drives=GetLogicalDrives();
        if (!d->drives) { free(d); errno=EIO; return NULL; }
    }
    return d;
}
static DIR *nc_opendir(const char *path) {
    int fd=nc_openat(AT_FDCWD,path,O_DIRECTORY);
    DIR *d;
    if (fd<0) return NULL;
    d=nc_fdopendir(fd);
    if (!d) nc_close(fd);
    return d;
}
static int nc_closedir(DIR *d) {
    int rc=nc_close(d->fd);
    free(d);
    return rc;
}
static struct dirent *nc_readdir(DIR *d) {
    NcQueryDir query=NC_NT(NtQueryDirectoryFile,NcQueryDir);
    struct dirent *e=&d->row;
    NcRow item;
    NcIos io;
    LONG status;
    int n;
    if (d->fd==NC_DRIVES) {
        for (n=0;n<26;n++) if (d->drives&(1UL<<n)) {
            d->drives&=~(1UL<<n);
            e->d_name[0]='A'+n; e->d_name[1]=':'; e->d_name[2]=0;
            e->d_type=DT_DIR;
            return e;
        }
        errno=0;
        return NULL;
    }
    if (d->first==1) {
        d->first=2;
        strcpy(e->d_name,".."); e->d_type=DT_DIR;
        return e;
    }
    if (!query) { errno=ENOSYS; return NULL; }
    for (;;) {
        status=query(nc_handle(d->fd),NULL,NULL,NULL,&io,&item,sizeof item,1,TRUE,NULL,d->first!=0);
        d->first=0;
        if ((ULONG)status==0x80000006 || (ULONG)status==0xc000000f) { errno=0; return NULL; }
        if (status<0) { nc_nt_fail(status); return NULL; }
        if (!item.length || item.length>510 || item.length%2) { errno=EIO; return NULL; }
        n=WideCharToMultiByte(CP_UTF8,0x80,item.name,item.length/2,
                              e->d_name,sizeof e->d_name-1,NULL,NULL);
        if (!n) { errno=EILSEQ; return NULL; }
        e->d_name[n]=0;
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        e->d_type=(item.attributes&FILE_ATTRIBUTE_REPARSE_POINT)?DT_LNK:
                  ((item.attributes&FILE_ATTRIBUTE_DIRECTORY)?DT_DIR:DT_REG);
        return e;
    }
}
static int nc_scan(const char *name,void *result) {
    struct dirent *entry,**items=NULL,**grown;
    int count=0,capacity=0,e;
    DIR *d=nc_opendir(name);
    if (!d) return -1;
    while ((entry=nc_readdir(d))!=NULL) {
        if (count==capacity) {
            if (capacity>=0x40000000) { errno=ENOMEM; break; }
            capacity=capacity?capacity*2:32;
            grown=realloc(items,(size_t)capacity*sizeof(*items));
            if (!grown) { errno=ENOMEM; break; }
            items=grown;
        }
        items[count]=malloc(sizeof *entry);
        if (!items[count]) { errno=ENOMEM; break; }
        memcpy(items[count++],entry,sizeof *entry);
    }
    e=errno;
    nc_closedir(d);
    if (e) {
        while (count) free(items[--count]);
        free(items);
        return nc_fail(e);
    }
    *(struct dirent ***)result=items;
    return count;
}
/* Only the subset actually used by the Commander modules. */
#define realpath(name,out) nc_realpath(name,out)
#define scandir(name,out,filter,sort) nc_scan(name,out)
#define opendir(path) nc_opendir(path)
#define fdopendir(fd) nc_fdopendir(fd)
#define readdir(d) nc_readdir((DIR*)(d))
#define closedir(d) nc_closedir((DIR*)(d))
#define dirfd(d) (((DIR*)(d))->fd)
#define stat(name,out) nc_folder_stat(name,out)
#define fstat(fd,out) nc_hstat(nc_handle(fd),out)
#define fstatat(fd,name,out,flags) nc_atstat(fd,name,out,flags)
#define open(name,flags) nc_openat(AT_FDCWD,name,flags)
#define openat(...) nc_openat(__VA_ARGS__)
#define close(fd) nc_close(fd)
#define pread(fd,b,n,pos) nc_pread(fd,b,n,pos)
#define fcntl(fd,cmd,from) nc_dup(fd,cmd,from)
#define fchmod(fd,mode) nc_mode(fd,mode)
#define fsync(fd) _commit(fd)
#define mkdirat(fd,name,mode) nc_make(fd,name)
#define unlinkat(fd,name,flags) nc_remove(fd,name,flags)
#define nc_rename_exclusive(a,b,c,d) nc_move(a,b,c,d,0)
#define renameat(a,b,c,d) nc_move(a,b,c,d,1)
#define linkat(a,b,c,d,e) nc_fail(ENOTSUP)
#define readlinkat(a,b,c,d) nc_fail(ENOTSUP)
#define symlinkat(a,b,c) nc_fail(ENOTSUP)
#endif
