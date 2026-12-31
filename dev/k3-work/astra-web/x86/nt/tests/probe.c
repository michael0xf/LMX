/* Run in a fresh writable directory. The second process owns both the
   visible test window and the deny-delete handle on the editor target. */
#include "prefix.h"
#include <stddef.h>
/* Optional fault injection is confined to this test executable. Exercise
   missing exports and unsupported rename classes on a recent Windows host.
   This does not simulate kernel semantics or replace an OS test. */
static int gaps;
static LONG NTAPI old_set(HANDLE h,void *io,void *data,ULONG size,ULONG kind) {
    typedef LONG (NTAPI *Set)(HANDLE,void *,void *,ULONG,ULONG);
    Set set=(Set)(void *)GetProcAddress(GetModuleHandleW(L"ntdll.dll"),"NtSetInformationFile");
    if (kind==65) return (LONG)0xc0000003;
    return set(h,io,data,size,kind);
}
static FARPROC WINAPI lookup(HMODULE m,const char *name) {
    if (gaps) {
        if (!strcmp(name,"CreatePseudoConsole")) return NULL;
        if (!strcmp(name,"NtSetInformationFile")) return (FARPROC)(void *)old_set;
        if (gaps==2 && (!strcmp(name,"InitializeProcThreadAttributeList") ||
                       !strcmp(name,"QueryFullProcessImageNameW") ||
                       !strcmp(name,"GetFinalPathNameByHandleW") ||
                       !strcmp(name,"BCryptGenRandom"))) return NULL;
    }
    return GetProcAddress(m,name);
}
#define GetProcAddress lookup
#include <port_tasks.h>
#include <port_sessions.h>

HWND nt_window(void) { return NULL; }
static int failures;
#define CHECK(v) do { if (!(v)) { ++failures; printf("FAIL line %d: %s (errno %d, win %lu)\n",__LINE__,#v,errno,GetLastError()); } } while (0)
static int contents(const char *path,const char *expected) {
    FILE *fp=fopen(path,"rb");
    if (!fp) return 0;
    char buf[100];
    size_t n=fread(buf,1,sizeof buf,fp);
    fclose(fp);
    return n==strlen(expected) && !memcmp(buf,expected,n);
}
static int put(int dir,const char *leaf,const char *s) {
    int fd=nc_openat(dir,leaf,O_CREAT|O_EXCL|O_WRONLY);
    if (fd<0) return 0;
    int ok=_write(fd,s,strlen(s))==(int)strlen(s);
    return nc_close(fd)==0 && ok;
}
static int window(void) {
    HANDLE f=CreateFileW(L"note.txt",GENERIC_READ,FILE_SHARE_READ,NULL,OPEN_EXISTING,0,NULL);
    if (f==INVALID_HANDLE_VALUE) return 2;
    HWND w=CreateWindowW(L"STATIC",L"nt32 lock",WS_OVERLAPPEDWINDOW|WS_VISIBLE,
                         20,20,220,90,NULL,NULL,GetModuleHandleW(NULL),NULL);
    if (!w) return 3;
    DWORD start=GetTickCount();
    while (IsWindow(w) && GetTickCount()-start<90000) {
        MSG m;
        while (PeekMessageW(&m,NULL,0,0,PM_REMOVE)) DispatchMessageW(&m);
        Sleep(20);
    }
    CloseHandle(f);
    return 0;
}
static int find_pid(DWORD pid) {
    int count=nc_tasks_refresh();
    for (int i=0;i<count;i++) if ((DWORD)nc_task_pid(i)==pid) return i;
    return -1;
}
static void files(int dir) {
    CHECK(put(dir,"note.txt","original"));
    CHECK(put(dir,"work","first"));
    CHECK(nc_rename_exclusive(dir,"work",dir,"note.txt")<0);
    CHECK(contents("note.txt","original") && contents("work","first"));
    CHECK(renameat(dir,"work",dir,"note.txt")==0 && contents("note.txt","first"));
    CHECK(put(dir,"work","second"));
    CHECK(renameat(dir,"work",dir,"note.txt")==0 && contents("note.txt","second"));
    CHECK(put(dir,"work","unsaved"));
    WCHAR exe[MAX_PATH],args[]=L"probe.exe --window";
    STARTUPINFOW si={0};
    PROCESS_INFORMATION pi={0};
    si.cb=sizeof si;
    CHECK(GetModuleFileNameW(NULL,exe,MAX_PATH)>0);
    CHECK(CreateProcessW(exe,args,NULL,NULL,FALSE,CREATE_NO_WINDOW,NULL,NULL,&si,&pi));
    if (!pi.hProcess) return;
    CloseHandle(pi.hThread);
    NcTaskSearch target={pi.dwProcessId,NULL};
    for (int n=0;n<200 && !target.window;n++) {
        Sleep(25);
        EnumWindows(nc_task_window,(LPARAM)&target);
    }
    int i=find_pid(pi.dwProcessId);
    printf("processes=%d child=%lu name=%s\n",nc_tasks_count,pi.dwProcessId,nc_task_name(i));
    CHECK(i>=0 && !_stricmp(nc_task_name(i),"probe.exe"));
    CHECK(target.window && nc_task_focus(i)==1);
    CHECK(renameat(dir,"work",dir,"note.txt")<0);
    CHECK(contents("note.txt","second") && contents("work","unsaved"));
    if (target.window) PostMessageW(target.window,WM_CLOSE,0,0);
    CHECK(WaitForSingleObject(pi.hProcess,5000)==WAIT_OBJECT_0);
    CloseHandle(pi.hProcess);
    CHECK(find_pid(pi.dwProcessId)<0);
    CHECK(nc_rename_exclusive(dir,"work",dir,"saved.txt")==0 && contents("saved.txt","unsaved"));
    CHECK(nc_make(dir,"tree")==0);
    int tree=nc_openat(dir,"tree",O_DIRECTORY);
    CHECK(tree>=0 && nc_make(tree,"Папка 1")==0);
    CHECK(tree>=0 && put(tree,"marker.txt","marker"));
    int child=nc_openat(tree,"Папка 1",O_DIRECTORY);
    CHECK(child>=0 && put(child,"Данные 2.txt","test"));
    int parent=nc_openat(child,"..",O_DIRECTORY);
    CmdFsStat a,b;
    CHECK(parent>=0 && fstat(parent,&a)==0 && fstat(tree,&b)==0 &&
          a.st_dev==b.st_dev && a.st_ino==b.st_ino);
    if (parent>=0) nc_close(parent);
    if (child>=0) nc_close(child);
    if (tree>=0) nc_close(tree);
}
static int read_until(int slot,const char *match,int *status) {
    DWORD start=GetTickCount();
    char buf[32768]={0};
    int used=0;
    while (GetTickCount()-start<12000) {
        if (used>24576) { memmove(buf,buf+used-8192,8192); used=8192; }
        int n=nc_win_read(slot,buf+used,sizeof buf-used-1);
        if (n>0) {
            used+=n;
            buf[used]=0;
            if (!status && strstr(buf,match)) return 1;
        } else if (n<0 && status && (*status=nc_win_wait(slot,0))>=0)
        {
            printf("status=%d stdout+stderr=%s\n",*status,buf);
            return strstr(buf,match) && strstr(buf,"OUT32") && strstr(buf,"ERR32");
        }
        Sleep(20);
    }
    return 0;
}
static void commands(void) {
    int status=-1;
    int slot=nc_win_spawn("tree","cmd.exe /d /c \"if exist marker.txt echo CWD32&echo OUT32&echo ERR32 1>&2\"",0,0,0);
    CHECK(slot>0 && read_until(slot,"CWD32",&status) && status==0);
    /* EXIT 23 still returns zero on NT 4 cmd. Use an actual executable
       returning a known non-zero code via the --run argument path. */
    slot=nc_win_script("tree","tree/marker.txt");
    CHECK(slot>0 && read_until(slot,"RUN32",&status) && status==23);
    slot=nc_win_spawn(".","cmd.exe /d /q",0,0,0);
    CHECK(slot>0);
    if (slot>0) {
        int i=find_pid(nc_child_pid(slot));
        CHECK(i>=0 && !_stricmp(nc_task_name(i),"cmd.exe"));
        CHECK(nc_task_focus(i)==0);
        CHECK(nc_win_wait(slot,2)==-1);
        for (int n=0;n<100 && nc_win_wait(slot,0)<0;n++) Sleep(25);
        CHECK(!nc_child_pid(slot));
    }
    CHECK(nc_win_local_shell(".","other",20,70)<0);
    for (int pass=0;pass<2;pass++) {
        slot=nc_win_local_shell(".",pass?"CMD.EXE":"cmd",20,70);
        CHECK(slot>0);
        if (slot<1) continue;
        const char input[]="cd tree\rset TX=32\recho NT%TX%OK\r";
        CHECK(nc_win_write(slot,input,sizeof input-1)==sizeof input-1);
        CHECK(read_until(slot,"NT32OK",NULL));
        CHECK(nc_win_size(slot,18,62)==0);
        const char verify[]="if exist marker.txt echo IN%TX%DIR\r";
        CHECK(nc_win_write(slot,verify,sizeof verify-1)==sizeof verify-1);
        CHECK(read_until(slot,"IN32DIR",NULL));
        if (!pass) {
            CHECK(nc_win_write(slot,"exit\r",5)==5);
            for (int n=0;n<200 && nc_win_wait(slot,0)<0;n++) Sleep(25);
        } else CHECK(nc_win_wait(slot,1)>=0);
        CHECK(!nt_tty_active(slot) && !nc_child_pid(slot));
    }
}
int nt_commander_main(int argc,char **argv) {
    if (argc==2 && !strcmp(argv[1],"--window")) return window();
    if (argc==3 && !strcmp(argv[1],"--run")) {
        if (!contents(argv[2],"marker") || !contents("marker.txt","marker")) return 1;
        puts("OUT32 RUN32");
        fputs("ERR32\n",stderr);
        return 23;
    }
    if (argc==2 && !strcmp(argv[1],"--no-pty-ex")) gaps=1;
    if (argc==2 && !strcmp(argv[1],"--no-attrs")) gaps=2;
    setvbuf(stdout,NULL,_IONBF,0);
    if (gaps) printf("API omissions mode %d (test only)\n",gaps);
    printf("nt32 %u.%u, Toolhelp=%d attributes=%d final=%d ConPTY=%d\n",
           LOBYTE(LOWORD(GetVersion())),HIBYTE(LOWORD(GetVersion())),
           !!GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"Process32FirstW"),
           !!GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"InitializeProcThreadAttributeList"),
           !!GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"GetFinalPathNameByHandleW"),
           nc_conpty_available());
    unsigned char random[16];
    CHECK(nc_win_random16(random));
    if (GetFileAttributesW(L"junction")!=INVALID_FILE_ATTRIBUTES) {
        int link=nc_openat(AT_FDCWD,"junction",O_DIRECTORY);
        CHECK(link<0 && errno==ELOOP);
        if (link>=0) nc_close(link);
        puts("junction checked");
    }
    if (!CreateDirectoryW(L"ntcheck",NULL) || !SetCurrentDirectoryW(L"ntcheck")) {
        puts("Use a fresh writable folder");
        return 2;
    }
    int dir=nc_openat(AT_FDCWD,".",O_DIRECTORY);
    CHECK(dir>=0);
    if (dir>=0) { files(dir); nc_close(dir); }
    puts("files and process switch complete");
    commands();
    nc_tasks_clear();
    printf("nt32 failures=%d\n",failures);
    return failures!=0;
}
