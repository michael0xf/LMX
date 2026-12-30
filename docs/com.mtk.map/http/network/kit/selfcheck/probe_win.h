/* Use only wide paths for the kit, the private tree and child settings.
   Fixed ASCII file names in check.file are relative to the private cwd. */
#include <windows.h>
#include <wchar.h>
static WCHAR sc_root[MAX_PATH], sc_tmp[MAX_PATH], sc_env[14*MAX_PATH];
static WCHAR *sc_environment(void) {
    WCHAR *env=malloc(sizeof sc_env);
    if (env) memcpy(env,sc_env,sizeof sc_env);
    return env;
}
#define NC_OWNER_TERMINAL
#include "sessions.h"

static unsigned sc_tick(void) { return GetTickCount(); }

static int sc_prepare(void) {
    DWORD n=GetEnvironmentVariableW(L"LMX_CHECK_KIT",sc_root,MAX_PATH);
    WCHAR base[MAX_PATH];
    if (!n || n>=MAX_PATH-32 || sc_root[1]!=':') return 0;
    n=GetEnvironmentVariableW(L"LMX_CHECK_DATA",base,MAX_PATH);
    if (!n || n>=MAX_PATH-100) return 0;
    unsigned char random[16];
    if (!nc_win_random16(random)) return 0;
    wcscpy(sc_tmp,base);
    wcscat(sc_tmp,L"\\mix-check-");
    n=(DWORD)wcslen(sc_tmp);
    for (int i=0;i<16;i++) {
        sc_tmp[n++]=L"0123456789abcdef"[random[i]>>4];
        sc_tmp[n++]=L"0123456789abcdef"[random[i]&15];
    }
    sc_tmp[n]=0;
    if (!CreateDirectoryW(sc_tmp,NULL)) { sc_tmp[0]=0; return 0; }
    return SetCurrentDirectoryW(sc_tmp) && CreateDirectoryW(L"Left",NULL) &&
           CreateDirectoryW(L"Right",NULL);
}

static int sc_clear(const WCHAR *path) {
    WCHAR file[MAX_PATH];
    WIN32_FIND_DATAW entry;
    size_t n=wcslen(path);
    if (n+3>=MAX_PATH) return 0;
    wcscpy(file,path);
    wcscat(file,L"\\*");
    HANDLE h=FindFirstFileW(file,&entry);
    if (h!=INVALID_HANDLE_VALUE) {
        do {
            if (!wcscmp(entry.cFileName,L".") || !wcscmp(entry.cFileName,L"..")) continue;
            if (n+wcslen(entry.cFileName)+2>=MAX_PATH) { FindClose(h);return 0; }
            wcscpy(file+n+1,entry.cFileName);
            if (!(entry.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY)) DeleteFileW(file);
            else if (entry.dwFileAttributes&FILE_ATTRIBUTE_REPARSE_POINT) RemoveDirectoryW(file);
            else sc_clear(file);
        } while (FindNextFileW(h,&entry));
        FindClose(h);
    }
    return RemoveDirectoryW(path)!=0;
}
static int sc_remove(void) {
    if (!sc_tmp[0]) return 1;
    if (!SetCurrentDirectoryW(sc_root)) return 0;
    for (int i=0;i<30;i++) {
        if (sc_clear(sc_tmp)) return 1;
        Sleep(50);
    }
    return 0;
}

static WCHAR *sc_ascii(WCHAR *p,const char *src) {
    while (*src) *p++=(WCHAR)(*src=='/'?'\\':*src),src++;
    *p=0;
    return p;
}
static WCHAR *sc_setting(WCHAR *p,const WCHAR *key,const WCHAR *base,const char *value) {
    wcscpy(p,key); p+=wcslen(key);
    if (base) { wcscpy(p,base);p+=wcslen(base); }
    if (value) { if (base) *p++='\\'; p=sc_ascii(p,value); }
    *p++=0;
    return p;
}

static int sc_spawn(int slot,int tty,const char *rel,const char *home,
                    const char *verb,const char *ip,const char *port,const char *key) {
    WCHAR exe[MAX_PATH],line[2*MAX_PATH],profile[MAX_PATH],system[MAX_PATH];
    UINT n=GetWindowsDirectoryW(system,MAX_PATH);
    if (!n || n>=MAX_PATH) return 0;
    wcscpy(exe,sc_root); wcscat(exe,L"\\");
    sc_ascii(exe+wcslen(exe),rel); wcscat(exe,L".exe");
    wcscpy(line,L"\""); wcscat(line,exe); wcscat(line,L"\"");
    if (verb) {
        wcscat(line,L" "); sc_ascii(line+wcslen(line),verb);
        if (ip) {
            wcscat(line,L" "); sc_ascii(line+wcslen(line),ip);
            if (port) {
                wcscat(line,L" "); sc_ascii(line+wcslen(line),port);
            }
        }
    }
    wcscpy(profile,sc_tmp); wcscat(profile,L"\\");
    sc_ascii(profile+wcslen(profile),home);
    WCHAR *p=sc_setting(sc_env,L"HOME=",sc_tmp,NULL);
    p=sc_setting(p,L"LMX_APP_DIR=",sc_tmp,NULL);
    p=sc_setting(p,L"LMX_KIT_HOME=",profile,NULL);
    p=sc_setting(p,L"LMX_LEFT=",NULL,"Left");
    p=sc_setting(p,L"LMX_RIGHT=",NULL,"Right");
    if (key) {
        p=sc_setting(p,L"LMX_TREE_CHANNEL=",profile,key);
        p=sc_setting(p,L"LMX_TREE_IP=",NULL,"127.0.0.1");
        p=sc_setting(p,L"LMX_TREE_MODE=",NULL,"panel");
        p=sc_setting(p,L"LMX_TREE_PORT=",NULL,port);
    }
    p=sc_setting(p,L"SystemRoot=",system,NULL);
    p=sc_setting(p,L"TEMP=",sc_tmp,NULL);
    p=sc_setting(p,L"TERM=",NULL,"xterm-256color");
    p=sc_setting(p,L"TMP=",sc_tmp,NULL);
    *p=0;
    /* A child of lmx inherits the console. A Windows GUI does not attach
       to ConPTY, so read its script output via the standard pipes.
       Keep the JSON client on its own redirected byte streams. */
    int console = tty || (verb && strcmp(rel, "window/lmx") != 0);
    return nc_win_create(slot,exe,line,sc_tmp,!!key,console,32,110)==slot;
}
/* ConPTY encodes a console transcript as VT. Its initial cursor or title
   escape may span reads. Discard only controls, never any JSON client data. */
static int sc_receive(int slot,char *buf,int n) {
    static int state[7], text[7];
    int got=nc_win_read(slot,buf,n);
    if (!got) Sleep(10);
    if (got<=0 || slot==5) return got;
    int out=0;
    for (int i=0;i<got;i++) {
        unsigned char b=buf[i];
        switch (state[slot]) {
        case 0:
            if (b==27) { state[slot]=1; continue; }
            if (b>=32) { buf[out++]=(char)b; text[slot]=1; continue; }
            if (b!='\n' && b!='\r') continue;
            break;
        case 1:
            state[slot]=b=='['?2:(b==']'?3:0);
            continue;
        case 2:
            if (b<64 || b>126) continue;
            state[slot]=0;
            if (b!='H' && b!='f' && b!='E') continue;
            break;
        case 3: state[slot]=b==7?0:(b==27?4:3); continue;
        default: state[slot]=b=='\\'?0:3; continue;
        }
        if (text[slot]) { buf[out++]='\n'; text[slot]=0; }
    }
    return out;
}
static int sc_input(int slot,const char *data,int n) {
    return nc_win_write(slot,data,n)==n;
}
static int sc_stop(int slot,int cancel) {
    unsigned start=sc_tick();
    if (!nc_processes[slot].process) return cancel;
    if (!cancel) {
        char discard[4096];
        while (sc_tick()-start<SC_WAIT_MS) {
            nc_win_read(slot,discard,sizeof discard);
            int status=nc_win_wait(slot,0);
            if (status>=0) return status==0;
            Sleep(10);
        }
    }
    nc_win_wait(slot,1);
    return cancel;
}
