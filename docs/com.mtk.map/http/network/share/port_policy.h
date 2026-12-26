#ifndef NC_SHARE_POLICY_H
#define NC_SHARE_POLICY_H
#include <stdio.h>
#include <stdlib.h>
#ifdef _WIN32
#include <windows.h>
#ifndef WC_ERR_INVALID_CHARS
#define WC_ERR_INVALID_CHARS 0x80
#endif
static char *nc_export_path(void) {
    static char utf[4*MAX_PATH];
    WCHAR wide[MAX_PATH];
    DWORD n=GetEnvironmentVariableW(L"LMX_SHARE_ROOT",wide,MAX_PATH);
    if (!n || n>=MAX_PATH || !WideCharToMultiByte(CP_UTF8,WC_ERR_INVALID_CHARS,wide,-1,utf,sizeof utf,NULL,NULL)) return NULL;
    return utf;
}
#else
static char *nc_export_path(void) { return getenv("LMX_SHARE_ROOT"); }
#endif

/* An owner-selected document outside the exported tree. Read again for
   each operation, including each block. A missing/partial document denies. */
static size_t nc_policy_read(char *data,size_t cap) {
#ifdef _WIN32
    WCHAR path[MAX_PATH];
    DWORD n=GetEnvironmentVariableW(L"LMX_SHARE_POLICY",path,MAX_PATH);
    FILE *f=n && n<MAX_PATH?_wfopen(path,L"rb"):NULL;
#else
    const char *path=getenv("LMX_SHARE_POLICY");
    FILE *f=path && *path?fopen(path,"rb"):NULL;
#endif
    if (!f) return 0;
    size_t bytes=fread(data,1,cap,f);
    int valid=bytes<cap && feof(f) && !ferror(f);
    fclose(f);
    return valid?bytes:0;
}
#endif
