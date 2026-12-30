/* Machine kit launcher. No shell command interpolation and no key contents
   in this process. Start the same Tool-built applications from any cwd. */
#define _GNU_SOURCE
#include <port_wwm_addr.h>
#define LMX_KIT_LAUNCHER 1
#include "../../../../../lmx-dev/libraries/install/lmx_app_root.h"
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <errno.h>
#ifdef _WIN32
#include <windows.h>
#include <wchar.h>
#define SEP "\\"
#define EXE ".exe"
#define CAP (4*MAX_PATH)
#else
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>
#include <fcntl.h>
#include <limits.h>
#ifdef __APPLE__
#include <mach-o/dyld.h>
#endif
#define SEP "/"
#define EXE ""
#define CAP PATH_MAX
#endif

static const char denied[] =
    "message:\n    id: \"exports\"\n    expression:\n        share:\n            slot2: \"\"\n";

static void stop(const char *message) {
    fprintf(stderr,"LMX: %s\n",message);
    exit(2);
}
static void setting_failed(void) { stop("Cannot prepare the process environment."); }

static void join(char *out,const char *base,const char *leaf) {
    int n=snprintf(out,CAP,"%s%s%s",base,SEP,leaf);
    if (n<0 || n>=CAP) stop("Path too long.");
}
#ifdef _WIN32
static void wide(const char *src,WCHAR *dst) {
    if (!MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,src,-1,dst,MAX_PATH))
        stop("Invalid or long Windows path.");
}
static void utf8(const WCHAR *src,char *dst) {
    if (!WideCharToMultiByte(CP_UTF8,0,src,-1,dst,CAP,NULL,NULL)) stop("Invalid path.");
}
static void read_setting(const char *name,char *dst) {
    WCHAR key[MAX_PATH],value[MAX_PATH];
    wide(name,key);
    SetLastError(ERROR_SUCCESS);
    DWORD n=GetEnvironmentVariableW(key,value,MAX_PATH);
    if (n>=MAX_PATH) setting_failed();
    if (!n) { dst[0]=0; return; }
    utf8(value,dst);
}
static void set(const char *name,const char *value) {
    WCHAR key[MAX_PATH],out[MAX_PATH];
    wide(name,key);
    if (value) wide(value,out);
    if (!SetEnvironmentVariableW(key,value?out:NULL) &&
        (value || GetLastError()!=ERROR_ENVVAR_NOT_FOUND)) setting_failed();
}
static int absolute(const char *p) {
    return *p && p[1]==':' && (p[2]=='/' || p[2]=='\\');
}
static void binary(char *out) {
    WCHAR path[MAX_PATH];
    DWORD n=GetModuleFileNameW(NULL,path,MAX_PATH);
    if (!n || n>=MAX_PATH) stop("Cannot locate lmx.exe.");
    utf8(path,out);
}
/* Canonicalize through a real local handle, including parent junctions.
   Store only this resolved name in the child's environment. */
static void resolve(const char *src,char *out,int folder) {
    WCHAR name[MAX_PATH],target[MAX_PATH+4];
    typedef DWORD (WINAPI *FinalPath)(HANDLE,LPWSTR,DWORD,DWORD);
    FinalPath fn=(FinalPath)GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"GetFinalPathNameByHandleW");
    wide(src,name);
    HANDLE h=CreateFileW(name,FILE_READ_ATTRIBUTES,
        FILE_SHARE_READ|FILE_SHARE_WRITE|FILE_SHARE_DELETE,NULL,OPEN_EXISTING,
        FILE_FLAG_BACKUP_SEMANTICS|FILE_FLAG_OPEN_REPARSE_POINT,NULL);
    BY_HANDLE_FILE_INFORMATION info;
    if (h==INVALID_HANDLE_VALUE || !fn || GetFileType(h)!=FILE_TYPE_DISK ||
        !GetFileInformationByHandle(h,&info) ||
        (info.dwFileAttributes&FILE_ATTRIBUTE_REPARSE_POINT) ||
        !!(info.dwFileAttributes&FILE_ATTRIBUTE_DIRECTORY)!=folder ||
        (!folder && info.nNumberOfLinks!=1)) stop("Use a local path without reparse points.");
    DWORD n=fn(h,target,MAX_PATH+4,0);
    CloseHandle(h);
    if (n<7 || n>=MAX_PATH+4 || wcsncmp(target,L"\\\\?\\",4) || target[5]!=':')
        stop("Cannot resolve local path.");
    utf8(target+4,out);
}
static int inside(const char *root,const char *path) {
    WCHAR a[MAX_PATH],b[MAX_PATH];
    wide(root,a); wide(path,b);
    size_t n=wcslen(a);
    return !_wcsnicmp(a,b,n) && (!b[n] || b[n]=='\\' || a[n-1]=='\\');
}
static void ensure_directory(const char *dir) {
    WCHAR name[MAX_PATH];
    wide(dir,name);
    if (!CreateDirectoryW(name,NULL) && GetLastError()!=ERROR_ALREADY_EXISTS)
        stop("Cannot create directory.");
}
static void initialize(const char *path,const char *data) {
    size_t len=strlen(data);
    WCHAR name[MAX_PATH]; DWORD n;
    wide(path,name);
    HANDLE h=CreateFileW(name,GENERIC_WRITE,0,NULL,CREATE_NEW,FILE_ATTRIBUTE_NORMAL,NULL);
    if (h==INVALID_HANDLE_VALUE && GetLastError()==ERROR_FILE_EXISTS) return;
    if (h==INVALID_HANDLE_VALUE || !WriteFile(h,data,(DWORD)len,&n,NULL) ||
        n!=len || !FlushFileBuffers(h) || !CloseHandle(h)) stop("Cannot initialize private settings.");
}
static int launch_process(char **args,int detached) {
    WCHAR command[32768],exe[MAX_PATH],arg[MAX_PATH];
    STARTUPINFOW startup={0};
    PROCESS_INFORMATION proc={0};
    startup.cb=sizeof startup;
    wide(args[0],exe);
    command[0]=0;
    for (int i=0;args[i];++i) {
        wide(args[i],arg);
        /* A path ending in a backslash must not escape the closing quote.
           Each final backslash has to be doubled in the Windows command line. */
        size_t n=wcslen(arg),tail=0;
        while (tail<n && arg[n-1-tail]==L'\\') ++tail;
        if (wcschr(arg,L'"') || wcslen(command)+n+tail+4>sizeof command/sizeof command[0])
            stop("Invalid argument.");
        if (i) wcscat(command,L" ");
        wcscat(command,L"\""); wcscat(command,arg);
        wcscat(command,arg+n-tail); wcscat(command,L"\"");
    }
    /* The window must not share Far's console or keep its pipes open. */
    DWORD flags=detached?DETACHED_PROCESS:0;
    if (!CreateProcessW(exe,command,NULL,NULL,FALSE,flags,NULL,NULL,&startup,&proc))
        stop("Cannot start application. Check the kit and window DLLs.");
    CloseHandle(proc.hThread);
    if (detached) { CloseHandle(proc.hProcess); return 0; }
    DWORD result=1;
    WaitForSingleObject(proc.hProcess,INFINITE);
    GetExitCodeProcess(proc.hProcess,&result);
    CloseHandle(proc.hProcess);
    return (int)result;
}
static int launch(char **args) { return launch_process(args,0); }
static int launch_gui(char **args) {
    return launch_process(args,getenv("LMX_KIT_FOREGROUND")==NULL);
}
#else
static int absolute(const char *p) { return *p=='/'; }
static void read_setting(const char *name,char *dst) {
    const char *s=getenv(name);
    if (s && strlen(s)>=CAP) setting_failed();
    strcpy(dst,s?s:"");
}
static void set(const char *name,const char *value) {
    if (value?setenv(name,value,1):unsetenv(name)) setting_failed();
}
static void binary(char *out) {
#ifdef __APPLE__
    uint32_t len=CAP;
    if (_NSGetExecutablePath(out,&len)) stop("Cannot locate lmx.");
#else
    ssize_t n=readlink("/proc/self/exe",out,CAP);
    if (n<=0 || n>=CAP) stop("Cannot locate lmx.");
    out[n]=0;
#endif
}
static void resolve(const char *src,char *out,int folder) {
    struct stat info;
    if (lstat(src,&info) || (folder?!S_ISDIR(info.st_mode):(!S_ISREG(info.st_mode) || info.st_nlink!=1)) ||
        !realpath(src,out)) stop("Use an existing path without a final symlink or extra hard links.");
}
static int inside(const char *root,const char *path) {
    size_t n=strlen(root);
    return !strncmp(root,path,n) && (!path[n] || path[n]=='/' || n==1);
}
static void ensure_directory(const char *dir) {
    if (mkdir(dir,0700) && errno!=EEXIST) stop("Cannot create directory.");
}
static void initialize(const char *path,const char *data) {
    size_t len=strlen(data);
    int fd=open(path,O_WRONLY|O_CREAT|O_EXCL|O_NOFOLLOW,0600);
    if (fd<0 && errno==EEXIST) return;
    if (fd<0 || write(fd,data,len)!=(ssize_t)len || fsync(fd) || close(fd))
        stop("Cannot initialize private settings.");
}
static int launch(char **args) {
    execv(args[0],args);
    stop("Cannot start application. Check the kit and execute permissions.");
    return 2;
}
/* Wait only for exec, not for the window to close. A pipe with a
   close-on-exec writer lets the parent report startup failures and works
   even when Far or another caller redirects the standard streams. */
static int launch_gui(char **args) {
    if (getenv("LMX_KIT_FOREGROUND")) return launch(args);
#ifdef __APPLE__
    /* The Finder wrapper and the CLI trampoline already detach. */
    if (!isatty(STDIN_FILENO) || !isatty(STDOUT_FILENO)) return launch(args);
#endif
    int channel[2];
    if (pipe(channel)) stop("Cannot prepare the window launcher.");
    int notify=fcntl(channel[1],F_DUPFD_CLOEXEC,3);
    close(channel[1]);
    if (notify<0) stop("Cannot prepare the window launcher.");
    pid_t pid=fork();
    if (pid<0) stop("Cannot start application.");
    if (!pid) {
        close(channel[0]);
        int sink=open("/dev/null",O_RDWR);
        if (sink>=0 && setsid()>=0 &&
            dup2(sink,0)>=0 && dup2(sink,1)>=0 && dup2(sink,2)>=0) {
            if (sink>2) close(sink);
            execv(args[0],args);
        }
        while (write(notify,"!",1)<0 && errno==EINTR) {}
        _exit(127);
    }
    close(notify);
    char error;
    ssize_t n;
    do { n=read(channel[0],&error,1); } while (n<0 && errno==EINTR);
    close(channel[0]);
    if (n) stop("Cannot start application. Check the kit and execute permissions.");
    return 0;
}
#endif

static void kit_data(char *out) {
    char app[CAP],dir[CAP];
    if (!lmx_app_root(app,sizeof app)) stop("Cannot locate the LMX data directory.");
    join(dir,app,"data");
    ensure_directory(dir);
    resolve(dir,out,1);
#ifndef _WIN32
    struct stat info;
    if (stat(out,&info) || info.st_uid!=geteuid() || (info.st_mode&0022))
        stop("Use a private data directory beside lmx.");
#endif
}
static void profile(char *out) {
    char tmp[CAP],base[CAP];
    read_setting("LMX_KIT_HOME",tmp);
    if (!*tmp) {
        kit_data(base);
        join(tmp,base,"machines");
    }
    if (!absolute(tmp)) stop("LMX_KIT_HOME must be an absolute path.");
    ensure_directory(tmp);
    resolve(tmp,out,1);
#ifndef _WIN32
    struct stat info;
    if (stat(out,&info) || info.st_uid!=geteuid() || (info.st_mode&07777)!=0700)
        stop("Your private profile must have mode 0700.");
#endif
}
/* Default grants belong to one specific export. Changing the shared
   directory must never silently grant access with the previous policy. */
static void bind_policy(const char *home,const char *root) {
    char path[CAP],file[CAP],saved[CAP];
    join(path,home,"exports.path");
    initialize(path,root);
    resolve(path,file,0);
#ifdef _WIN32
    WCHAR widefile[MAX_PATH];
    wide(file,widefile);
    FILE *input=_wfopen(widefile,L"rb");
#else
    FILE *input=fopen(file,"rb");
#endif
    if (!input) stop("Cannot read the shared directory setting.");
    size_t n=fread(saved,1,sizeof saved,input);
    if (ferror(input) || fclose(input) || n!=strlen(root) || memcmp(saved,root,n))
        stop("Different directory. Set LMX_SHARE_POLICY to a separate policy file.");
}
static void owner_paths(const char *folder,const char *home,const char *app) {
    char root[CAP],path[CAP],policy[CAP],program[CAP];
    if (!absolute(folder)) stop("Choose an absolute path for the shared folder.");
    if (inside(home,folder) || inside(app,folder))
        stop("Choose a separate folder for sharing.");
    ensure_directory(folder);
    resolve(folder,root,1);
    if (inside(root,home) || inside(home,root) || inside(root,app) || inside(app,root))
        stop("Keep the kit and private profiles separate from the shared folder.");
    read_setting("LMX_SHARE_POLICY",path);
    if (!*path) {
        join(path,home,"exports.lmx");
        bind_policy(home,root);
        initialize(path,denied);
    }
    if (!absolute(path)) stop("Policy path must be absolute.");
    resolve(path,policy,0);
    if (inside(root,policy)) stop("The policy must stay outside the shared folder.");
    set("LMX_SHARE_POLICY",policy);
    set("LMX_SHARE_ROOT",root);
    read_setting("LMX_SHARE_PROGRAM",path);
    if (*path) {
        if (!absolute(path)) stop("Choose one absolute program path.");
        resolve(path,program,0);
        if (inside(root,program)) stop("The program must stay outside the shared folder.");
#ifndef _WIN32
        if (access(program,X_OK)) stop("Program is not executable.");
#endif
        set("LMX_SHARE_PROGRAM",program);
    } else set("LMX_SHARE_PROGRAM",NULL);
    fprintf(stderr,"Shared directory: %s\nOwner policy: %s\n",root,policy);
}
/* Keep the local private material in the usual pairing tool. */
static void local_identity(const char *app,char *keys) {
    char exe[CAP];
    join(exe,app,"pair" SEP "lmx-pair" EXE);
    char *cmd[]={exe,"local",keys,NULL};
#ifdef _WIN32
    if (launch(cmd)) stop("Cannot prepare the owner's identity.");
#else
    pid_t pid=fork();
    if (pid<0) stop("Cannot start pairing utility.");
    if (!pid) _exit(launch(cmd));
    int status;
    pid_t done;
    do { done=waitpid(pid,&status,0); } while (done<0 && errno==EINTR);
    if (done!=pid || !WIFEXITED(status) || WEXITSTATUS(status))
        stop("Cannot prepare the owner's identity.");
#endif
}
static int provisioned(const char *keys,const char *name) {
    char path[CAP];
    join(path,keys,name);
#ifdef _WIN32
    WCHAR file[MAX_PATH];
    wide(path,file);
    return GetFileAttributesW(file)!=INVALID_FILE_ATTRIBUTES;
#else
    struct stat info;
    return !lstat(path,&info);
#endif
}
static void journal(const char *home,int init) {
    char keys[CAP],data[CAP];
    join(keys,home,"journal-keys");
    join(data,home,"journal-data");
#ifndef _WIN32
    if (init) { ensure_directory(keys); ensure_directory(data); }
#else
    (void)init; /* The Windows vault creates both with private ACLs. */
#endif
    set("LMX_TREE_JOURNAL_KEYS",keys);
    set("LMX_TREE_JOURNAL_DATA",data);
}
static void location(char *app) {
    char here[CAP],tmp[CAP];
    binary(tmp);
    resolve(tmp,here,0);
    char *end=strrchr(here,SEP[0]);
    if (!end || end==here) stop("Cannot locate kit.");
    *end=0;
    resolve(here,app,1);
}

#ifdef LMX_DISTRIBUTION
#include "check_files.h"
#endif
static int run_local(const char *app,const char *action) {
    char path[CAP];
    int window=action && !strcmp(action,"window");
    if (!action) {
#ifdef KIT_WINDOW
        window=1;
#elif !defined(LMX_DISTRIBUTION)
        /* The developer kit may acquire its GUI later through window.sh. */
        window=provisioned(app,"window" SEP "lmx" EXE);
#endif
    }
#ifndef _WIN32
    /* Alt+N uses the same launcher and profile as an explicit panel. */
    char launcher[CAP];
    join(launcher,app,"lmx");
    set("LMX_COMMANDER_MIX",launcher);
#endif
    join(path,app,window?"window" SEP "lmx" EXE:"terminal" SEP "lmx" EXE);
    char *args[]={path,NULL};
    if (window) return launch_gui(args);
    return launch(args);
}
static int help(FILE *out) {
    fputs("LMX Commander\n"
          "    lmx help                       lmx about\n"
          "    lmx dbClients                  lmx terminal\n"
          "    lmx hello.lmx                  lmx run: \"My file.lmx\"\n"
          "    lmx service                    Generate program.lm2 from service.lmx\n"
          "    lmx install: help              lmx install: list\n"
#ifdef LMX_DISTRIBUTION
          "    lmx                            lmx check\n"
          "    lmx version                    See README.en.md or README.ru.md.\n"
#endif
          "    lmx init                       lmx documents: \"IP\" [PORT]\n"
          "    lmx hostPanel: \"IP\" [PORT]     lmx panel: \"IP\" [PORT]\n"
#if !defined(LMX_DISTRIBUTION) || defined(KIT_WINDOW)
          "    lmx window\n"
          "    lmx hostWindow: \"IP\" [PORT]    lmx window: \"IP\" [PORT]\n"
#endif
          "    lmx offerAgent: \"IP\" [PORT]    lmx joinAgent: \"IP\" [PORT]\n"
          "    lmx offerAgent2: \"IP\" [PORT]   lmx joinAgent2: \"IP\" [PORT]\n"
          "    lmx offer: \"IP\" [PORT]         lmx join: \"IP\" [PORT]\n"
          "    lmx node: \"IP\" \"DIRECTORY\" [PORT]  (default policy denies all)\n"
          "Default ports are 4480 for pairing and 4481 for Mix.\n",out);
    return out==stderr?2:0;
}
static int usage(void) { return help(stderr); }

/* The same command can arrive as shell arguments or as one LMX line.
   Split only a known command's inline operands. Never re-tokenize a path
   that the operating system already supplied as a separate argument. */
static int operands(char *p,char **args) {
    int count=2;
    while (*(p+=strspn(p," \t"))) {
        if (count>=32) return 0;
        if (*p=='"') {
            char *dst=args[count++]=++p;
            while (*p && *p!='"') {
                if (*p=='\\' && (p[1]=='\\' || p[1]=='"')) ++p;
                *dst++=*p++;
            }
            if (*p!='"') return 0;
            *dst=0;
            ++p;
            if (*p && *p!=' ' && *p!='\t') return 0;
        } else {
            args[count++]=p;
            p+=strcspn(p," \t\"");
            if (*p=='"') return 0;
            if (*p) *p++=0;
        }
    }
    args[count]=NULL;
    return count;
}

/* The installer is shared with Compact. Translate options only in their
   own slots. Arguments following install: run belong to the started app. */
static int install_args(int argc,char **argv) {
    if (argc==3 && !strcmp(argv[2],"help")) {
        puts("lmx install: list [online] [from \"DIR\"] [yes]\n"
             "lmx install: add \"NAME\" \"VERSION\" [online] [from \"DIR\"] [yes]\n"
             "lmx install: run \"NAME\" \"VERSION\" [ARG ...]\n"
             "lmx install: remove \"NAME\" \"VERSION\" [yes]\n"
             "Omit yes for a preview. Only online yes permits HTTPS.\n"
             "Refresh the list separately before an online install.");
        return 0;
    }
    argv[1]="install";
    if (!strcmp(argv[2],"run")) return argc>=5?-1:usage();
    int list=!strcmp(argv[2],"list");
    if (!list && (argc<5 || (strcmp(argv[2],"add") && strcmp(argv[2],"remove"))))
        return usage();
    for (int i=list?3:5;i<argc;i++) {
        if (!strcmp(argv[i],"online")) argv[i]="--online";
        else if (!strcmp(argv[i],"yes")) argv[i]="--yes";
        else if (!strcmp(argv[i],"from") && i+1<argc) {
            argv[i]="--from";
            ++i;
        } else return usage();
    }
    return -1;
}
static int run(int argc,char **argv) {
    static const struct { const char *verb; char *command; } commands[]={
        {"run:", "run:"}, {"install:", "install:"},
        {"documents:", "documents"}, {"node:", "node"},
        {"hostPanel:", "host-panel"}, {"panel:", "panel"},
        {"hostWindow:", "host-window"}, {"window:", "window"},
        {"offer:", "offer"}, {"join:", "join"},
        {"offerAgent:", "offer-agent"}, {"joinAgent:", "join-agent"},
        {"offerAgent2:", "offer-agent2"}, {"joinAgent2:", "join-agent2"},
        {NULL,NULL}
    };
    char *words[33];
    if (argc>=2) {
        for (int i=0;commands[i].verb;i++) {
            size_t n=strlen(commands[i].verb);
            if (strncmp(argv[1],commands[i].verb,n)) continue;
            char *p=argv[1]+n;
            if (*p) {
                if (argc!=2 || (*p!=' ' && *p!='\t') || strpbrk(p,"\r\n")) return usage();
                words[0]=argv[0];
                argc=operands(p,words);
                argv=words;
            }
            if (argc<3) return usage();
            argv[1]=commands[i].command;
            if (!strcmp(argv[1],"install:")) {
                int result=install_args(argc,argv);
                if (result>=0) return result;
            }
            break;
        }
    }
    /* Accept old kit invocations as well, including the bundled self-check. */
    if (argc==2 && !strcmp(argv[1],"--db-clients")) argv[1]="dbClients";
    if (argc>=2 && !strcmp(argv[1],"--run")) argv[1]="run:";
    size_t len=argc==2?strlen(argv[1]):0;
    if ((argc==2 && (!strcmp(argv[1],"about") || !strcmp(argv[1],"dbClients") ||
                     (len>=4 && !strcmp(argv[1]+len-4,".lmx")))) ||
        (argc>1 && (!strcmp(argv[1],"install") || !strcmp(argv[1],"run:") || !strcmp(argv[1],"service")))) {
        char app[CAP],exe[CAP];
        location(app);
        join(exe,app,"terminal" SEP "lmx" EXE);
        argv[0]=exe;
        return launch(argv);
    }
    if (argc==2 && (!strcmp(argv[1],"help") || !strcmp(argv[1],"--help"))) return help(stdout);
    if (argc==1 || (argc==2 && !strcmp(argv[1],"terminal"))
#if !defined(LMX_DISTRIBUTION) || defined(KIT_WINDOW)
        || (argc==2 && !strcmp(argv[1],"window"))
#endif
    ) {
        char app[CAP];
        location(app);
        return run_local(app,argc==1?NULL:argv[1]);
    }
#ifdef LMX_DISTRIBUTION
    if (argc==2 && !strcmp(argv[1],"check")) {
        char app[CAP];
        location(app);
        return check_local(app);
    }
    if (argc==2 && (!strcmp(argv[1],"version") || !strcmp(argv[1],"--version"))) {
        puts("LMX " KIT_VERSION);
        return 0;
    }
#ifndef KIT_WINDOW
    if (argc>1 && (!strcmp(argv[1],"window") || !strcmp(argv[1],"host-window")))
        stop("Terminal edition. Use panel: or hostPanel:.");
#endif
#else
    if (argc==2 && !strcmp(argv[1],"check"))
        stop("This build has no check directory. Use the release kit to run lmx check.");
#endif
    if (argc<2 || argc>5) return usage();
    const char *action=argv[1];
    int init=!strcmp(action,"init"), docs=!strcmp(action,"documents");
    int second=!strcmp(action,"offer-agent2") || !strcmp(action,"join-agent2");
    int agent=second || !strcmp(action,"offer-agent") || !strcmp(action,"join-agent");
    int offer=!strcmp(action,"offer") || !strcmp(action,"offer-agent") || !strcmp(action,"offer-agent2");
    int invite=offer || agent || !strcmp(action,"join");
    /* Pipe mode for a connection requested from the local Alt+N dialog.
       It uses exactly the same address validation and profile as a panel. */
    int pipe_client=!strcmp(action,"--host-client") || !strcmp(action,"--guest-client");
    int host=!strcmp(action,"host-panel") || !strcmp(action,"host-window") || !strcmp(action,"--host-client");
    int node=!strcmp(action,"node"), window=!strcmp(action,"window") || !strcmp(action,"host-window");
    if (init) {
        if (argc!=2) return usage();
    } else if (argc<3 || (!invite && !node && !docs && !host && !window && !pipe_client && strcmp(action,"panel")) ||
               (node?argc<4:argc>4) || lmx_wwm_host(argv[2],NULL)<4) return usage();
    char *port=argc==4+node?argv[3+node]:(invite?"4480":"4481");
    if (!*port || strlen(port)>5 || strspn(port,"0123456789")!=strlen(port) ||
        atoi(port)>65535 || (!offer && !node && !docs && !atoi(port))) return usage();
    char app[CAP],home[CAP],keys[CAP],tmp[CAP],exe[CAP],client[CAP];
    location(app);
    profile(home);
    join(keys,home,init || docs || host || node || offer?"owner":second?"agent2":agent?"agent":"guest");
    if (invite) {
        join(exe,app,"pair" SEP "lmx-pair" EXE);
        char *cmd[]={exe,offer?"offer":"join",keys,argv[2],port,offer && agent?(second?"4":"3"):NULL,NULL};
        return launch(cmd);
    }
    if (init) local_identity(app,keys);
    resolve(keys,tmp,1);
    const char *clear[]={"LMX_WWM_SEALED","LMX_TREE_COMPACT","LMX_MIX_IP",
        "LMX_WWM_LOCAL","LMX_WWM_PARENT","LMX_WWM_LINKS","LMX_WWM_PEERS",
        "LMX_WWM_TOKEN","LMX_TREE_TOKEN","LMX_TREE_JOURNAL_KEYS","LMX_TREE_JOURNAL_DATA",
        "LMX_MIX_KEYS","LMX_MIX_PORT","LMX_MIX_MODE","LMX_MIX_CLIENT","LMX_COMMANDER_API",
        "LMX_COMMANDER_PIPE","LMX_COMMANDER_SOCKET","LMX_TREE_AGENT_CHANNEL","LMX_WWM_ROLES",NULL};
    for (int i=0;clear[i];++i) set(clear[i],NULL);
    set("LMX_TREE_CHANNEL",tmp);
    set("LMX_WWM_TREE","1");
    if (init || docs) {
        set("LMX_SHARE_ROOT",NULL); set("LMX_SHARE_POLICY",NULL); set("LMX_SHARE_PROGRAM",NULL);
        journal(home,init);
        set("LMX_TREE_MODE",init?"journal-init":"node");
        set("LMX_WWM_SERVICE","owner");
        if (!init) {
            char roles[]="o----";
            if (provisioned(keys,"2.pub")) roles[1]='d';
            if (provisioned(keys,"3.pub")) roles[2]='a';
            if (provisioned(keys,"4.pub")) roles[3]='a';
            set("LMX_TREE_ROLES",roles);
            set("LMX_WWM_ROLES","*=none");
            set("LMX_WWM_BIND",argv[2]);
            set("LMX_WWM_PORT",port);
        }
        join(exe,app,"tree" SEP "lmx" EXE);
    } else if (node) {
        owner_paths(argv[3],home,app);
        set("LMX_TREE_MODE","node");
        set("LMX_WWM_SERVICE","owner");
        set("LMX_WWM_BIND",argv[2]);
        set("LMX_WWM_PORT",port);
        set("LMX_TREE_ROLES","os---");
        join(exe,app,"tree" SEP "lmx" EXE);
    } else {
        set("LMX_SHARE_ROOT",NULL); set("LMX_SHARE_POLICY",NULL); set("LMX_SHARE_PROGRAM",NULL);
        set("LMX_TREE_MODE",NULL);
        set("LMX_TREE_IP",argv[2]); set("LMX_TREE_PORT",port);
        if (pipe_client) {
            set("LMX_TREE_MODE","panel");
            join(exe,app,"client" SEP "lmx" EXE);
            char *args[]={exe,NULL};
            return launch(args);
        }
#ifdef _WIN32
        /* nc_win_client receives a Commander path (/C:/...), whereas
           the launcher and the owner's settings use native Windows paths. */
        join(tmp,app,"client" SEP "lmx.exe");
        if (strlen(tmp)+2>sizeof client) stop("Client path too long.");
        client[0]='/';
        strcpy(client+1,tmp);
        for (char *p=client;*p;p++) if (*p=='\\') *p='/';
#else
        join(client,app,"client" SEP "lmx");
#endif
        set("LMX_TREE_CLIENT",client);
        join(exe,app,window?"window" SEP "lmx" EXE:"terminal" SEP "lmx" EXE);
    }
    char *cmd[]={exe,NULL};
    if (window) return launch_gui(cmd);
    return launch(cmd);
}
#ifdef _WIN32
int wmain(int argc,WCHAR **argv) {
    WSADATA data;
    char converted[32][CAP],*args[33]={NULL};
    if (argc>32 || WSAStartup(MAKEWORD(2,2),&data)) return usage();
    for (int i=0;i<argc;++i) {
        args[i]=converted[i];
        utf8(argv[i],args[i]);
    }
    int status=run(argc,args);
    WSACleanup();
    return status;
}
#else
int main(int argc,char **argv) {
    umask(077);
    return run(argc,argv);
}
#endif
