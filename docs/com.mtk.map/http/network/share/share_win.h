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
typedef struct { HANDLE h; NcsMark parent; } NcsTemp;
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
static int ncs_stage(NcsTemp *t,NcsDir *d,const char *name) {
    WCHAR path[MAX_PATH];
    if (!ncs_join(d,name,path)) return 0;
    t->parent=d->mark;
    t->h=CreateFileW(path,GENERIC_READ|GENERIC_WRITE|DELETE,0,NULL,CREATE_NEW,
                     FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    return t->h!=INVALID_HANDLE_VALUE;
}
static int ncs_part(NcsTemp *t,const unsigned char *bytes,size_t n,long long offset) {
    NcsMark m;
    DWORD done;
    return ncs_info(t->h,&m)==1 && m.size==(uint64_t)offset &&
           WriteFile(t->h,bytes,(DWORD)n,&done,NULL) && done==n;
}
static void ncs_drop(NcsTemp *t) {
    ncs_unlink(t->h);
    CloseHandle(t->h);
}
static int ncs_publish(NcsTemp *t,NcsDir *d,const char *name,int replace) {
    if (!ncs_same(&d->mark,&t->parent) || !FlushFileBuffers(t->h) ||
        !ncs_relocate(t->h,d,name,replace)) return 0;
    CloseHandle(t->h);
    return 1;
}
#endif
