#ifndef NC_WIN_TREE_CLIENT
#define NC_WIN_TREE_CLIENT
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <wchar.h>
#include <port_wwm_http.h>
#ifdef _WIN32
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

#else
static char *lmx_tree_key_path(int branch) {
    return getenv(branch ? "LMX_MIX_KEYS" : "LMX_TREE_CHANNEL");
}
#endif

static char *lmx_tree_http(const char *ip,int port,const char *token,const char *body) {
    char host[256];
    int kind=lmx_wwm_host(ip,host);
    if (!kind || port<1 || port>65535 || !token || !body) return NULL;
    size_t n=strlen(body), t=strlen(token);
    if (!n || n>131072 || t>256 ||
        (strcmp(token,"v1") && (t<16 || strcmp(ip,"127.0.0.1"))) ||
        strspn(token,"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-._~+/=")!=t)
        return NULL;
    LmxWwmTransfer op={0};
    op.start=lmx_wwm_ms();
    return lmx_wwm_http(&op,host,kind==6,port,token,body,5000,4194304);
}

static int lmx_tree_binary(void) {
#ifndef _WIN32
    return 1;
#else
    return _setmode(_fileno(stdin),_O_BINARY)>=0 && _setmode(_fileno(stdout),_O_BINARY)>=0;
#endif
}
#endif
