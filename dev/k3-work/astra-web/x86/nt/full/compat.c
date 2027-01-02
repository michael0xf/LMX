/* Local i686 bindings for SDK entry points used by the native dependencies.
   Keep the same calling conventions, including the MinGW import pointers. */
#include <winsock2.h>
#include <ws2tcpip.h>
#include <wspiapi.h>
#include <windows.h>
#include <wincrypt.h>
#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <time.h>
#include <wchar.h>
#define IAT(name,suffix,fn) __typeof__(&fn) ptr_##name __asm__("__imp__" #name suffix)=fn
#define CRT(name) IAT(name,"",nt_##name)

/* Some MinGW CRTs alias strtoll/strtoimax to _strtoi64 (likewise for
   unsigned). NT4's MSVCRT exports neither of the 64-bit entry points.
   Bind both direct and dllimport calls here, before linking the CRT. */
static unsigned nt_digit(unsigned char c){
    if(c>='0' && c<='9') return c-'0';
    if(c>='A' && c<='Z') return c-'A'+10;
    if(c>='a' && c<='z') return c-'a'+10;
    return 36;
}
static unsigned long long nt_parse64(const char *s,char **end,int base,int sign){
    if(end) *end=(char *)s;
    if(!s || (base && (base<2 || base>36))){errno=EINVAL;return 0;}
    while(*s==' ' || (*s>='\t' && *s<='\r')) ++s;
    int neg=*s=='-';
    if(neg || *s=='+') ++s;
    if((base==0 || base==16) && *s=='0' && (s[1]=='x' || s[1]=='X') && nt_digit(s[2])<16){
        base=16;
        s+=2;
    }
    if(!base) base=*s=='0'?8:10;
    const char *first=s;
    unsigned long long value=0, limit=sign?(1ULL<<63)-!neg:~0ULL;
    unsigned long long cutoff=limit/base;
    unsigned rem=limit%base;
    int overflow=0;
    for(unsigned d; (d=nt_digit(*s))<(unsigned)base; ++s){
        if(value>cutoff || (value==cutoff && d>rem)) overflow=1;
        else value=value*base+d;
    }
    if(end && s!=first) *end=(char *)s;
    if(overflow){
        errno=ERANGE;
        value=limit;
        if(!sign) return value;
    }
    return neg?0ULL-value:value;
}
#define NT_CONVERT64(fn,type,sign) \
type nt_##fn(const char *,char **,int) __asm__("_" #fn); \
type nt_##fn(const char *s,char **end,int base){return (type)nt_parse64(s,end,base,sign);} \
CRT(fn)
NT_CONVERT64(strtoll,long long,1);
NT_CONVERT64(strtoimax,long long,1);
NT_CONVERT64(_strtoi64,long long,1);
NT_CONVERT64(strtoull,unsigned long long,0);
NT_CONVERT64(strtoumax,unsigned long long,0);
NT_CONVERT64(_strtoui64,unsigned long long,0);
#undef NT_CONVERT64

#ifndef LMX_NT4_NUMBERS_ONLY

/* Use the system CSP on NT. No pseudo-random fallback. */
BOOLEAN WINAPI nt_random(void *p,ULONG n) __asm__("_SystemFunction036@8");
BOOLEAN WINAPI nt_random(void *p,ULONG n) {
    HCRYPTPROV prov=0;
    if(!CryptAcquireContextA(&prov,NULL,NULL,PROV_RSA_FULL,CRYPT_VERIFYCONTEXT)) return FALSE;
    BOOL ok=CryptGenRandom(prov,n,p);
    CryptReleaseContext(prov,0);
    return ok!=FALSE;
}
LONG WINAPI nt_bcrypt(void *,BYTE *,ULONG,ULONG) __asm__("_BCryptGenRandom@16");
LONG WINAPI nt_bcrypt(void *h,BYTE *p,ULONG n,ULONG flags) {
    return !h && flags==2 && nt_random(p,n)?0:(LONG)0xc0000001;
}

/* The IPv4 resolver in the MinGW compatibility library targets Winsock 2. */
IAT(getaddrinfo,"@16",WspiapiGetAddrInfo);
IAT(freeaddrinfo,"@4",WspiapiFreeAddrInfo);
static int WINAPI parse_ip(int family,const char *s,void *out) {
    unsigned char b[4];
    if(family!=AF_INET){WSASetLastError(WSAEAFNOSUPPORT);return -1;}
    for(int i=0;i<4;i++){
        int v=0;
        if(*s<'0' || *s>'9') return 0;
        if(*s=='0' && s[1]>='0' && s[1]<='9') return 0;
        while(*s>='0' && *s<='9'){
            v=v*10+(*s++-'0');
            if(v>255) return 0;
        }
        b[i]=v;
        if(i<3 && *s++!='.') return 0;
    }
    if(*s) return 0;
    memcpy(out,b,4);
    return 1;
}
IAT(inet_pton,"@12",parse_ip);
ULONG WINAPI nt_index(const char *) __asm__("_if_nametoindex@4");
ULONG WINAPI nt_index(const char *s){WSASetLastError(WSAEOPNOTSUPP);return 0;}

/* Only exclusive locks are used. A generation change may wake more than one
   waiter, as allowed by the condition-variable API. */
void WINAPI nt_lock(LONG *) __asm__("_AcquireSRWLockExclusive@4");
void WINAPI nt_lock(LONG *p){while(InterlockedExchange(p,1)) Sleep(1);}
void WINAPI nt_unlock(LONG *) __asm__("_ReleaseSRWLockExclusive@4");
void WINAPI nt_unlock(LONG *p){InterlockedExchange(p,0);}
static BOOL WINAPI init_cs(CRITICAL_SECTION *cs,DWORD spin,DWORD flags){
    InitializeCriticalSection(cs);
    return TRUE;
}
static void WINAPI init_cv(LONG *p){*p=0;}
static void WINAPI wake_cv(LONG *p){InterlockedIncrement(p);}
static BOOL WINAPI wait_cv(volatile LONG *p,CRITICAL_SECTION *cs,DWORD timeout){
    DWORD start=GetTickCount();
    LONG old=*p;
    LeaveCriticalSection(cs);
    while(*p==old && (timeout==INFINITE || GetTickCount()-start<timeout)) Sleep(1);
    EnterCriticalSection(cs);
    if(*p!=old) return TRUE;
    SetLastError(ERROR_TIMEOUT);
    return FALSE;
}
IAT(InitializeCriticalSectionEx,"@12",init_cs);
IAT(InitializeConditionVariable,"@4",init_cv);
IAT(WakeConditionVariable,"@4",wake_cv);
IAT(SleepConditionVariableCS,"@12",wait_cv);
static ULONGLONG WINAPI mask(ULONGLONG m,DWORD type,BYTE op){
    for(int i=0;i<8;i++) if(type&(1<<i)) m|=(ULONGLONG)(op&7)<<(3*i);
    return m;
}
IAT(VerSetConditionMask,"@16",mask);

#ifdef LMX_EMBEDDED
/* lmx_app_root asks only for the containing image of its static anchor.
   VirtualQuery also works before XP. No module reference is acquired. */
static BOOL WINAPI containing_image(DWORD flags,LPCWSTR address,HMODULE *module) {
    MEMORY_BASIC_INFORMATION info;
    if (flags!=(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS|GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT) ||
        !address || !module || !VirtualQuery(address,&info,sizeof info) || info.Type!=MEM_IMAGE) {
        SetLastError(ERROR_INVALID_PARAMETER);
        return FALSE;
    }
    *module=(HMODULE)info.AllocationBase;
    return TRUE;
}
IAT(GetModuleHandleExW,"@12",containing_image);
/* The embedding process owns its UI. The library has no Commander window. */
static HWND WINAPI owner(void){return NULL;}
#else
extern HWND nt_window(void);
static HWND WINAPI owner(void){return nt_window();}
#endif
IAT(GetConsoleWindow,"@0",owner);

static int nt__wfopen_s(FILE **dst,const WCHAR *file,const WCHAR *mode) {
    *dst=_wfopen(file,mode);
    return *dst?0:errno;
}
static int nt__wfreopen_s(FILE **dst,const WCHAR *file,const WCHAR *mode,FILE *fp) {
    *dst=_wfreopen(file,mode,fp);
    return *dst?0:errno;
}
static int nt_freopen_s(FILE **dst,const char *file,const char *mode,FILE *fp) {
    *dst=freopen(file,mode,fp);
    return *dst?0:errno;
}
CRT(_wfopen_s);
CRT(_wfreopen_s);
CRT(freopen_s);
static int nt_wcsncpy_s(WCHAR *out,size_t cap,const WCHAR *s,size_t n) {
    if(!out || !cap || !s) return EINVAL;
    size_t k=0;
    while(k<n && k<cap && s[k]) ++k;
    if(k==cap && n!=_TRUNCATE){*out=0;return ERANGE;}
    size_t len=k<cap?k:cap-1;
    wmemcpy(out,s,len);
    out[len]=0;
    return k<cap?0:STRUNCATE;
}
static int nt_wcscpy_s(WCHAR *out,size_t cap,const WCHAR *s){
    return nt_wcsncpy_s(out,cap,s,cap);
}
CRT(wcscpy_s);
CRT(wcsncpy_s);
#define CONVERT(fn,T,U) \
static int nt_##fn##_s(size_t *done,T *out,size_t cap,const U *s,size_t count) { \
    if(done) *done=0; \
    if(!s || (out && !cap)) return EINVAL; \
    size_t limit=!out?0:count<cap?count:cap; \
    size_t k=fn(out,s,limit); \
    if(k==(size_t)-1){if(out) *out=0;return EILSEQ;} \
    int rc=0; \
    if(out && k>=cap){ \
        if(count!=_TRUNCATE){*out=0;return ERANGE;} \
        k=cap-1;rc=STRUNCATE; \
    } \
    if(out) out[k]=0; \
    if(done) *done=k+1; \
    return rc; \
}
CONVERT(wcstombs,char,WCHAR)
CONVERT(mbstowcs,WCHAR,char)
CRT(wcstombs_s);
CRT(mbstowcs_s);
static __time32_t nt__mkgmtime32(struct tm *t) {
    SYSTEMTIME st={t->tm_year+1900,t->tm_mon+1,0,t->tm_mday,t->tm_hour,t->tm_min,t->tm_sec,0};
    FILETIME ft;
    if(!SystemTimeToFileTime(&st,&ft)) return -1;
    ULARGE_INTEGER v={.LowPart=ft.dwLowDateTime,.HighPart=ft.dwHighDateTime};
    LONGLONG seconds=(LONGLONG)(v.QuadPart/10000000)-11644473600LL;
    return seconds>=0 && seconds<=INT_MAX?(__time32_t)seconds:-1;
}
CRT(_mkgmtime32);
int nt_format(char *,size_t,size_t,const char *,va_list) __asm__("_vsnprintf_s");
int nt_format(char *s,size_t cap,size_t n,const char *fmt,va_list ap){
    if(!cap || !s) return -1;
    size_t limit=n<cap?n+1:cap;
    int k=_vsnprintf(s,limit,fmt,ap);
    s[limit-1]=0;
    if(k>=0 && (size_t)k<limit) return k;
    if(n!=_TRUNCATE && n>=cap) *s=0;
    return -1;
}
static int nt__vscprintf(const char *fmt,va_list ap){
    return __mingw_vsnprintf(NULL,0,fmt,ap);
}
CRT(_vscprintf);
int nt_count(const char *,va_list) __asm__("__vscprintf");
int nt_count(const char *fmt,va_list ap){return nt__vscprintf(fmt,ap);}
#endif /* LMX_NT4_NUMBERS_ONLY */
