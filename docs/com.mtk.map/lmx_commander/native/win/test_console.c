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
static int event(HANDLE input, WORD code, DWORD modifiers, WCHAR ch) {
    INPUT_RECORD keys[2] = {{0}};
    DWORD n;
    keys[0].EventType=KEY_EVENT;
    keys[0].Event.KeyEvent.bKeyDown=TRUE;
    keys[0].Event.KeyEvent.wRepeatCount=1;
    keys[0].Event.KeyEvent.wVirtualKeyCode=code;
    keys[0].Event.KeyEvent.dwControlKeyState=modifiers;
    keys[0].Event.KeyEvent.uChar.UnicodeChar=ch;
    keys[1]=keys[0];
    keys[1].Event.KeyEvent.bKeyDown=FALSE;
    return WriteConsoleInputW(input, keys, 2, &n) && n==2;
}
static int key(HANDLE in, WORD code, DWORD modifiers) {
    return event(in,code,modifiers,code==VK_RETURN ? '\r' : code==VK_ESCAPE ? 27 :
                 code==VK_TAB ? '\t' : 0);
}
static int text(HANDLE in, const char *utf8) {
    WCHAR chars[512], *at;
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,utf8,-1,chars,512)) return 0;
    for (at=chars; *at; ++at)
        if (!event(in,0,0,*at)) return 0;
    return 1;
}
static int screen(HANDLE process, const char *utf8) {
    WCHAR want[512], row[512];
    DWORD start=GetTickCount();
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,utf8,-1,want,512)) return 0;
    while (GetTickCount()-start<12000 && WaitForSingleObject(process,30)==WAIT_TIMEOUT) {
        HANDLE output=CreateFileW(L"CONOUT$",GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE,
                                  NULL,OPEN_EXISTING,0,NULL);
        CONSOLE_SCREEN_BUFFER_INFO info;
        int match=0;
        if (output==INVALID_HANDLE_VALUE) return 0;
        if (GetConsoleScreenBufferInfo(output,&info)) {
            SHORT y;
            DWORD got;
            DWORD width=info.srWindow.Right-info.srWindow.Left+1;
            if (width>=512) width=511;
            for (y=info.srWindow.Top; y<=info.srWindow.Bottom; ++y) {
                COORD at={info.srWindow.Left,y};
                if (ReadConsoleOutputCharacterW(output,row,width,at,&got)) {
                    row[got]=0;
                    if (wcsstr(row,want)) { match=1; break; }
                }
            }
        }
        CloseHandle(output);
        if (match) return 1;
    }
    return 0;
}
static int regular(const WCHAR *path) {
    DWORD attributes=GetFileAttributesW(path);
    return attributes!=INVALID_FILE_ATTRIBUTES && !(attributes&FILE_ATTRIBUTE_DIRECTORY);
}
static int suite(HANDLE p, HANDLE in, const WCHAR *origin, const WCHAR *copy,
                 const WCHAR *created) {
    /* A drive smoke test preceded this suite. Return to the two fixtures
       using the path trail, which is independent for each pane. */
    if (!event(in,'B',LEFT_CTRL_PRESSED,2) ||
        !screen(p,"right.txt") || !key(in,VK_TAB,0) ||
        !event(in,'B',LEFT_CTRL_PRESSED,2) || !screen(p,"заказ.txt")) return 21;
    if (!key(in,VK_HOME,0) || !key(in,VK_DOWN,0) ||
        !key(in,VK_INSERT,0) || !screen(p,"1 selected") ||
        !key(in,VK_HOME,0) || !key(in,VK_DOWN,0) ||
        !key(in,VK_INSERT,0)) return 22;
    if (!key(in,VK_HOME,0) || !key(in,VK_DOWN,0) ||
        !key(in,VK_F3,0) || !screen(p,"Windows viewer 25")) return 23;
    if (!key(in,VK_ESCAPE,0) || !event(in,'G',LEFT_CTRL_PRESSED,7) ||
        !screen(p,"Find rows") || !text(in,"ЗАКАЗ") ||
        !key(in,VK_RETURN,0) || !screen(p,"2 / 2")) return 24;
    if (!key(in,VK_F5,0) || !screen(p,"Y Confirm") ||
        regular(copy) || !text(in,"y") || !screen(p,"Done") ||
        !regular(origin) || !regular(copy)) return 25;
    if (!DeleteFileW(copy) || !key(in,VK_F6,0) || !screen(p,"Y Confirm") ||
        !text(in,"y") || !screen(p,"Done") || regular(origin) || !regular(copy)) return 26;
    if (!key(in,VK_F7,0) || !screen(p,"Destination") ||
        !text(in,"Новая") || !screen(p,"Новая") ||
        !key(in,VK_RETURN,0) || !screen(p,"Y Confirm") ||
        !text(in,"y") || !screen(p,"Done") ||
        GetFileAttributesW(created)==INVALID_FILE_ATTRIBUTES) return 27;
    if (!key(in,VK_HOME,0) || !key(in,VK_DOWN,0) ||
        !key(in,VK_F8,0) || !screen(p,"Y Confirm") ||
        !text(in,"y") || !screen(p,"Done") ||
        GetFileAttributesW(created)!=INVALID_FILE_ATTRIBUTES) return 28;
    if (!event(in,'B',LEFT_ALT_PRESSED,'b') || !screen(p,"Bookmark saved") ||
        !event(in,'T',LEFT_ALT_PRESSED,'t') || !screen(p,"★") ||
        !key(in,VK_ESCAPE,0)) return 29;
    return 0;
}
static int fixture_file(const WCHAR *path, const char *bytes) {
    HANDLE file=CreateFileW(path,GENERIC_WRITE,0,NULL,CREATE_NEW,FILE_ATTRIBUTE_NORMAL,NULL);
    DWORD n=0;
    BOOL ok;
    if (file==INVALID_HANDLE_VALUE) return 0;
    ok=WriteFile(file,bytes,(DWORD)strlen(bytes),&n,NULL);
    CloseHandle(file);
    return ok && n==strlen(bytes);
}
static int mix(HANDLE process, HANDLE input) {
    if (!event(input,'N',LEFT_ALT_PRESSED,'n') || !screen(process,"[commander]")) return 31;
    if (!key(input,VK_HOME,0) || !key(input,VK_DOWN,0) || !key(input,VK_DOWN,0) ||
        !key(input,VK_DOWN,0) || !key(input,VK_RETURN,0) || !screen(process,"[desk]")) return 32;
    if (!key(input,VK_HOME,0) || !key(input,VK_RETURN,0) || !screen(process,"Task zero")) return 33;
    if (!key(input,VK_ESCAPE,0) || !screen(process,"right.txt")) return 34;
    return 0;
}
int main(void) {
    STARTUPINFOW si = {0};
    PROCESS_INFORMATION proc = {0};
    const char *status="message:\n    op: \"status\"\n\n";
    WCHAR app[4096], line[]=L"\"lmx_commander.exe\"";
    char name[50];
    DWORD code=0, n=GetModuleFileNameW(NULL,app,4096);
    WCHAR *tail, work[MAX_PATH], left[MAX_PATH], right[MAX_PATH];
    WCHAR origin[MAX_PATH], copy[MAX_PATH], created[MAX_PATH], rightItem[MAX_PATH];
    WCHAR order[40], newDir[40];
    HANDLE input;
    int rc=0;
    if (!n || n>4060 || !(tail=wcsrchr(app,L'\\'))) return 1;
    wcscpy(tail+1,L"lmx_commander.exe");
    sprintf(name,"test-%lu",GetCurrentProcessId());
    sprintf(pipeName,"\\\\.\\pipe\\LMX-%s",name);
    n=GetCurrentDirectoryW(MAX_PATH,work);
    if (!n || n>MAX_PATH-100) return 11;
    swprintf(work+wcslen(work),L"\\console-%lu-%lu",GetCurrentProcessId(),GetTickCount());
    if (!MultiByteToWideChar(CP_UTF8,0,"заказ.txt",-1,order,40) ||
        !MultiByteToWideChar(CP_UTF8,0,"Новая",-1,newDir,40)) return 11;
    swprintf(left,L"%ls\\Left",work);
    swprintf(right,L"%ls\\Right",work);
    swprintf(origin,L"%ls\\%ls",left,order);
    swprintf(copy,L"%ls\\%ls",right,order);
    swprintf(created,L"%ls\\%ls",left,newDir);
    swprintf(rightItem,L"%ls\\right.txt",right);
    if (!CreateDirectoryW(work,NULL) || !CreateDirectoryW(left,NULL) ||
        !CreateDirectoryW(right,NULL) || !fixture_file(origin,"Windows viewer 25\n") ||
        !fixture_file(rightItem,"right\n")) return 11;
    SetEnvironmentVariableW(L"LMX_COMMANDER_SOCKET",NULL);
    if (!SetEnvironmentVariableA("LMX_COMMANDER_PIPE",name) ||
        !SetEnvironmentVariableW(L"LMX_LEFT",left) || !SetEnvironmentVariableW(L"LMX_RIGHT",right)) return 2;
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
             !screen(proc.hProcess,"Places") || !key(input,VK_RETURN,0) ||
             !query(proc.hProcess,status,"side: \"left\"","left: \"/\"")) rc=7;
    else if (!key(input,VK_F2,LEFT_ALT_PRESSED) ||
             !screen(proc.hProcess,"Places") || !key(input,VK_RETURN,0) ||
             !query(proc.hProcess,status,"side: \"right\"","right: \"/\"")) rc=8;
    else rc=suite(proc.hProcess,input,origin,copy,created);
    if (!rc && getenv("LMX_COMMANDER_TEST_MIX")) rc=mix(proc.hProcess,input);
    if (!rc && (!key(input,VK_F10,0) || WaitForSingleObject(proc.hProcess,20000)!=WAIT_OBJECT_0 ||
             !GetExitCodeProcess(proc.hProcess,&code) || code)) rc=9;
    if (rc && WaitForSingleObject(proc.hProcess,0)==WAIT_TIMEOUT) {
        TerminateProcess(proc.hProcess,rc);
        WaitForSingleObject(proc.hProcess,5000);
    }
    CloseHandle(input);
    CloseHandle(proc.hProcess);
    if (!rc) {
        DeleteFileW(copy);
        DeleteFileW(rightItem);
        RemoveDirectoryW(left);
        RemoveDirectoryW(right);
        RemoveDirectoryW(work);
    }
    return rc;
}
