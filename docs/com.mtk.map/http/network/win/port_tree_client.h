#ifndef NC_WIN_TREE_CLIENT
#define NC_WIN_TREE_CLIENT
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <wchar.h>
#include <windows.h>
#include <io.h>
#include <fcntl.h>

/* Keep the directory encoding identical to wmain in the provisioning tool.
   An empty or malformed setting must not select plaintext mode. */
static char *lmx_tree_key_path(int branch) {
    static char utf8[2][4 * MAX_PATH];
    WCHAR value[MAX_PATH];
    if (branch < 0 || branch > 1) return "";
    SetLastError(ERROR_SUCCESS);
    DWORD n = GetEnvironmentVariableW(branch ? L"LMX_MIX_KEYS" : L"LMX_TREE_CHANNEL",
                                      value, MAX_PATH);
    if (!n) return GetLastError() == ERROR_ENVVAR_NOT_FOUND ? NULL : "";
    if (n >= MAX_PATH || !WideCharToMultiByte(CP_UTF8, 0, value, -1, utf8[branch],
                                               sizeof utf8[branch], NULL, NULL))
        return "";
    return utf8[branch];
}
static char *lmx_tree_prefix(const char *value, size_t n) {
    char *prefix = malloc(n + 1);
    if (prefix) {
        memcpy(prefix, value, n);
        prefix[n] = 0;
    }
    return prefix;
}
#define strndup lmx_tree_prefix

/* Restrict the configured peer to a numeric IPv4 address. */
static int lmx_tree_ipv4(const char *p) {
    int octet, nonzero=0;
    for (octet=0; octet<4; ++octet) {
        int value=0, count=0;
        if (!p || (*p=='0' && p[1]>='0' && p[1]<='9')) return 0;
        while (*p>='0' && *p<='9') {
            value=value*10+(*p++-'0');
            if (++count>3 || value>255) return 0;
        }
        if (!count || *p!=(octet==3 ? 0 : '.')) return 0;
        nonzero|=value;
        if (*p) ++p;
    }
    return nonzero!=0;
}

/* TinyCC ships older Windows SDK headers. These are the WinHTTP calls
   used by the adapter. Resolve them from the system DLL at run time. */
typedef void *MixInternet;
typedef MixInternet (WINAPI *MixOpen)(LPCWSTR,DWORD,LPCWSTR,LPCWSTR,DWORD);
typedef MixInternet (WINAPI *MixConnect)(MixInternet,LPCWSTR,WORD,DWORD);
typedef MixInternet (WINAPI *MixRequest)(MixInternet,LPCWSTR,LPCWSTR,LPCWSTR,LPCWSTR,LPCWSTR*,DWORD);
typedef BOOL (WINAPI *MixTimeouts)(MixInternet,int,int,int,int);
typedef BOOL (WINAPI *MixOptions)(MixInternet,DWORD,void*,DWORD);
typedef BOOL (WINAPI *MixSend)(MixInternet,LPCWSTR,DWORD,void*,DWORD,DWORD,DWORD_PTR);
typedef BOOL (WINAPI *MixReceive)(MixInternet,void*);
typedef BOOL (WINAPI *MixHeaders)(MixInternet,DWORD,LPCWSTR,void*,DWORD*,DWORD*);
typedef BOOL (WINAPI *MixRead)(MixInternet,void*,DWORD,DWORD*);
typedef BOOL (WINAPI *MixClose)(MixInternet);

enum {
    MIX_NO_PROXY=1, MIX_DISABLE_FEATURE=63,
    MIX_NO_COOKIES=1, MIX_NO_REDIRECTS=2, MIX_NO_AUTH=4,
    MIX_QUERY_TYPE=1, MIX_QUERY_LENGTH=5, MIX_QUERY_STATUS=19,
    MIX_QUERY_NUMBER=0x20000000
};
#define MIX_WINHTTP(type,name) ((type)GetProcAddress(dll,"WinHttp" #name))
static char *lmx_tree_http(const char *ip,int port,const char *token,const char *body) {
    WCHAR dllPath[MAX_PATH+16], address[16], headers[352], media[64];
    DWORD prefix=GetSystemDirectoryW(dllPath,MAX_PATH), size, status, total, got, start, at=0;
    DWORD disabled=MIX_NO_COOKIES|MIX_NO_REDIRECTS|MIX_NO_AUTH;
    char *answer=NULL;
    HMODULE dll;
    MixInternet session=NULL, conn=NULL, req=NULL;
    size_t n=strlen(body), t=strlen(token);
    if (!prefix || prefix>=MAX_PATH || !lmx_tree_ipv4(ip) || port<1 || port>65535 ||
        !n || n>131072 || t>256 ||
        (strcmp(token,"v1") && (t<16 || strcmp(ip,"127.0.0.1"))) ||
        strspn(token,"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-._~+/=")!=t)
        return NULL;
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,ip,-1,address,16)) return NULL;
    wcscpy(dllPath+prefix,L"\\winhttp.dll");
    dll=LoadLibraryW(dllPath);
    if (!dll) return NULL;
    MixOpen open=MIX_WINHTTP(MixOpen,Open);
    MixConnect connect=MIX_WINHTTP(MixConnect,Connect);
    MixRequest request=MIX_WINHTTP(MixRequest,OpenRequest);
    MixTimeouts timeouts=MIX_WINHTTP(MixTimeouts,SetTimeouts);
    MixOptions options=MIX_WINHTTP(MixOptions,SetOption);
    MixSend send=MIX_WINHTTP(MixSend,SendRequest);
    MixReceive receive=MIX_WINHTTP(MixReceive,ReceiveResponse);
    MixHeaders query=MIX_WINHTTP(MixHeaders,QueryHeaders);
    MixRead read=MIX_WINHTTP(MixRead,ReadData);
    MixClose close=MIX_WINHTTP(MixClose,CloseHandle);
    char ascii[352];
    if (!open || !connect || !request || !timeouts || !options ||
        !send || !receive || !query || !read || !close) goto done;
    snprintf(ascii,sizeof ascii,"Authorization: Bearer %s\r\nContent-Type: application/lmx\r\n",token);
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,ascii,-1,headers,352)) goto done;
    session=open(L"LMX Mix",MIX_NO_PROXY,NULL,NULL,0);
    if (!session || !timeouts(session,2000,2000,2000,2000)) goto done;
    conn=connect(session,address,(WORD)port,0);
    if (!conn) goto done;
    req=request(conn,L"POST",L"/wwm",L"HTTP/1.1",NULL,NULL,0);
    start=GetTickCount();
    if (!req || !options(req,MIX_DISABLE_FEATURE,&disabled,sizeof disabled) ||
        !send(req,headers,(DWORD)-1,(void*)body,(DWORD)n,(DWORD)n,0) ||
        !receive(req,NULL)) goto done;
    size=sizeof status;
    if (!query(req,MIX_QUERY_STATUS|MIX_QUERY_NUMBER,NULL,&status,&size,NULL) || status!=200)
        goto done;
    size=sizeof media;
    if (!query(req,MIX_QUERY_TYPE,NULL,media,&size,NULL) || _wcsicmp(media,L"application/lmx"))
        goto done;
    size=sizeof total;
    if (!query(req,MIX_QUERY_LENGTH|MIX_QUERY_NUMBER,NULL,&total,&size,NULL) || !total ||
        total>4194304 || !(answer=malloc(total+1u))) goto done;
    while (at<total) {
        if (GetTickCount()-start>=5000 || !read(req,answer+at,total-at,&got) ||
            !got || memchr(answer+at,0,got)) {
            free(answer);
            answer=NULL;
            goto done;
        }
        at+=got;
    }
    answer[at]=0;
done:
    if (req) close(req);
    if (conn) close(conn);
    if (session) close(session);
    FreeLibrary(dll);
    return answer;
}
#undef MIX_WINHTTP
static int lmx_tree_binary(void) {
    return _setmode(_fileno(stdin),_O_BINARY)>=0 && _setmode(_fileno(stdout),_O_BINARY)>=0;
}
#endif
