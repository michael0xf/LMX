#ifndef NC_SHARE_WIN_H
#define NC_SHARE_WIN_H
#include <windows.h>
#include <wchar.h>
#ifndef WC_ERR_INVALID_CHARS
#define WC_ERR_INVALID_CHARS 0x80
#endif

/* Pin the path while it is in use. Every ancestor stays open without
 * FILE_SHARE_DELETE. Only the last component is ever opened at a time,
 * with OPEN_REPARSE_POINT. No UNC, device namespace or 8.3 aliases. */
typedef struct {
    WCHAR path[MAX_PATH];
    HANDLE held[MAX_PATH];
    int n;
    NcsMark mark;
} NcsDir;
typedef struct {
    HANDLE h;
    NcsMark parent;
    char name[48];
    uint64_t keep;
    NcsMark interrupted;
} NcsTemp;
static int ncs_info(HANDLE h,NcsMark *m) {
    BY_HANDLE_FILE_INFORMATION i;
    if (GetFileType(h)!=FILE_TYPE_DISK || !GetFileInformationByHandle(h,&i) ||
        (i.dwFileAttributes&FILE_ATTRIBUTE_REPARSE_POINT)) return -1;
    int dir=!!(i.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY);
    uint64_t size=((uint64_t)i.nFileSizeHigh<<32)|i.nFileSizeLow;
    if (!dir && (size>NCS_MAX || i.nNumberOfLinks!=1)) return -1;
    *m=(NcsMark){i.dwVolumeSerialNumber,((uint64_t)i.nFileIndexHigh<<32)|i.nFileIndexLow,
        size,i.ftLastWriteTime.dwHighDateTime,i.ftLastWriteTime.dwLowDateTime,
        i.ftCreationTime.dwHighDateTime,i.ftCreationTime.dwLowDateTime,dir};
    return 1;
}
static int ncs_wide(const char *name,WCHAR *w) {
    return MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,name,-1,w,MAX_PATH)>0;
}
static int ncs_join(NcsDir *d,const char *name,WCHAR *out) {
    WCHAR part[MAX_PATH];
    if (!ncs_wide(name,part)) return 0;
    size_t n=wcslen(d->path),m=wcslen(part);
    if (n+m+2>MAX_PATH) return 0;
    memcpy(out,d->path,n*sizeof *out);
    if (n>3) out[n++]=L'\\';
    memcpy(out+n,part,(m+1)*sizeof *out);
    return 1;
}
static HANDLE ncs_handle(const WCHAR *path,DWORD rights) {
    return CreateFileW(path,FILE_READ_ATTRIBUTES|rights,FILE_SHARE_READ|FILE_SHARE_WRITE,
                       NULL,OPEN_EXISTING,FILE_FLAG_BACKUP_SEMANTICS|FILE_FLAG_OPEN_REPARSE_POINT,NULL);
}
static int ncs_actual(const WCHAR *path) {
    WIN32_FIND_DATAW data;
    HANDLE list=FindFirstFileW(path,&data);
    if (list==INVALID_HANDLE_VALUE) return GetLastError()==ERROR_FILE_NOT_FOUND?0:-1;
    FindClose(list);
    const WCHAR *name=wcsrchr(path,L'\\');
    return name && !wcscmp(name+1,data.cFileName) ? 1 : -1;
}
static int ncs_hold(NcsDir *d,const WCHAR *path) {
    HANDLE h=ncs_handle(path,FILE_TRAVERSE);
    if (h==INVALID_HANDLE_VALUE) return 0;
    if (ncs_info(h,&d->mark)!=1 || !d->mark.directory || d->n==MAX_PATH) {
        CloseHandle(h);
        return 0;
    }
    d->held[d->n++]=h;
    wcscpy(d->path,path);
    return 1;
}
static void ncs_close(NcsDir *d) {
    while (d->n) CloseHandle(d->held[--d->n]);
}
static int ncs_enter(NcsDir *d,const char *leaf) {
    WCHAR path[MAX_PATH];
    return ncs_join(d,leaf,path) && ncs_actual(path)==1 && ncs_hold(d,path);
}
static int ncs_root(NcsDir *d,const char *root) {
    WCHAR path[MAX_PATH];
    d->n=0;
    if (!ncs_wide(root,path)) return 0;
    for (int i=0;path[i];++i) if (path[i]==L'/') path[i]=L'\\';
    if (wcslen(path)<3 || path[1]!=L':' || path[2]!=L'\\' ||
        !((path[0]>=L'A' && path[0]<=L'Z') || (path[0]>=L'a' && path[0]<=L'z'))) return 0;
    WCHAR drive[4]={path[0],L':',L'\\',0};
    if (GetDriveTypeW(drive)!=DRIVE_FIXED || !ncs_hold(d,drive)) return 0;
    WCHAR *p=path+3;
    while (*p) {
        WCHAR *q=wcschr(p,L'\\');
        if (q) *q=0;
        size_t n=wcslen(p);
        if (!n || p[n-1]==L'.' || p[n-1]==L' ' || wcspbrk(p,L":*?\"<>|") || !ncs_hold(d,path)) {
            ncs_close(d);
            return 0;
        }
        if (!q) break;
        *q=L'\\'; p=q+1;
    }
    return 1;
}
static int ncs_stat(NcsDir *d,const char *name,NcsMark *m) {
    WCHAR path[MAX_PATH];
    if (!ncs_join(d,name,path)) return -1;
    int found=ncs_actual(path);
    if (found!=1) return found;
    HANDLE h=ncs_handle(path,0);
    if (h==INVALID_HANDLE_VALUE) return -1;
    int status=ncs_info(h,m);
    CloseHandle(h);
    return status;
}
static int ncs_scan(NcsDir *d,NcsList *page) {
    WCHAR path[MAX_PATH];
    WIN32_FIND_DATAW data;
    if (!ncs_join(d,"*",path)) return 0;
    HANDLE list=FindFirstFileW(path,&data);
    if (list==INVALID_HANDLE_VALUE) return GetLastError()==ERROR_FILE_NOT_FOUND;
    int ok=1;
    do {
        char name[256];
        NcsMark m;
        if (!WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,data.cFileName,-1,
                                 name,sizeof name,NULL,NULL) ||
            !ncs_name(name) || ncs_stat(d,name,&m)!=1) continue;
        int res=ncs_entry(page,name,&m);
        if (res<=0) { ok=res==0; FindClose(list); return ok; }
    } while (FindNextFileW(list,&data));
    ok=GetLastError()==ERROR_NO_MORE_FILES;
    FindClose(list);
    return ok;
}
static int ncs_load(NcsDir *d,const char *leaf,const NcsMark *expected,long long offset,
                    unsigned char *bytes,size_t n) {
    WCHAR path[MAX_PATH];
    if (!ncs_join(d,leaf,path)) return 0;
    HANDLE h=ncs_handle(path,GENERIC_READ);
    if (h==INVALID_HANDLE_VALUE) return 0;
    NcsMark m;
    LARGE_INTEGER pos;
    pos.QuadPart=offset;
    DWORD got;
    int ok=ncs_info(h,&m)==1 && !memcmp(&m,expected,sizeof m) &&
           SetFilePointerEx(h,pos,NULL,FILE_BEGIN) && ReadFile(h,bytes,(DWORD)n,&got,NULL) &&
           got==n && ncs_info(h,&m)==1 && !memcmp(&m,expected,sizeof m);
    CloseHandle(h);
    return ok;
}
static int ncs_mkdir(NcsDir *d,const char *name) {
    WCHAR path[MAX_PATH];
    return ncs_join(d,name,path) && CreateDirectoryW(path,NULL);
}
/* FileRenameInfo=3, FileDispositionInfo=4. The compact Win32 headers
 * lack both the function and the structures. The ABI is available on Vista+. */
static int ncs_change(HANDLE h,int mode,void *buf,DWORD size) {
    typedef BOOL (WINAPI *SetInfo)(HANDLE,int,void *,DWORD);
    SetInfo set=(SetInfo)GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"SetFileInformationByHandle");
    return set && set(h,mode,buf,size);
}
static int ncs_unlink(HANDLE h) {
    BOOL remove=TRUE;
    return ncs_change(h,4,&remove,sizeof remove);
}
static int ncs_delete(NcsDir *d,const char *name,const NcsMark *m) {
    WCHAR path[MAX_PATH];
    if (!ncs_join(d,name,path)) return 0;
    HANDLE h=ncs_handle(path,DELETE);
    if (h==INVALID_HANDLE_VALUE) return 0;
    NcsMark current;
    int ok=ncs_info(h,&current)==1 && !memcmp(m,&current,sizeof current) && ncs_unlink(h);
    CloseHandle(h);
    return ok;
}
static int ncs_relocate(HANDLE h,NcsDir *d,const char *name,int replace) {
    struct { DWORD replace; HANDLE root; DWORD bytes; WCHAR path[MAX_PATH]; } r={0};
    if (!ncs_join(d,name,r.path)) return 0;
    r.replace=replace;
    r.bytes=(DWORD)(wcslen(r.path)*sizeof(WCHAR));
    return ncs_change(h,3,&r,sizeof r);
}
static int ncs_move(NcsDir *src,const char *from,NcsDir *dst,const char *to) {
    WCHAR path[MAX_PATH];
    if (!ncs_join(src,from,path)) return 0;
    HANDLE h=ncs_handle(path,DELETE);
    if (h==INVALID_HANDLE_VALUE) return 0;
    NcsMark m;
    int ok=ncs_info(h,&m)==1 && ncs_relocate(h,dst,to,0);
    CloseHandle(h);
    return ok;
}
/* The complete hidden basename is supplied by the owner journal. */
static int ncs_temp_name(const char *name) {
    return name && !strncmp(name,".lmx-part-",10) && strlen(name)==42 &&
           strspn(name+10,"0123456789abcdef")==32;
}
static void ncs_temp_close(NcsTemp *t) {
    if (t->h!=INVALID_HANDLE_VALUE) CloseHandle(t->h);
    t->h=INVALID_HANDLE_VALUE;
}
static int ncs_stage(NcsTemp *t,NcsDir *d,const char *name) {
    WCHAR path[MAX_PATH];
    t->h=INVALID_HANDLE_VALUE;
    t->keep=t->interrupted.size=0;
    if (!ncs_temp_name(name) || !ncs_join(d,name,path)) return 0;
    t->parent=d->mark;
    memmove(t->name,name,43);
    t->h=CreateFileW(path,GENERIC_READ|GENERIC_WRITE|DELETE,0,NULL,CREATE_NEW,
                     FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    return t->h!=INVALID_HANDLE_VALUE;
}
static int ncs_temp_mark(NcsTemp *t,NcsMark *m) {
    return ncs_info(t->h,m)==1 && !m->directory;
}
static int ncs_temp_sync(NcsTemp *t) {
    return FlushFileBuffers(t->h)!=0;
}
static int ncs_seek_temp(NcsTemp *t,long long offset) {
    LARGE_INTEGER p;
    p.QuadPart=offset;
    return SetFilePointerEx(t->h,p,NULL,FILE_BEGIN)!=0;
}
/* OPEN_EXISTING with no sharing pins this specific file. Never follow a
 * reparse point or resume via an 8.3 alias, a hard link or a directory. */
static int ncs_reopen(NcsTemp *t,NcsDir *d,const char *name,const NcsMark *expected,
                      size_t slack) {
    WCHAR path[MAX_PATH];
    NcsMark m;
    t->h=INVALID_HANDLE_VALUE;
    if (!ncs_temp_name(name) || !expected || expected->directory ||
        !ncs_join(d,name,path) || ncs_actual(path)!=1) return 0;
    t->h=CreateFileW(path,GENERIC_READ|GENERIC_WRITE|DELETE,0,NULL,OPEN_EXISTING,
                     FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    if (t->h==INVALID_HANDLE_VALUE) return 0;
    if (!ncs_temp_mark(t,&m) || !m.inode || !ncs_same(&m,expected) ||
        m.size<expected->size || m.size-expected->size>slack ||
        ncs_actual(path)!=1 || !ncs_seek_temp(t,m.size)) {
        ncs_temp_close(t);
        return 0;
    }
    t->parent=d->mark;
    memmove(t->name,name,43);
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
    NcsMark m;
    DWORD got=0;
    if (offset<0 || n>NCS_CHUNK || !ncs_temp_mark(t,&m) ||
        (uint64_t)offset+n>m.size || !ncs_seek_temp(t,offset)) return 0;
    int ok=!n || (ReadFile(t->h,buf,(DWORD)n,&got,NULL) && got==n);
    return ncs_seek_temp(t,m.size) && ok;
}
static int ncs_temp_truncate(NcsTemp *t,long long n) {
    NcsMark m;
    if (n<0 || (uint64_t)n!=t->keep || t->interrupted.size<=t->keep ||
        !ncs_temp_mark(t,&m) || memcmp(&m,&t->interrupted,sizeof m) ||
        !ncs_seek_temp(t,n) || !SetEndOfFile(t->h)) return 0;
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
static int ncs_part(NcsTemp *t,const unsigned char *bytes,size_t n,long long offset) {
    NcsMark m;
    DWORD done;
    return ncs_temp_mark(t,&m) && m.size==(uint64_t)offset && ncs_seek_temp(t,offset) &&
           WriteFile(t->h,bytes,(DWORD)n,&done,NULL) && done==n;
}
static void ncs_drop(NcsTemp *t) {
    if (t->h!=INVALID_HANDLE_VALUE) ncs_unlink(t->h);
    ncs_temp_close(t);
}
static int ncs_publish(NcsTemp *t,NcsDir *d,const char *name,int replace) {
    if (!ncs_same(&d->mark,&t->parent) || !FlushFileBuffers(t->h) ||
        !ncs_relocate(t->h,d,name,replace)) return 0;
    ncs_temp_close(t);
    return 1;
}
#endif
