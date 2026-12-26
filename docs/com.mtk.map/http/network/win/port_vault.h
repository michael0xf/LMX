#ifndef LMX_WIN_VAULT_H
#define LMX_WIN_VAULT_H
#include <port_tree_client.h>
#include <port_tree_keys.h>
#include <stdint.h>

/* One MixVault instance. Slots 0/1 hold private directories and the
   non-inheritable writer locks. Slots 2/3 are the log and marker, 4 is an immutable page. */
typedef struct {
    WCHAR path[MAX_PATH];
    MixPinDir *pin;
    HANDLE lock;
} VaultDir;
static VaultDir mv_dirs[2];
static HANDLE mv_files[5];

static size_t mv_length(const char *p,size_t n) {
    size_t i=0;
    while (i<n && p[i]) ++i;
    return i;
}
static char *mv_env(int i) {
    static char paths[2][4*MAX_PATH];
    WCHAR path[MAX_PATH];
    SetLastError(ERROR_SUCCESS);
    DWORD n=GetEnvironmentVariableW(i?L"LMX_TREE_JOURNAL_DATA":L"LMX_TREE_JOURNAL_KEYS",path,MAX_PATH);
    if (!n) return GetLastError()==ERROR_ENVVAR_NOT_FOUND?NULL:"";
    if (n>=MAX_PATH || !WideCharToMultiByte(CP_UTF8,0,path,-1,paths[i],sizeof paths[i],NULL,NULL)) return "";
    return paths[i];
}
static int mv_path(int dir,const char *leaf,WCHAR *out) {
    VaultDir *v=&mv_dirs[dir];
    if (!v->pin || !mix_pin_check(v->pin,v->pin->folder,1)) return 0;
    size_t n=wcslen(v->path);
    if (n+strlen(leaf)+2>MAX_PATH || strpbrk(leaf,"/\\:")) return 0;
    memcpy(out,v->path,n*sizeof *out);
    out[n++]=L'\\';
    while (*leaf) out[n++]=(WCHAR)*leaf++;
    out[n]=0;
    return 1;
}
static HANDLE mv_handle(int dir,const char *leaf,DWORD access,DWORD share,DWORD mode) {
    WCHAR path[MAX_PATH];
    if (!mv_path(dir,leaf,path)) return NULL;
    MixPinDir *pin=mv_dirs[dir].pin;
    SECURITY_ATTRIBUTES sa={sizeof sa,&pin->sd,FALSE};
    HANDLE h=CreateFileW(path,access|GENERIC_READ,share,&sa,mode,
                         FILE_FLAG_OPEN_REPARSE_POINT|FILE_FLAG_WRITE_THROUGH,NULL);
    if (h==INVALID_HANDLE_VALUE) return NULL;
    if (mix_pin_check(pin,h,0)) return h;
    CloseHandle(h);
    return NULL;
}
static int mv_close(int fd) {
    if (fd<2) {
        VaultDir *v=&mv_dirs[fd];
        if (v->lock) CloseHandle(v->lock);
        lmx_pins_close(v->pin);
        memset(v,0,sizeof *v);
        return 0;
    }
    HANDLE h=mv_files[fd];
    mv_files[fd]=NULL;
    return CloseHandle(h)?0:-1;
}
static int mv_lock(const char *path,int dir,int fresh) {
    VaultDir *v=&mv_dirs[dir];
    if (!path || !MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,path,-1,v->path,MAX_PATH)) return -1;
    v->pin=lmx_pins_open(path,fresh);
    if (!v->pin) return -1;
    v->lock=mv_handle(dir,"vault.lock",GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,OPEN_ALWAYS);
    OVERLAPPED pos={0};
    if (v->lock && LockFileEx(v->lock,LOCKFILE_EXCLUSIVE_LOCK|LOCKFILE_FAIL_IMMEDIATELY,0,1,0,&pos))
        return dir;
    mv_close(dir);
    return -1;
}
static int mv_absent(int dir,const char *name) {
    WCHAR path[MAX_PATH];
    return mv_path(dir,name,path) && GetFileAttributesW(path)==INVALID_FILE_ATTRIBUTES &&
           GetLastError()==ERROR_FILE_NOT_FOUND;
}
static int mv_open(int dir,const char *name,int create,int length) {
    int fd=dir?(strlen(name)==58?4:2):3;
    if (mv_files[fd]) return -1;
    HANDLE h=mv_handle(dir,name,(dir||create)?GENERIC_WRITE:0,0,create?CREATE_NEW:OPEN_EXISTING);
    if (!h) return -1;
    BY_HANDLE_FILE_INFORMATION info;
    if (!GetFileInformationByHandle(h,&info) ||
        (length>=0 && (info.nFileSizeHigh || info.nFileSizeLow!=(DWORD)length))) {
        CloseHandle(h);
        return -1;
    }
    mv_files[fd]=h;
    return fd;
}
static int mv_read(int fd,void *buf,int n) {
    DWORD done;
    return ReadFile(mv_files[fd],buf,n,&done,NULL)?(int)done:0;
}
#define mv_out_of_space (GetLastError() == ERROR_DISK_FULL || GetLastError() == ERROR_HANDLE_DISK_FULL)
static int mv_write(int fd,const void *buf,int n) {
    DWORD done;
    return WriteFile(mv_files[fd],buf,n,&done,NULL)?(int)done:0;
}
static int mv_sync(int fd) {
    return FlushFileBuffers(mv_files[fd])?0:-1;
}
static long long mv_seek(int fd,long long offset,int whence) {
    LARGE_INTEGER pos,here;
    pos.QuadPart=offset;
    return SetFilePointerEx(mv_files[fd],pos,&here,whence)?here.QuadPart:-1;
}
static int mv_truncate(int fd,long long n) {
    return mv_seek(fd,n,FILE_BEGIN)==n && SetEndOfFile(mv_files[fd])?0:-1;
}
static int mv_discard(int dir,const char *name) {
    WCHAR path[MAX_PATH];
    if (mv_absent(dir,name)) return 1;
    HANDLE h=mv_handle(dir,name,0,0,OPEN_EXISTING);
    return h && CloseHandle(h) && mv_path(dir,name,path) && DeleteFileW(path);
}
static int mv_publish(int dir) {
    WCHAR from[MAX_PATH],to[MAX_PATH];
    return mv_path(dir,"vault.next",from) && mv_path(dir,"vault.head",to) &&
           MoveFileExW(from,to,MOVEFILE_REPLACE_EXISTING|MOVEFILE_WRITE_THROUGH);
}
/* Exclusive handles prevent rename or replacement of the open log. */
static int mv_named(int dir,int fd,const char *name) {
    (void)name;
    return mix_pin_check(mv_dirs[dir].pin,mv_files[fd],0);
}
/* The marker move itself is write-through. */
#define mv_sync_dir(dir) 0
#define mv_wrapped 1
#define mv_key_store(dir,data) lmx_pins_create(mv_dirs[dir].pin,"vault.key",data)
#define mv_key_load(dir,data) lmx_pins_read(mv_dirs[dir].pin,"vault.key",data)
#endif
