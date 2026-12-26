#ifndef LMX_TREE_AGENT_PORT_H
#define LMX_TREE_AGENT_PORT_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define LMX_AGENT_SETTINGS(X) \
    X("LMX_MIX_IP", "LMX_MIX_IP") \
    X("LMX_TREE_AGENT_KEYS", "LMX_MIX_KEYS") \
    X("LMX_MIX_PORT", "LMX_MIX_PORT") \
    X("LMX_TREE_AGENT_CHANNEL", "LMX_TREE_CHANNEL") \
    X("LMX_TREE_IP", "LMX_TREE_IP") \
    X("LMX_TREE_PORT", "LMX_TREE_PORT")

#define LMX_AGENT_LOCAL_SETTINGS(X) \
    X("LMX_TREE_TOKEN", "LMX_TREE_TOKEN") \
    X("LMX_WWM_LOCAL", "LMX_WWM_LOCAL")

#if defined(_WIN32)
#include <windows.h>
#include <wchar.h>

/* An agent has its own channel or uses the explicit loopback mode.
   Do not pass a bearer fallback when the owner or agent uses a channel.
   Compare directory identities so aliases cannot reuse the owner's keys. */
static int lmx_agent_channel(void) {
    const WCHAR *names[]={L"LMX_TREE_AGENT_CHANNEL", L"LMX_TREE_CHANNEL"};
    BY_HANDLE_FILE_INFORMATION info[2];
    int i;
    for (i=0;i<2;i++) {
        DWORD size=GetEnvironmentVariableW(names[i],NULL,0);
        WCHAR *path;
        HANDLE dir;
        BOOL ok;
        if (!size) {
            if (GetLastError()!=ERROR_ENVVAR_NOT_FOUND) return -1;
            if (i) return 1;
            if (GetEnvironmentVariableW(names[1],NULL,0) ||
                GetLastError()!=ERROR_ENVVAR_NOT_FOUND) return -1;
            return 0;
        }
        if (size<2 || size>32767) return -1;
        path=malloc(size*sizeof(WCHAR));
        if (!path) return -1;
        dir=INVALID_HANDLE_VALUE;
        if (GetEnvironmentVariableW(names[i],path,size)==size-1)
            dir=CreateFileW(path,FILE_READ_ATTRIBUTES,FILE_SHARE_READ|FILE_SHARE_WRITE|
                            FILE_SHARE_DELETE,NULL,OPEN_EXISTING,FILE_FLAG_BACKUP_SEMANTICS,NULL);
        free(path);
        if (dir==INVALID_HANDLE_VALUE) return -1;
        ok=GetFileInformationByHandle(dir,&info[i]);
        CloseHandle(dir);
        if (!ok || !(info[i].dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY)) return -1;
    }
    return info[0].dwVolumeSerialNumber==info[1].dwVolumeSerialNumber &&
           info[0].nFileIndexHigh==info[1].nFileIndexHigh &&
           info[0].nFileIndexLow==info[1].nFileIndexLow ? -1 : 1;
}

static HANDLE lmx_agent_job;
static void lmx_agent_stop(void) {
    if (lmx_agent_job) CloseHandle(lmx_agent_job);
    lmx_agent_job = NULL;
}
static size_t lmx_agent_setting(WCHAR *out, size_t room, const WCHAR *key, const WCHAR *name) {
    size_t prefix = wcslen(name);
    DWORD size;
    if (room <= prefix+2) return room;
    size=GetEnvironmentVariableW(key,out+prefix+1,(DWORD)(room-prefix-1));
    if (!size) return GetLastError()==ERROR_ENVVAR_NOT_FOUND ? 0 : room;
    if (size>=room-prefix-1) return room;
    memcpy(out,name,prefix*sizeof(WCHAR));
    out[prefix]='=';
    return prefix+size+2;
}
static int lmx_agent_start(void) {
    typedef BOOL (WINAPI *Init)(void *, DWORD, DWORD, SIZE_T *);
    typedef BOOL (WINAPI *Update)(void *, DWORD, DWORD_PTR, void *, SIZE_T, void *, SIZE_T *);
    typedef void (WINAPI *Drop)(void *);
    typedef HANDLE (WINAPI *Job)(LPSECURITY_ATTRIBUTES,LPCWSTR);
    typedef BOOL (WINAPI *Configure)(HANDLE,JOBOBJECTINFOCLASS,void *,DWORD);
    typedef BOOL (WINAPI *Assign)(HANDLE,HANDLE);
    HMODULE kernel=GetModuleHandleW(L"kernel32.dll");
    Init init=(Init)GetProcAddress(kernel,"InitializeProcThreadAttributeList");
    Update update=(Update)GetProcAddress(kernel,"UpdateProcThreadAttribute");
    Drop drop=(Drop)GetProcAddress(kernel,"DeleteProcThreadAttributeList");
    Job job=(Job)GetProcAddress(kernel,"CreateJobObjectW");
    Configure configure=(Configure)GetProcAddress(kernel,"SetInformationJobObject");
    Assign assign=(Assign)GetProcAddress(kernel,"AssignProcessToJobObject");
    struct { STARTUPINFOW si; void *attrs; } startup={0};
    JOBOBJECT_EXTENDED_LIMIT_INFORMATION limit={0};
    PROCESS_INFORMATION process={0};
    SECURITY_ATTRIBUTES sa={sizeof sa,NULL,TRUE};
    HANDLE inherit[3]={NULL,NULL,INVALID_HANDLE_VALUE};
    WCHAR *path=NULL,*line=NULL,*env=NULL;
    DWORD length=GetEnvironmentVariableW(L"LMX_TREE_AGENT",NULL,0);
    SIZE_T bytes=0;
    size_t at=0, size, prefix;
    int initialized=0, ok=0, channel;
    if (!length) return GetLastError()==ERROR_ENVVAR_NOT_FOUND;
    channel=lmx_agent_channel();
    if (channel<0) return 0;
    if (length>32764 || !init || !update || !drop || !job || !configure || !assign) return 0;
    path=calloc(length,sizeof(WCHAR));
    line=calloc(length+2,sizeof(WCHAR));
    env=calloc(32768,sizeof(WCHAR));
    if (!path || !line || !env || GetEnvironmentVariableW(L"LMX_TREE_AGENT",path,length)!=length-1)
        goto done;
    if (!((path[0]>='A' && path[0]<='Z') || (path[0]>='a' && path[0]<='z')) ||
        path[1]!=':' || (path[2]!='\\' && path[2]!='/') || wcschr(path,'"')) goto done;
    line[0]='"';
    wcscpy(line+1,path);
    line[length]='"';
    #define LMX_EXPORT(from,to) \
        size=lmx_agent_setting(env+at,32767-at,L##from,L##to); \
        if(size>=32767-at) goto done; \
        at+=size;
    LMX_AGENT_SETTINGS(LMX_EXPORT)
    if (!channel) {
        LMX_AGENT_LOCAL_SETTINGS(LMX_EXPORT)
    }
    #undef LMX_EXPORT
    const WCHAR mode[]=L"LMX_TREE_MODE=agent";
    /* Insert the mode before LMX_TREE_PORT in the sorted Windows block. */
    WCHAR *entry=env;
    while (*entry && _wcsicmp(entry,mode)<0) entry+=wcslen(entry)+1;
    if (at+sizeof(mode)/sizeof(mode[0])>=32768) goto done;
    memmove(entry+sizeof(mode)/sizeof(mode[0]),entry,(env+at-entry+1)*sizeof(WCHAR));
    memcpy(entry,mode,sizeof mode);
    at+=sizeof(mode)/sizeof(mode[0]);
    /* The loader needs SystemRoot for manifests. Obtain the directory
       from Windows so the caller cannot replace it in the environment. */
    static const WCHAR systemRoot[]=L"SystemRoot=";
    prefix=sizeof(systemRoot)/sizeof(systemRoot[0])-1;
    if (at+prefix+2>=32768) goto done;
    memcpy(env+at,systemRoot,prefix*sizeof(WCHAR));
    length=GetWindowsDirectoryW(env+at+prefix,(DWORD)(32767-at-prefix));
    if (!length || length>=32767-at-prefix) goto done;
    if (!DuplicateHandle(GetCurrentProcess(),GetStdHandle(STD_INPUT_HANDLE),
                         GetCurrentProcess(),&inherit[0],0,TRUE,DUPLICATE_SAME_ACCESS) ||
        !DuplicateHandle(GetCurrentProcess(),GetStdHandle(STD_OUTPUT_HANDLE),
                         GetCurrentProcess(),&inherit[1],0,TRUE,DUPLICATE_SAME_ACCESS)) goto done;
    inherit[2]=CreateFileW(L"NUL",GENERIC_WRITE,FILE_SHARE_READ|FILE_SHARE_WRITE,&sa,OPEN_EXISTING,0,NULL);
    if (inherit[2]==INVALID_HANDLE_VALUE) goto done;
    init(NULL,1,0,&bytes);
    if (!bytes || !(startup.attrs=malloc(bytes)) ||
        !init(startup.attrs,1,0,&bytes)) goto done;
    initialized=1;
    if (!update(startup.attrs,0,0x00020002,inherit,sizeof inherit,NULL,NULL)) goto done;
    lmx_agent_job=job(NULL,NULL);
    limit.BasicLimitInformation.LimitFlags=JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE;
    if (!lmx_agent_job ||
        !configure(lmx_agent_job,JobObjectExtendedLimitInformation,&limit,sizeof limit)) goto done;
    startup.si.cb=sizeof startup;
    startup.si.dwFlags=STARTF_USESTDHANDLES;
    startup.si.hStdInput=inherit[0];
    startup.si.hStdOutput=inherit[1];
    startup.si.hStdError=inherit[2];
    if (!CreateProcessW(path,line,NULL,NULL,TRUE,CREATE_SUSPENDED|CREATE_UNICODE_ENVIRONMENT|
                        CREATE_NO_WINDOW|0x00080000,env,NULL,&startup.si,&process)) goto done;
    if (!assign(lmx_agent_job,process.hProcess) || atexit(lmx_agent_stop)!=0 ||
        ResumeThread(process.hThread)==(DWORD)-1) {
        TerminateProcess(process.hProcess,1);
        goto done;
    }
    ok=1;
done:
    if (process.hThread) CloseHandle(process.hThread);
    if (process.hProcess) CloseHandle(process.hProcess);
    if (!ok) lmx_agent_stop();
    if (initialized) drop(startup.attrs);
    if (inherit[0]) CloseHandle(inherit[0]);
    if (inherit[1]) CloseHandle(inherit[1]);
    if (inherit[2]!=INVALID_HANDLE_VALUE) CloseHandle(inherit[2]);
    free(startup.attrs);
    free(env);
    free(line);
    free(path);
    return ok;
}
#else
#include <unistd.h>
#include <signal.h>
#include <sys/stat.h>
#if defined(__linux__)
#include <sys/prctl.h>
#endif
static int lmx_agent_channel(void) {
    const char *owner=getenv("LMX_TREE_CHANNEL");
    const char *agent=getenv("LMX_TREE_AGENT_CHANNEL");
    struct stat a,b;
    if (!agent) return owner ? -1 : 0;
    if (stat(agent,&a)!=0 || !S_ISDIR(a.st_mode)) return -1;
    if (!owner) return 1;
    if (stat(owner,&b)!=0 || !S_ISDIR(b.st_mode)) return -1;
    return a.st_dev==b.st_dev && a.st_ino==b.st_ino ? -1 : 1;
}

static pid_t lmx_agent_pid;
static void lmx_agent_stop(void) {
    if (lmx_agent_pid>0) kill(lmx_agent_pid,SIGTERM);
    lmx_agent_pid=0;
}
static int lmx_agent_start(void) {
    char *exe=getenv("LMX_TREE_AGENT");
    char *args[]={exe,NULL};
    #define LMX_COUNT(from,to) +1
    char *env[2 LMX_AGENT_SETTINGS(LMX_COUNT) LMX_AGENT_LOCAL_SETTINGS(LMX_COUNT)]
        ={"LMX_TREE_MODE=agent"};
    #undef LMX_COUNT
    int channel;
    size_t n=1;
    pid_t parent=getpid();
    pid_t child;
    if (!exe) return 1;
    channel=lmx_agent_channel();
    if (channel<0) return 0;
    if (exe[0]!='/' || access(exe,X_OK)!=0) return 0;
    /* Only the endpoint configuration and the agent's own identity are
       passed to execve. New owner settings cannot leak by default. */
    #define LMX_EXPORT(from,to) do { \
        const char *value=getenv(from); \
        if (value) { \
            size_t size=sizeof(to)+strlen(value)+1; \
            env[n]=malloc(size); \
            if (!env[n]) goto fail; \
            snprintf(env[n++],size,"%s=%s",to,value); \
        } \
    } while (0);
    LMX_AGENT_SETTINGS(LMX_EXPORT)
    if (!channel) {
        LMX_AGENT_LOCAL_SETTINGS(LMX_EXPORT)
    }
    #undef LMX_EXPORT
    /* Keep the child waitable until owner exit. Its PID cannot be reused. */
    if (atexit(lmx_agent_stop)!=0) goto fail;
    child=fork();
    if (child==0) {
#if defined(__linux__)
        if (prctl(PR_SET_PDEATHSIG,SIGTERM)!=0 || getppid()!=parent) _exit(1);
#else
        if (getppid()!=parent) _exit(1);
#endif
        execve(exe,args,env);
        _exit(3);
    }
    lmx_agent_pid=child;
fail:
    while (n>1) free(env[--n]);
    return lmx_agent_pid>0;
}
#endif

#undef LMX_AGENT_SETTINGS
#undef LMX_AGENT_LOCAL_SETTINGS
#endif
