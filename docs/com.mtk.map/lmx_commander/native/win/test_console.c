/* Run the real Commander in a private console. Never write input to the
   caller's console, even if this program is launched from an interactive shell. */
#include <windows.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <wchar.h>

static char pipeName[100];

static int query(HANDLE process, const char *request, const char *first, const char *second) {
    DWORD start = GetTickCount(), n;
    HANDLE client;
    char reply[32768];
    while (GetTickCount()-start < 20000 && WaitForSingleObject(process,20)==WAIT_TIMEOUT) {
        client=CreateFileA(pipeName, GENERIC_READ|GENERIC_WRITE, 0, NULL, OPEN_EXISTING, 0, NULL);
        if (client==INVALID_HANDLE_VALUE) continue;
        if (!WriteFile(client,request,(DWORD)strlen(request),&n,NULL) || n!=strlen(request)) {
            CloseHandle(client);
            return 0;
        }
        while (WaitForSingleObject(process,20)==WAIT_TIMEOUT && GetTickCount()-start < 20000) {
            if (!PeekNamedPipe(client,NULL,0,NULL,&n,NULL)) break;
            if (!n) continue;
            if (n>=sizeof(reply) || !ReadFile(client,reply,n,&n,NULL)) break;
            reply[n]=0;
            if (strstr(reply,first) && strstr(reply,second)) {
                CloseHandle(client);
                return 1;
            }
            break;
        }
        CloseHandle(client);
    }
    return 0;
}
static int key(HANDLE input, WORD code, DWORD modifiers) {
    INPUT_RECORD keys[2] = {{0}};
    DWORD n;
    keys[0].EventType=KEY_EVENT;
    keys[0].Event.KeyEvent.bKeyDown=TRUE;
    keys[0].Event.KeyEvent.wRepeatCount=1;
    keys[0].Event.KeyEvent.wVirtualKeyCode=code;
    keys[0].Event.KeyEvent.dwControlKeyState=modifiers;
    keys[1]=keys[0];
    keys[1].Event.KeyEvent.bKeyDown=FALSE;
    return WriteConsoleInputW(input, keys, 2, &n) && n==2;
}
int main(void) {
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION proc = {0};
    const char *status="message:\n    op: \"status\"\n\n";
    WCHAR app[4096], line[]=L"\"lmx_commander.exe\"";
    char name[50];
    DWORD code=0, n=GetModuleFileNameW(NULL,app,4096);
    WCHAR *tail;
    HANDLE input;
    int rc=0;
    if (!n || n>4060 || !(tail=wcsrchr(app,L'\\'))) return 1;
    wcscpy(tail+1,L"lmx_commander.exe");
    sprintf(name,"test-%lu",GetCurrentProcessId());
    sprintf(pipeName,"\\\\.\\pipe\\LMX-%s",name);
    SetEnvironmentVariableW(L"LMX_COMMANDER_SOCKET",NULL);
    if (!SetEnvironmentVariableA("LMX_COMMANDER_PIPE",name) ||
        !SetEnvironmentVariableW(L"LMX_LEFT",L".") || !SetEnvironmentVariableW(L"LMX_RIGHT",L".")) return 2;
    /* Keep the original output descriptor usable when the caller captured it. */
    FreeConsole();
    if (!AllocConsole()) return 3;
    input=CreateFileW(L"CONIN$",GENERIC_READ|GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,
                      NULL,OPEN_EXISTING,0,NULL);
    if (input==INVALID_HANDLE_VALUE) return 4;
    si.cb=sizeof(si);
    if (!CreateProcessW(app,line,NULL,NULL,FALSE,0,NULL,NULL,&si,&proc)) return 5;
    CloseHandle(proc.hThread);
    if (!query(proc.hProcess,"\n\n","status: \"ok\"","operation: \"status\"")) rc=6;
    else if (!key(input,VK_F1,LEFT_ALT_PRESSED) ||
             !query(proc.hProcess,status,"side: \"left\"","left: \"/\"")) rc=7;
    else if (!key(input,VK_F2,LEFT_ALT_PRESSED) ||
             !query(proc.hProcess,status,"side: \"right\"","right: \"/\"")) rc=8;
    else if (!key(input,VK_F10,0) || WaitForSingleObject(proc.hProcess,20000)!=WAIT_OBJECT_0 ||
             !GetExitCodeProcess(proc.hProcess,&code) || code) rc=9;
    if (rc && WaitForSingleObject(proc.hProcess,0)==WAIT_TIMEOUT) {
        TerminateProcess(proc.hProcess,rc);
        WaitForSingleObject(proc.hProcess,5000);
    }
    CloseHandle(input);
    CloseHandle(proc.hProcess);
    return rc;
}
