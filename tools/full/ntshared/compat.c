/* Additional PE32 host bindings for Full. Baseline NT4 SP6a + Winsock 2.
 * MinGW can emit a direct call or use the import address slot. Keep both
 * forms for archives compiled with different SDK versions. */
#define LMX_EMBEDDED
#define _WIN32_WINNT 0x0400
#define WINVER 0x0400
#include "compact-compat.c"
#include "../native/nt4-lock.h"
#include <stdint.h>
#include <limits.h>
#include <io.h>
#include <sys/stat.h>
#include <string.h>
#include <malloc.h>
#include <locale.h>
#include <share.h>
#include <fcntl.h>
#include <stdarg.h>
#include <shlobj.h>

typedef unsigned long long U64;
U64 nt_cas(volatile U64 *, U64, U64) __asm__("___sync_val_compare_and_swap_8");
U64 nt_cas(volatile U64 *p, U64 from, U64 to) {
    return __sync_val_compare_and_swap(p,from,to);
}

/* Production lwIP hooks: a monotonic wrapping counter, and the collection's
 * existing libsodium provider for randomness. */
extern uint32_t randombytes_random(void);
uint32_t sys_now(void) {return GetTickCount();}
uint32_t lmx_lwip_rand(void) {return randombytes_random();}

IAT(BCryptGenRandom,"@16",nt_bcrypt);
IAT(SystemFunction036,"@8",nt_random);
IAT(AcquireSRWLockExclusive,"@4",nt_lock);
IAT(ReleaseSRWLockExclusive,"@4",nt_unlock);
/* Shared acquisitions can be nested. Negative values count readers, +1 is a writer. */
void WINAPI nt_read_lock(volatile LONG *) __asm__("_AcquireSRWLockShared@4");
void WINAPI nt_read_unlock(volatile LONG *) __asm__("_ReleaseSRWLockShared@4");
void WINAPI nt_read_lock(volatile LONG *p) {
    for (;;) {
        LONG old=*p;
        if (old<=0 && __sync_bool_compare_and_swap(p,old,old-1)) return;
        Sleep(1);
    }
}
void WINAPI nt_read_unlock(volatile LONG *p) { InterlockedIncrement(p); }
IAT(AcquireSRWLockShared,"@4",nt_read_lock);
IAT(ReleaseSRWLockShared,"@4",nt_read_unlock);
IAT(InitializeSRWLock,"@4",init_cv);
IAT(WakeAllConditionVariable,"@4",wake_cv);
static BOOL WINAPI spin_init(CRITICAL_SECTION *p,DWORD spin) {return init_cs(p,spin,0);}
IAT(InitializeCriticalSectionAndSpinCount,"@8",spin_init);
typedef BOOL (WINAPI *init_fn)(void *,void *,void **);
static BOOL WINAPI once(volatile LONG *state, init_fn callback, void *param, void **result) {
    for (;;) {
        LONG old=__sync_val_compare_and_swap(state,0,1);
        if (!old) {
            void *context=NULL;
            if (!callback((void*)state,param,&context)) {
                InterlockedExchange(state,0);
                return FALSE;
            }
            if (result) *result=context;
            InterlockedExchange(state,(LONG)context|2);
            return TRUE;
        }
        if ((old&3)==2) {
            if (result) *result=(void*)(old&~3);
            return TRUE;
        }
        Sleep(1);
    }
}
IAT(InitOnceExecuteOnce,"@16",once);
static BOOL WINAPI nt_size(HANDLE file,LARGE_INTEGER *dest) {
    return lmx_nt4_file_size(file,dest);
}
static BOOL WINAPI nt_seek(HANDLE file,LARGE_INTEGER pos,LARGE_INTEGER *dest,DWORD mode) {
    return lmx_nt4_seek(file,pos,dest,mode);
}
IAT(GetFileSizeEx,"@8",nt_size);
IAT(SetFilePointerEx,"@20",nt_seek);
static BOOL WINAPI nt_switch(void) {Sleep(0);return TRUE;}
IAT(SwitchToThread,"@0",nt_switch);
static BOOL WINAPI nt_module_a(DWORD flags,LPCSTR address,HMODULE *module) {
    if (flags&GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS)
        return containing_image(flags,(LPCWSTR)address,module);
    if (!module || !address) return FALSE;
    *module=GetModuleHandleA(address);
    if (!*module) return FALSE;
    if (!(flags&GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT)) *module=LoadLibraryA(address);
    return *module!=NULL;
}
IAT(GetModuleHandleExA,"@12",nt_module_a);
static BOOL WINAPI nt_memory(MEMORYSTATUSEX *dest) {
    MEMORYSTATUS old={sizeof old};
    if (!dest || dest->dwLength!=sizeof *dest) {SetLastError(ERROR_INVALID_PARAMETER);return FALSE;}
    GlobalMemoryStatus(&old);
    dest->dwMemoryLoad=old.dwMemoryLoad;
    dest->ullTotalPhys=old.dwTotalPhys;dest->ullAvailPhys=old.dwAvailPhys;
    dest->ullTotalPageFile=old.dwTotalPageFile;dest->ullAvailPageFile=old.dwAvailPageFile;
    dest->ullTotalVirtual=old.dwTotalVirtual;dest->ullAvailVirtual=old.dwAvailVirtual;
    dest->ullAvailExtendedVirtual=0;
    return TRUE;
}
IAT(GlobalMemoryStatusEx,"@4",nt_memory);
static BOOL WINAPI nt_version(OSVERSIONINFOEXW *want,DWORD tests,ULONGLONG maskbits) {
    OSVERSIONINFOEXW have={sizeof have};
    if (!GetVersionExW((OSVERSIONINFOW*)&have)) {
        have.dwOSVersionInfoSize=sizeof(OSVERSIONINFOW);
        if (!GetVersionExW((OSVERSIONINFOW*)&have)) return FALSE;
    }
    DWORD a[]={have.dwMinorVersion,have.dwMajorVersion,have.dwBuildNumber,have.dwPlatformId,
               have.wServicePackMinor,have.wServicePackMajor,have.wSuiteMask,have.wProductType};
    DWORD b[]={want->dwMinorVersion,want->dwMajorVersion,want->dwBuildNumber,want->dwPlatformId,
               want->wServicePackMinor,want->wServicePackMajor,want->wSuiteMask,want->wProductType};
    int order[]={1,0,5,4,2,3,6,7};
    BOOL decided=FALSE;
    for (int k=0;k<8;k++) {
        int i=order[k];
        if (!(tests & (1<<i)) || (k<4 && decided)) continue;
        int op=(maskbits>>(3*i))&7;
        if (k<4 && a[i]==b[i] && op!=1) {
            int j=k+1;
            while(j<4 && !(tests & (1<<order[j]))) ++j;
            if (j<4) continue;
        }
        BOOL ok=op==1?a[i]==b[i]:op==2?a[i]>b[i]:op==3?a[i]>=b[i]:op==4?a[i]<b[i]:
                op==5?a[i]<=b[i]:op==6?(a[i]&b[i])==b[i]:op==7?(a[i]&b[i])!=0:FALSE;
        if (!ok) {SetLastError(ERROR_OLD_WIN_VERSION);return FALSE;}
        if (k<4 && a[i]!=b[i]) decided=TRUE;
    }
    return TRUE;
}
IAT(VerifyVersionInfoW,"@16",nt_version);
IAT(getnameinfo,"@28",WspiapiGetNameInfo);
extern const char *evutil_inet_ntop(int,const void *,char *,size_t);
static const char *WINAPI nt_ntop(int family,const void *src,char *dest,size_t n) {
    return evutil_inet_ntop(family,src,dest,n);
}
IAT(inet_ntop,"@16",nt_ntop);

/* WinSock poll used for blocking Redis/MySQL clients. */
struct nt_pollfd { SOCKET fd; short events, revents; };
int WINAPI nt_poll(struct nt_pollfd *,ULONG,int) __asm__("_WSAPoll@12");
int WINAPI nt_poll(struct nt_pollfd *fds,ULONG n,int ms) {
    fd_set rd,wr,ex; FD_ZERO(&rd);FD_ZERO(&wr);FD_ZERO(&ex);
    if(!fds || n>FD_SETSIZE) {WSASetLastError(WSAEINVAL); return SOCKET_ERROR;}
    for(ULONG i=0;i<n;++i){
        fds[i].revents=0;
        if(fds[i].fd==INVALID_SOCKET) continue;
        if(fds[i].events&0x300) FD_SET(fds[i].fd,&rd);
        if(fds[i].events&0x10) FD_SET(fds[i].fd,&wr);
        FD_SET(fds[i].fd,&ex);
    }
    struct timeval tv={ms/1000,(ms%1000)*1000};
    int r=select(0,&rd,&wr,&ex,ms<0?NULL:&tv);
    if(r<=0) return r;
    r=0;
    for(ULONG i=0;i<n;++i){
        if(fds[i].fd==INVALID_SOCKET) continue;
        if(FD_ISSET(fds[i].fd,&rd)) fds[i].revents|=fds[i].events&0x300;
        if(FD_ISSET(fds[i].fd,&wr)) fds[i].revents|=0x10;
        if(FD_ISSET(fds[i].fd,&ex)) fds[i].revents|=1;
        if(fds[i].revents) ++r;
    }
    return r;
}
IAT(WSAPoll,"@12",nt_poll);

/* CRT additions after the VC6 ABI. Keep time_t and errno in the x86 CRT. */
static int nt__access_s(const char *p,int mode) {return _access(p,mode)?errno:0;}
static int nt__sopen_s(int *fd,const char *path,int flags,int share,int mode) {
    if(!fd || !path) return EINVAL;
    *fd=_sopen(path,flags,share,mode);
    return *fd<0?errno:0;
}
static int nt__putenv_s(const char *name,const char *value) {
    if(!name||!*name||!value||strchr(name,'=')) return EINVAL;
    size_t n=strlen(name),m=strlen(value);
    if(n>=SIZE_MAX-m-1) return ERANGE;
    char *entry=malloc(n+m+2);
    if(!entry) return ENOMEM;
    memcpy(entry,name,n);entry[n]='=';memcpy(entry+n+1,value,m+1);
    int status=_putenv(entry)?errno:0;free(entry);return status;
}
static int nt_strncpy_s(char *o,size_t cap,const char *s,size_t limit) {
    if(!o || !cap || !s) return EINVAL;
    size_t n=0;
    while(n<limit && n<cap && s[n]) ++n;
    if(n>=cap && limit!=_TRUNCATE){*o=0;return ERANGE;}
    size_t len=n<cap?n:cap-1;
    memcpy(o,s,len);o[len]=0;
    return n<cap?0:STRUNCATE;
}
static int nt_strcpy_s(char *o,size_t cap,const char *s) {return nt_strncpy_s(o,cap,s,cap);}
static int nt_strcat_s(char *o,size_t cap,const char *s) {
    if(!o||!s||!cap) return EINVAL;
    char *p=memchr(o,0,cap);
    if(!p){*o=0;return EINVAL;}
    int rc=nt_strcpy_s(p,cap-(p-o),s);
    if(rc) *o=0;
    return rc;
}
static int nt_strerror_s(char *o,size_t n,int code) {
    if(!o || !n) return EINVAL;
    return nt_strncpy_s(o,n,strerror(code),_TRUNCATE);
}
static char *nt_strtok_s(char *s,const char *delim,char **resume) {
    if(!resume || !delim) return NULL;
    if(!s)s=*resume;
    if(!s)return NULL;
    s+=strspn(s,delim);
    if(!*s){*resume=s;return NULL;}
    char *end=s+strcspn(s,delim);
    if(*end) *end++=0;
    *resume=end;
    return s;
}
static int nt_rand_s(unsigned *out) {
    if(!out) return EINVAL;
    if(nt_random(out,sizeof *out)) return 0;
    *out=0;return EIO;
}
CRT(_access_s);
CRT(_sopen_s);
CRT(_putenv_s);
CRT(strncpy_s);
CRT(strcpy_s);
CRT(strcat_s);
CRT(strerror_s);
CRT(strtok_s);
CRT(rand_s);

struct aligned { void *base; size_t size; };
static void *nt__aligned_malloc(size_t size,size_t align) {
    if(!align || (align&(align-1))) {errno=EINVAL;return NULL;}
    if(align<sizeof(void*))align=sizeof(void*);
    if(size>SIZE_MAX-align-sizeof(struct aligned)) {errno=ENOMEM;return NULL;}
    char *p=malloc(size+align+sizeof(struct aligned));
    if(!p)return NULL;
    struct aligned *q=(struct aligned*)(((uintptr_t)p+sizeof(*q)+align-1)&~(align-1));
    q[-1]=(struct aligned){p,size};
    return q;
}
static void nt__aligned_free(void *p) {if(p)free(((struct aligned*)p)[-1].base);}
static void *nt__aligned_realloc(void *p,size_t n,size_t align) {
    if(!n){nt__aligned_free(p);return NULL;}
    void *q=nt__aligned_malloc(n,align);
    if(q && p){
        size_t prev=((struct aligned*)p)[-1].size;
        memcpy(q,p,n<prev?n:prev);
        nt__aligned_free(p);
    }
    return q;
}
CRT(_aligned_malloc);
CRT(_aligned_realloc);
CRT(_aligned_free);

/* Protect the context from nested sorts by using a stack-local heap sort. */
typedef int (__cdecl *compare_fn)(void *,const void *,const void *);
static void exch(char *a,char *b,size_t n) {
    while(n--){char t=*a;*a++=*b;*b++=t;}
}
static void sift(char *a,size_t n,size_t width,size_t root,compare_fn cmp,void *arg) {
    while(root<n/2) {
        size_t child=2*root+1;
        if(child+1<n && cmp(arg,a+child*width,a+(child+1)*width)<0) ++child;
        if(cmp(arg,a+root*width,a+child*width)>=0) break;
        exch(a+root*width,a+child*width,width);
        root=child;
    }
}
static void nt_qsort_s(char *a,size_t n,size_t w,compare_fn cmp,void *arg) {
    if(!w || n>SIZE_MAX/w || !cmp || !a) return;
    for(size_t i=n/2;i;i--) sift(a,n,w,i-1,cmp,arg);
    while(n>1){--n;exch(a,a+n*w,w);sift(a,n,w,0,cmp,arg);}
}
CRT(qsort_s);
static void convert_stat(const struct _stat32i64 *s,struct _stat64 *o) {
    *o=(struct _stat64){s->st_dev,s->st_ino,s->st_mode,s->st_nlink,s->st_uid,s->st_gid,
                        s->st_rdev,s->st_size,s->st_atime,s->st_mtime,s->st_ctime};
}
#define WIDE_STAT(f,t) \
static int nt_##f##64(t p,struct _stat64 *o) { \
    struct _stat32i64 a; int rc=f##32i64(p,&a); if(!rc)convert_stat(&a,o);return rc; \
} \
CRT(f##64)
WIDE_STAT(_stat,const char *);
WIDE_STAT(_wstat,const wchar_t *);
WIDE_STAT(_fstat,int);

/* libxls asks for UTF-8. NT4 has no per-call _locale_t functions. */
struct nt_locale { UINT cp; };
static struct nt_locale *nt__create_locale(int category,const char *name) {
    if(!name || (category!=LC_ALL && category!=LC_CTYPE)){errno=EINVAL;return NULL;}
    const char *s=strrchr(name,'.');
    if (!s || (strcmp(s,".65001") && _stricmp(s,".UTF-8") && _stricmp(s,".UTF8"))) {
        errno=EINVAL;return NULL;
    }
    struct nt_locale *result=malloc(sizeof *result);
    if(result)result->cp=CP_UTF8;
    return result;
}
static void nt__free_locale(struct nt_locale *l){free(l);}
static size_t nt__wcstombs_l(char *out,const wchar_t *str,size_t n,struct nt_locale *l) {
    if(!l)return wcstombs(out,str,n);
    int needed=WideCharToMultiByte(l->cp,0,str,-1,NULL,0,NULL,NULL);
    if(!needed){errno=EILSEQ;return (size_t)-1;}
    if(!out)return (size_t)needed-1;
    if(!n)return 0;
    if(n>=(size_t)needed)
        return WideCharToMultiByte(l->cp,0,str,-1,out,needed,NULL,NULL)?(size_t)needed-1:(size_t)-1;
    char *tmp=malloc(needed);
    if(!tmp)return (size_t)-1;
    if(!WideCharToMultiByte(l->cp,0,str,-1,tmp,needed,NULL,NULL)){free(tmp);return (size_t)-1;}
    while(n && (tmp[n]&0xc0)==0x80)--n;
    memcpy(out,tmp,n);free(tmp);return n;
}
CRT(_create_locale);
CRT(_free_locale);
CRT(_wcstombs_l);

/* Keep ftruncate64 off post-NT volume enumeration APIs from libmingwex. */
int nt_truncate(int,long long) __asm__("_ftruncate64");
int nt_truncate(int fd,long long length) {
    HANDLE h=(HANDLE)_get_osfhandle(fd);
    LARGE_INTEGER here,offset;
    offset.QuadPart=0;
    if(length<0){errno=EINVAL;return -1;}
    if (h==INVALID_HANDLE_VALUE || !nt_seek(h,offset,&here,FILE_CURRENT)) {errno=EBADF;return -1;}
    offset.QuadPart=length;
    if(!nt_seek(h,offset,NULL,FILE_BEGIN)){errno=EINVAL;return -1;}
    BOOL ok=SetEndOfFile(h);
    if(!nt_seek(h,here,NULL,FILE_BEGIN) || !ok){errno=EIO;return -1;}
    return 0;
}

/* Optional subsystem calls bind to their OS implementation, loaded only
 * from the system directory. Unavailable extensions (e.g. newer raw-input
 * HID events and DNS SRV records) report the API's documented error.
 * These are never counted as successful library functionality tests. */
static FARPROC system_entry(const char *dll, const char *name) {
    char path[MAX_PATH];
    UINT n=GetSystemDirectoryA(path,MAX_PATH);
    if(!n || n+1+strlen(dll)>=MAX_PATH)return NULL;
    path[n++]='\\';strcpy(path+n,dll);
    HMODULE mod=GetModuleHandleA(path);
    if(!mod)mod=LoadLibraryA(path);
    return mod?GetProcAddress(mod,name):NULL;
}
/* Old CRT exports vary between NT installations. Select the native routine
 * when available. MinGW may also bind C99 atoll directly to _atoi64. */
static char *nt_digits64(U64 n,char *dst,unsigned base,int negative) {
    if (!dst || base<2 || base>36) {errno=EINVAL;return NULL;}
    static const char digits[]="0123456789abcdefghijklmnopqrstuvwxyz";
    char reversed[64], *out=dst;
    unsigned used=0;
    if(negative)*out++='-';
    do {
        reversed[used++]=digits[n%base];
        n/=base;
    } while(n);
    while(used)*out++=reversed[--used];
    *out=0;
    return dst;
}
char *__cdecl nt__i64toa(long long,char *,int) __asm__("__i64toa");
char *__cdecl nt__i64toa(long long n,char *dst,int base) {
    typedef char *(__cdecl *func)(long long,char *,int);
    func f=(func)system_entry("msvcrt.dll","_i64toa");
    if(f)return f(n,dst,base);
    /* Signed decimal alone uses a sign. Negate after converting to unsigned
     * so that the smallest representable signed input works too. */
    int negative=base==10 && n<0;
    return nt_digits64(negative ? 0ULL-(U64)n : (U64)n,dst,base,negative);
}
char *__cdecl nt__ui64toa(U64,char *,int) __asm__("__ui64toa");
char *__cdecl nt__ui64toa(U64 n,char *dst,int base) {
    typedef char *(__cdecl *func)(U64,char *,int);
    func f=(func)system_entry("msvcrt.dll","_ui64toa");
    if(f)return f(n,dst,base);
    return nt_digits64(n,dst,base,0);
}
long long __cdecl nt__atoi64(const char *) __asm__("__atoi64");
long long __cdecl nt__atoi64(const char *p) {
    typedef long long (__cdecl *func)(const char *);
    func f=(func)system_entry("msvcrt.dll","_atoi64");
    if(f)return f(p);
    if(!p){errno=EINVAL;return 0;}
    while(*p==' ' || (*p>='\t' && *p<='\r'))++p;
    int negative=*p=='-';
    if(negative || *p=='+')++p;
    U64 n=0, limit=(U64)LLONG_MAX+negative;
    while(*p>='0' && *p<='9') {
        unsigned digit=*p++-'0';
        if(n>(limit-digit)/10) {
            errno=ERANGE;
            return negative ? LLONG_MIN : LLONG_MAX;
        }
        n=n*10+digit;
    }
    if(!negative)return (long long)n;
    return n==limit ? LLONG_MIN : -(long long)n;
}
long long __cdecl nt_atoll(const char *) __asm__("_atoll");
long long __cdecl nt_atoll(const char *p) {return nt__atoi64(p);}
CRT(_i64toa);
CRT(_ui64toa);
CRT(_atoi64);
IAT(atoll,"",nt_atoll);

static int WINAPI locale_ex(LPCWSTR name,LCTYPE format,LPWSTR buf,int size) {
    typedef int (WINAPI *func)(LPCWSTR,LCTYPE,LPWSTR,int);
    func f=(func)system_entry("kernel32.dll","GetLocaleInfoEx");
    if(f)return f(name,format,buf,size);
    LCID lcid=LOCALE_USER_DEFAULT;
    if(name && *name) {
        if(!wcscmp(name,L"!x-sys-default-locale"))lcid=LOCALE_SYSTEM_DEFAULT;
        else {SetLastError(ERROR_INVALID_PARAMETER);return 0;}
    }
    return GetLocaleInfoW(lcid,format,buf,size);
}
IAT(GetLocaleInfoEx,"@16",locale_ex);
static HRESULT WINAPI nt_folder_w(HWND owner,int id,HANDLE token,DWORD flags,WCHAR *out) {
    typedef HRESULT (WINAPI *func)(HWND,int,HANDLE,DWORD,WCHAR*);
    func f=(func)system_entry("shell32.dll","SHGetFolderPathW");
    if(f)return f(owner,id,token,flags,out);
    if(!out || token || flags) return E_INVALIDARG;
    LPITEMIDLIST pidl=NULL;
    HRESULT res=SHGetSpecialFolderLocation(owner,id,&pidl);
    if(FAILED(res))return res;
    BOOL ok=SHGetPathFromIDListW(pidl,out);
    CoTaskMemFree(pidl);
    return ok?S_OK:E_FAIL;
}
static HRESULT WINAPI nt_folder_a(HWND owner,int id,HANDLE token,DWORD flags,char *out){
    WCHAR path[MAX_PATH];
    HRESULT rc=nt_folder_w(owner,id,token,flags,path);
    if(FAILED(rc))return rc;
    return WideCharToMultiByte(CP_ACP,0,path,-1,out,MAX_PATH,NULL,NULL)?S_OK:E_FAIL;
}
static BOOL WINAPI nt_special(HWND hwnd,char *out,int id,BOOL create) {
    return SUCCEEDED(nt_folder_a(hwnd,id|(create?CSIDL_FLAG_CREATE:0),NULL,0,out));
}
IAT(SHGetFolderPathW,"@20",nt_folder_w);
IAT(SHGetFolderPathA,"@20",nt_folder_a);
IAT(SHGetSpecialFolderPathA,"@16",nt_special);
static char *WINAPI substr(const char *p,const char *s) {
    size_t n=strlen(s);
    do {if(!_strnicmp(p,s,n))return (char*)p;}while(*p++);
    return NULL;
}
IAT(StrStrIA,"@8",substr);
static HANDLE WINAPI nt_find(LPCWSTR path,int level,LPVOID data,int search,LPVOID extra,DWORD flags) {
    if(level>1||search||extra||(flags&~2u)){SetLastError(ERROR_INVALID_PARAMETER);return INVALID_HANDLE_VALUE;}
    return FindFirstFileW(path,data);
}
IAT(FindFirstFileExW,"@24",nt_find);
static BOOL WINAPI nt_wow(HANDLE process,BOOL *out){
    typedef BOOL (WINAPI *func)(HANDLE,BOOL*);
    func f=(func)system_entry("kernel32.dll","IsWow64Process");
    if(f)return f(process,out);
    if(!out){SetLastError(ERROR_INVALID_PARAMETER);return FALSE;}
    *out=FALSE;return TRUE;
}
IAT(IsWow64Process,"@8",nt_wow);
static BOOL WINAPI nt_enum_monitors(HDC dc,LPCRECT clip,MONITORENUMPROC callback,LPARAM param){
    typedef BOOL (WINAPI *func)(HDC,LPCRECT,MONITORENUMPROC,LPARAM);
    func f=(func)system_entry("user32.dll","EnumDisplayMonitors");
    if(f)return f(dc,clip,callback,param);
    RECT screen={0,0,GetSystemMetrics(SM_CXSCREEN),GetSystemMetrics(SM_CYSCREEN)};
    if(clip && !IntersectRect(&screen,clip,&screen))return TRUE;
    return callback((HMONITOR)1,dc,&screen,param);
}
static BOOL WINAPI nt_monitor(HMONITOR h,LPMONITORINFO info){
    typedef BOOL (WINAPI *func)(HMONITOR,LPMONITORINFO);
    func f=(func)system_entry("user32.dll","GetMonitorInfoW");
    if(f)return f(h,info);
    if(!h || !info || info->cbSize<sizeof *info)return FALSE;
    info->rcMonitor=(RECT){0,0,GetSystemMetrics(SM_CXSCREEN),GetSystemMetrics(SM_CYSCREEN)};
    info->rcWork=info->rcMonitor;
    SystemParametersInfoW(SPI_GETWORKAREA,0,&info->rcWork,0);
    info->dwFlags=MONITORINFOF_PRIMARY;
    if(info->cbSize>=sizeof(MONITORINFOEXW))wcscpy(((MONITORINFOEXW*)info)->szDevice,L"DISPLAY");
    return TRUE;
}
static HMONITOR WINAPI nt_from_point(POINT pt,DWORD flags){
    typedef HMONITOR (WINAPI *func)(POINT,DWORD);
    func f=(func)system_entry("user32.dll","MonitorFromPoint");
    if(f)return f(pt,flags);
    return flags || (pt.x>=0 && pt.y>=0 && pt.x<GetSystemMetrics(SM_CXSCREEN) &&
        pt.y<GetSystemMetrics(SM_CYSCREEN))?(HMONITOR)1:NULL;
}
static HMONITOR WINAPI nt_from_window(HWND h,DWORD flags){
    typedef HMONITOR (WINAPI *func)(HWND,DWORD);
    func f=(func)system_entry("user32.dll","MonitorFromWindow");
    if(f)return f(h,flags);
    return (flags||IsWindow(h))?(HMONITOR)1:NULL;
}
IAT(EnumDisplayMonitors,"@16",nt_enum_monitors);
IAT(GetMonitorInfoW,"@8",nt_monitor);
IAT(MonitorFromPoint,"@12",nt_from_point);
IAT(MonitorFromWindow,"@8",nt_from_window);
#include "optional.h"
