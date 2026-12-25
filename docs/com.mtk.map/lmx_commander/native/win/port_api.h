#ifndef NC_WINDOWS_API
#define NC_WINDOWS_API
#include <windows.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>

/* One local client, one request and one reply per connection. The handle
   never enters a child's inheritance list. Do not use a default DACL. */
static HANDLE nc_pipe = INVALID_HANDLE_VALUE;
static int nc_connected;
static DWORD nc_activity;
typedef BOOL (WINAPI *NcConvertDacl)(LPCWSTR, DWORD, PSECURITY_DESCRIPTOR *, ULONG *);
static int nc_pipe_open(void) {
    const char *name = getenv("LMX_COMMANDER_PIPE");
    SECURITY_ATTRIBUTES attr = {sizeof(SECURITY_ATTRIBUTES), NULL, FALSE};
    HMODULE adv;
    NcConvertDacl convert;
    WCHAR path[128] = L"\\\\.\\pipe\\LMX-";
    unsigned n, i, prefix = (unsigned)wcslen(path);
    if (getenv("LMX_COMMANDER_SOCKET")) return -1;
    if (!name || !*name) return 0;
    n = strlen(name);
    if (n > 80 || strspn(name,"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_") != n)
        return -1;
    for (i=0; i<n; i++) path[prefix+i]=(unsigned char)name[i];
    adv = LoadLibraryW(L"advapi32.dll");
    if (!adv) return -1;
    convert=(NcConvertDacl)GetProcAddress(adv,"ConvertStringSecurityDescriptorToSecurityDescriptorW");
    if (convert && convert(L"D:P(A;;GA;;;OW)",1,&attr.lpSecurityDescriptor,NULL)) {
        /* FIRST_PIPE_INSTANCE, REJECT_REMOTE_CLIENTS */
        nc_pipe=CreateNamedPipeW(path,PIPE_ACCESS_DUPLEX|0x80000,
            PIPE_TYPE_MESSAGE|PIPE_READMODE_BYTE|PIPE_NOWAIT|8,1,262144,16384,0,&attr);
        LocalFree(attr.lpSecurityDescriptor);
    }
    FreeLibrary(adv);
    return nc_pipe==INVALID_HANDLE_VALUE ? -1 : 1;
}
static void nc_pipe_close(void) {
    if (nc_pipe!=INVALID_HANDLE_VALUE) CloseHandle(nc_pipe);
    nc_pipe=INVALID_HANDLE_VALUE;
    nc_connected=0;
}
static void nc_pipe_drop(void) {
    /* DisconnectNamedPipe discards unread data. Wait for the reader to close
       after it consumes the reply, without blocking the window event loop. */
    if (nc_connected==1) nc_connected=2;
}
static int nc_pipe_accepted(void) {
    DWORD n;
    if (nc_pipe==INVALID_HANDLE_VALUE) return 0;
    if (!nc_connected) {
        if (!ConnectNamedPipe(nc_pipe,NULL) && GetLastError()!=ERROR_PIPE_CONNECTED) {
            if (GetLastError()!=ERROR_PIPE_LISTENING) DisconnectNamedPipe(nc_pipe);
            return 0;
        }
        nc_connected=1;
        nc_activity=GetTickCount();
    }
    if (GetTickCount()-nc_activity>10000 || !PeekNamedPipe(nc_pipe,NULL,0,NULL,&n,NULL)) {
        DisconnectNamedPipe(nc_pipe);
        nc_connected=0;
        return -1;
    }
    return nc_connected==1;
}
static int nc_pipe_io(char *data, int count, int send_reply) {
    DWORD n=0;
    BOOL ok = send_reply ? WriteFile(nc_pipe,data,count,&n,NULL) :
                           ReadFile(nc_pipe,data,count,&n,NULL);
    if (!ok) return GetLastError()==ERROR_NO_DATA ? 0 : -2;
    if (n) nc_activity=GetTickCount();
    return (int)n;
}
#endif
