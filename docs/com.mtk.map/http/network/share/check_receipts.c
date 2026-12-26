/* Build with -std=c99 -Werror -Wimplicit-function-declaration. On Windows
   add ../win/pins_advapi32.def. Run from a new temporary directory. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#ifdef __APPLE__
#define _DARWIN_C_SOURCE
#endif
#include "port_receipts.h"
#include <assert.h>
#ifdef NDEBUG
#error Assertions are required
#endif

#ifdef _WIN32
static char parent[4*MAX_PATH],root[4*MAX_PATH];
static void fixture(int child) {
    WCHAR path[MAX_PATH];
    if (!child) assert(CreateDirectoryW(L"ncr-test",NULL) && SetCurrentDirectoryW(L"ncr-test"));
    DWORD n=GetCurrentDirectoryW(MAX_PATH,path);
    assert(n && n+10<MAX_PATH);
    wcscat(path,L"\\private");
    assert(WideCharToMultiByte(CP_UTF8,0,path,-1,parent,sizeof parent,NULL,NULL)>0);
    path[n]=0;
    wcscat(path,L"\\export");
    assert(WideCharToMultiByte(CP_UTF8,0,path,-1,root,sizeof root,NULL,NULL)>0);
    if (!child) {
        MixPinDir *d=lmx_pins_open(parent,1);
        assert(d && CreateDirectoryW(path,NULL));
        lmx_pins_close(d);
    }
}
static void locked(void) {
    WCHAR exe[MAX_PATH],cmd[]=L"test.exe busy";
    STARTUPINFOW start={0};
    PROCESS_INFORMATION proc={0};
    start.cb=sizeof start;
    DWORD status=1;
    assert(GetModuleFileNameW(NULL,exe,MAX_PATH) &&
           CreateProcessW(exe,cmd,NULL,NULL,FALSE,0,NULL,NULL,&start,&proc));
    assert(WaitForSingleObject(proc.hProcess,10000)==WAIT_OBJECT_0 &&
           GetExitCodeProcess(proc.hProcess,&status) && !status);
    CloseHandle(proc.hThread);
    CloseHandle(proc.hProcess);
}
#else
#include <sys/wait.h>
static char parent[PATH_MAX],root[PATH_MAX];
static void fixture(int child) {
    assert(!child);
    umask(077);
    assert(!mkdir("ncr-test",0700) && !chdir("ncr-test") &&
           !mkdir("private",0700) && !mkdir("export",0700));
    assert(realpath("private",parent) && realpath("export",root));
}
static void locked(void) {
    pid_t pid=fork();
    int status;
    assert(pid>=0);
    if (pid==0) {
        ncr_close();
        _exit(ncr_open(parent,root)?1:0);
    }
    assert(waitpid(pid,&status,0)==pid && WIFEXITED(status) && !WEXITSTATUS(status));
}
#endif

static void foreign(const char *name) {
    FILE *stream=fopen(name,"wb");
    assert(stream && fwrite("other",1,5,stream)==5 && !fclose(stream));
}
static void still_there(const char *name) {
    char data[6];
    FILE *stream=fopen(name,"rb");
    assert(stream && fread(data,1,6,stream)==5 && !memcmp(data,"other",5) && !fclose(stream));
}
/* Simulate an interrupted payload write after saving the staging marker. */
static void partial(void) {
    int missing;
    NcrFile h=ncr_file("00.next",1,&missing);
    uint64_t id;
    size_t size;
    unsigned char head[NCR_HEAD],first=17;
    assert(h!=NCR_INVALID && ncr_meta(h,&id,&size));
    ncr_header(head,0,NCR_MAX,id);
    assert(ncr_io(h,head,sizeof head,1) && ncr_io(h,&first,1,1) &&
           ncr_sync(h) && ncr_done(h));
}
int main(int argc,char **argv) {
    unsigned char data[NCR_MAX],out[NCR_MAX];
    fixture(argc>1);
    if (argc>1) return strcmp(argv[1],"busy") || ncr_open(parent,root);
    assert(!ncr_open(parent,parent) && !ncr_open("private",root));
    assert(ncr_open(parent,root));
    locked();
    assert(!ncr_open(parent,root));
    assert(ncr_get(-1,out,sizeof out)<0 && !ncr_put(32,data,sizeof data) &&
           !ncr_put(0,data,NCR_MAX+1) && !ncr_put(0,data,0));
    for (int i=0;i<NCR_SLOTS;i++) {
        memset(data,i,sizeof data);
        assert(!ncr_get(i,out,sizeof out) && ncr_put(i,data,sizeof data));
    }
    memset(data,99,sizeof data);
    assert(ncr_put(0,data,sizeof data) && ncr_get(0,out,1)<0);
    partial();
    ncr_close();
    foreign("private/uploads/00.next.backup");
    assert(ncr_open(parent,root));
    still_there("private/uploads/00.next.backup");
    for (int i=0;i<NCR_SLOTS;i++) {
        memset(data,i?i:99,sizeof data);
        assert(ncr_get(i,out,sizeof out)==1 && !memcmp(out,data,sizeof out));
    }
    assert(ncr_put(0,data,sizeof data));
    puts("PASS exclusive writer, 32 slots, durable replacement, interrupted payload");
    ncr_close();
    foreign("private/uploads/00.next");
    assert(!ncr_open(parent,root));
    still_there("private/uploads/00.next");
    assert(!remove("private/uploads/00.next"));
    assert(!rename("private/uploads/02.save","private/uploads/02.old"));
    foreign("private/uploads/02.save");
    assert(ncr_open(parent,root));
    assert(ncr_get(2,out,sizeof out)==-1 && !ncr_put(2,data,sizeof data));
    still_there("private/uploads/02.save");
    assert(!remove("private/uploads/02.save"));
    assert(!rename("private/uploads/03.save","private/uploads/02.save"));
    assert(ncr_get(2,out,sizeof out)==-1 && !ncr_put(2,data,sizeof data));
    assert(!rename("private/uploads/02.save","private/uploads/03.save"));
    assert(!rename("private/uploads/02.old","private/uploads/02.save"));
    assert(ncr_get(2,out,sizeof out)==1 && out[0]==2);
    ncr_close();
    puts("PASS unrelated tails, foreign replacements, wrong slot");
#ifndef _WIN32
    assert(!link("private/uploads/02.save","private/uploads/02.link"));
    assert(ncr_open(parent,root));
    assert(ncr_get(2,out,sizeof out)==-1 && !ncr_put(2,data,sizeof data));
    assert(!unlink("private/uploads/02.link"));
    assert(!symlink("02.save","private/uploads/02.next"));
    assert(!ncr_put(2,data,sizeof data));
    ncr_close();
    assert(!ncr_open(parent,root) && !unlink("private/uploads/02.next"));
    assert(!chmod("private",0755) && !ncr_open(parent,root));
    assert(!chmod("private",0700) && ncr_open(parent,root));
    assert(ncr_get(2,out,sizeof out)==1 && out[0]==2);
    ncr_close();
    puts("PASS hard link, symlink and nonprivate parent refused");
#endif
    return 0;
}
