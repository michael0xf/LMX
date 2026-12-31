#ifndef LMX_FULL_NT_PREFIX
#define LMX_FULL_NT_PREFIX
#define NC_NT32 1
#include <winsock2.h>
#include <windows.h>
#include <stdlib.h>
#include <errno.h>
#include <string.h>
#include <wchar.h>
#ifndef WC_ERR_INVALID_CHARS
#define WC_ERR_INVALID_CHARS 0x80
#endif
static BOOL WINAPI nt_seek(HANDLE file,LARGE_INTEGER delta,PLARGE_INTEGER pos,DWORD origin) {
    LONG hi=delta.HighPart;
    SetLastError(NO_ERROR);
    DWORD lo=SetFilePointer(file,(LONG)delta.LowPart,&hi,origin);
    if(lo==INVALID_SET_FILE_POINTER && GetLastError()!=NO_ERROR) return FALSE;
    if(pos){pos->HighPart=hi;pos->LowPart=lo;}
    return TRUE;
}
static int nt_compare(const WCHAR *a,int al,const WCHAR *b,int bl,BOOL fold) {
    return CompareStringW(LOCALE_USER_DEFAULT,fold?NORM_IGNORECASE:0,a,al,b,bl);
}
#define CompareStringOrdinal nt_compare
static int nt_unset(const char *name) {
    size_t n=strlen(name);
    char *s=malloc(n+2);
    if(!s) return -1;
    memcpy(s,name,n);
    s[n]='=';s[n+1]=0;
    int rc=_putenv(s);
    free(s);
    return rc;
}
#define unsetenv nt_unset

static int nt4_system(void) { return LOBYTE(LOWORD(GetVersion()))==4; }

/* NT 4 does not support the strict conversion flags. Validate before
   converting so that an invalid file name never aliases another entry. */
static int WINAPI nt_wide(UINT page,DWORD flags,LPCSTR s,int n,LPWSTR out,int cap) {
    if(page==CP_UTF8 && (flags&MB_ERR_INVALID_CHARS) && s){
        int len=n<0?(int)strlen(s):n;
        for(int i=0;i<len;){
            unsigned c=(unsigned char)s[i++];
            if(c<128) continue;
            int k=c<224?1:c<240?2:3;
            if(c<194 || c>244 || k>len-i) goto bad;
            unsigned v=c&(63>>k);
            for(int j=0;j<k;j++){
                c=(unsigned char)s[i++];
                if((c&192)!=128) goto bad;
                v=(v<<6)|(c&63);
            }
            if((k==2 && v<2048) || (k==3 && v<65536) ||
               (v>=0xd800 && v<=0xdfff) || v>0x10ffff) goto bad;
        }
        flags&=~MB_ERR_INVALID_CHARS;
    }
    return MultiByteToWideChar(page,flags,s,n,out,cap);
bad:
    SetLastError(ERROR_NO_UNICODE_TRANSLATION);
    return 0;
}
static int WINAPI nt_bytes(UINT page,DWORD flags,LPCWSTR s,int n,LPSTR out,int cap,LPCSTR def,LPBOOL used) {
    if(page==CP_UTF8 && (flags&WC_ERR_INVALID_CHARS) && s){
        int len=n<0?(int)wcslen(s):n;
        for(int i=0;i<len;i++){
            if(s[i]<0xd800 || s[i]>0xdfff) continue;
            if(s[i]>0xdbff || ++i>=len || s[i]<0xdc00 || s[i]>0xdfff){
                SetLastError(ERROR_NO_UNICODE_TRANSLATION);
                return 0;
            }
        }
        flags&=~WC_ERR_INVALID_CHARS;
    }
    return WideCharToMultiByte(page,flags,s,n,out,cap,def,used);
}
#define MultiByteToWideChar nt_wide
#define WideCharToMultiByte nt_bytes
#endif
