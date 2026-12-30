#ifndef LMX_INSTALL_FILES_H
#define LMX_INSTALL_FILES_H
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <errno.h>
#include <sys/stat.h>
#include <sodium.h>
#include "lmx_app_root.h"
/* All paths delivered by LMX are UTF-8. Never descend through links while
   discarding an unpacked generation. A "busy" directory excludes writers. */
#define LI_CAP 4096
#define LI_MAX 1048576
#ifndef LI_GITHUB
#define LI_GITHUB "https://raw.githubusercontent.com/michael0xf/LMX/main/lmx-dev/libraries/install/modules.lmx"
#endif
#ifndef LI_GITLAB
#define LI_GITLAB "https://gitlab.com/api/v4/projects/michael0xf%2Flmx/repository/files/lmx-dev%2Flibraries%2Finstall%2Fmodules.lmx/raw?ref=main"
#endif
static int li_join(char *out, const char *base, const char *name) {
    size_t a=strlen(base), b=strlen(name);
    if (!a || !b || a+b+2>LI_CAP) { out[0]=0; return 0; }
    memcpy(out,base,a);
    out[a]='/';
    memcpy(out+a+1,name,b+1);
    return 1;
}
#if defined(__aarch64__) || defined(_M_ARM64)
#define LI_CPU "arm64"
#elif defined(__x86_64__) || defined(_M_X64)
#define LI_CPU "x86_64"
#else
#define LI_CPU "other"
#endif
#if defined(_WIN32)
#include <windows.h>
#define LI_PLATFORM "windows-" LI_CPU
static int li_wide(const char *p,WCHAR *w) {
    return MultiByteToWideChar(CP_UTF8,MB_ERR_INVALID_CHARS,p,-1,w,LI_CAP)>0;
}
static FILE *li_open(const char *p,const char *m) {
    WCHAR w[LI_CAP];
    return li_wide(p,w)?_wfopen(w,*m=='r'?L"rb":L"wb"):NULL;
}
static int li_mkdir(const char *p) {
    WCHAR w[LI_CAP];
    return li_wide(p,w) && CreateDirectoryW(w,NULL);
}
static int li_kind(const char *p) {
    WCHAR w[LI_CAP]; DWORD a;
    if (!li_wide(p,w)) return -1;
    a=GetFileAttributesW(w);
    if (a==INVALID_FILE_ATTRIBUTES) return GetLastError()==ERROR_FILE_NOT_FOUND ? 0:-1;
    if (a&FILE_ATTRIBUTE_REPARSE_POINT) return -1;
    return (a&FILE_ATTRIBUTE_DIRECTORY)?2:1;
}
static int li_move(const char *p,const char *q,int replace) {
    WCHAR a[LI_CAP],b[LI_CAP];
    return li_wide(p,a) && li_wide(q,b) &&
        MoveFileExW(a,b,MOVEFILE_WRITE_THROUGH|(replace?MOVEFILE_REPLACE_EXISTING:0));
}
static int li_executable(const char *p) { return li_kind(p)==1; }
static int li_remove_w(WCHAR *w) {
    DWORD a=GetFileAttributesW(w);
    WIN32_FIND_DATAW data;
    HANDLE h;
    size_t n;
    int ok=1;
    if (a==INVALID_FILE_ATTRIBUTES) return 0;
    if (!(a&FILE_ATTRIBUTE_DIRECTORY)) return DeleteFileW(w)!=0;
    if (a&FILE_ATTRIBUTE_REPARSE_POINT) return RemoveDirectoryW(w)!=0;
    n=wcslen(w);
    if (n+3>LI_CAP) return 0;
    wcscpy(w+n,L"\\*");
    h=FindFirstFileW(w,&data);
    if (h==INVALID_HANDLE_VALUE) ok=GetLastError()==ERROR_FILE_NOT_FOUND;
    else {
        do {
            if (!wcscmp(data.cFileName,L".") || !wcscmp(data.cFileName,L"..")) continue;
            if (n+wcslen(data.cFileName)+2>LI_CAP) { ok=0; break; }
            wcscpy(w+n+1,data.cFileName);
            if (!li_remove_w(w)) { ok=0; break; }
        } while (FindNextFileW(h,&data));
        if (ok && GetLastError()!=ERROR_NO_MORE_FILES) ok=0;
        FindClose(h);
    }
    w[n]=0;
    return ok && RemoveDirectoryW(w);
}
static int li_remove(const char *p) {
    WCHAR w[LI_CAP];
    return *p && li_wide(p,w) && li_remove_w(w);
}
#else
#include <unistd.h>
#include <dirent.h>
#if defined(__APPLE__)
#define LI_PLATFORM "macos-" LI_CPU
#include <sys/utsname.h>
#elif defined(__ANDROID__)
#define LI_PLATFORM "android-" LI_CPU
#elif defined(__linux__) && defined(__GLIBC__)
#define LI_PLATFORM "linux-" LI_CPU "-gnu"
#include <gnu/libc-version.h>
#elif defined(__linux__)
#define LI_PLATFORM "linux-" LI_CPU "-musl"
#else
#define LI_PLATFORM "unknown"
#endif
static FILE *li_open(const char *p,const char *m) { return fopen(p,m); }
static int li_mkdir(const char *p) { return mkdir(p,0700)==0; }
static int li_kind(const char *p) {
    struct stat st;
    if (lstat(p,&st)) return errno==ENOENT?0:-1;
    return S_ISREG(st.st_mode)?1:S_ISDIR(st.st_mode)?2:-1;
}
static int li_move(const char *p,const char *q,int replace) {
    return (replace || li_kind(q)==0) && rename(p,q)==0;
}
static int li_executable(const char *p) { return li_kind(p)==1 && chmod(p,0700)==0; }
static int li_remove_posix(char *p) {
    DIR *d;
    struct dirent *e;
    size_t n=strlen(p);
    int ok=1;
    if (li_kind(p)!=2) return unlink(p)==0;
    d=opendir(p);
    if (!d) return 0;
    while ((e=readdir(d))) {
        if (!strcmp(e->d_name,".") || !strcmp(e->d_name,"..")) continue;
        if (n+strlen(e->d_name)+2>LI_CAP) { ok=0; break; }
        p[n]='/';
        strcpy(p+n+1,e->d_name);
        ok=li_remove_posix(p);
        p[n]=0;
        if (!ok) break;
    }
    closedir(d);
    return ok && rmdir(p)==0;
}
static int li_remove(const char *p) {
    char buf[LI_CAP];
    if (!p[0] || strlen(p)>=sizeof buf) return 0;
    strcpy(buf,p);
    return li_remove_posix(buf);
}
#endif
static int li_regular(const char *p) { return li_kind(p)==1; }
static int li_folder(const char *p) { return li_kind(p)==2; }
static int li_private(const char *p) {
    if (li_mkdir(p)) return 1;
#ifdef _WIN32
    return li_folder(p);
#else
    struct stat st;
    return !lstat(p,&st) && S_ISDIR(st.st_mode) && st.st_uid==geteuid() && !(st.st_mode&0077);
#endif
}
/* Existing data/ can be readable by others, but only this user may write.
   The modules directory itself remains private and neither may be a link. */
static int li_data(const char *p,int create) {
    if (create && li_mkdir(p)) return 1;
#ifdef _WIN32
    return li_folder(p);
#else
    struct stat st;
    return !lstat(p,&st) && S_ISDIR(st.st_mode) && st.st_uid==geteuid() && !(st.st_mode&0022);
#endif
}
/* Facts about the host for the signed platform row. */
static int li_os_release(void) {
#if defined(__linux__) && defined(__GLIBC__)
    const char *v=gnu_get_libc_version(), *dot=strchr(v,'.');
    return dot?100*atoi(v)+atoi(dot+1):0;
#elif defined(__APPLE__)
    struct utsname u;
    return uname(&u)==0 ? atoi(u.release):0;
#elif defined(_WIN32)
    OSVERSIONINFOW v;
    typedef LONG (WINAPI *query_t)(OSVERSIONINFOW *);
    query_t query=(query_t)GetProcAddress(GetModuleHandleW(L"ntdll.dll"),"RtlGetVersion");
    memset(&v,0,sizeof v);
    v.dwOSVersionInfoSize=sizeof v;
    return query && !query(&v) ? (int)(100*v.dwMajorVersion+v.dwMinorVersion):0;
#else
    return 0;
#endif
}
static int li_ucrt(void) {
#ifdef _WIN32
    WCHAR p[LI_CAP];
    UINT n=GetSystemDirectoryW(p,LI_CAP);
    if (!n || n+14>LI_CAP) return 0;
    wcscpy(p+n,L"\\ucrtbase.dll");
    return GetFileAttributesW(p)!=INVALID_FILE_ATTRIBUTES;
#else
    return 0;
#endif
}
static char *li_read(const char *p) {
    char *buf;
    size_t n;
    FILE *f;
    if (!li_regular(p) || !(f=li_open(p,"rb"))) return NULL;
    buf=(char *)malloc(LI_MAX+1U);
    if (buf) {
        n=fread(buf,1,LI_MAX+1U,f);
        if (!n || n>LI_MAX || ferror(f) || memchr(buf,0,n)) { free(buf); buf=NULL; }
        else buf[n]=0;
    }
    fclose(f);
    return buf;
}
static int li_save(const char *p,const char *s) {
    size_t n=strlen(s);
    FILE *f;
    int ok;
    if (li_kind(p)!=0 || !(f=li_open(p,"wb"))) return 0;
    ok=fwrite(s,1,n,f)==n;
    return fclose(f)==0 && ok;
}
/* Only on a newly unpacked tree. The archive reader has already resolved
   each internal link and rejected links leaving that tree. */
static int li_entry(const char *p,int executable) {
#ifdef _WIN32
    (void)executable;
    return li_regular(p);
#else
    struct stat st;
    return !stat(p,&st) && S_ISREG(st.st_mode) && (!executable || !chmod(p,0700));
#endif
}

/* An app is a regular installed entry below the user's module directory.
   Its receipt must name the exact archive in the accepted list. Never
   follow a replacement symlink or a reparse point on the way to the entry. */
static char *li_app(const char *root,const char *label,const char *entry,const char *hash) {
    char dir[LI_CAP],path[LI_CAP],*mark,*p;
    if (!li_join(dir,root,label) || !li_folder(dir) ||
        !li_join(path,dir,".lmx-installed") || !(mark=li_read(path))) return NULL;
    int matches=!strcmp(mark,hash);
    free(mark);
    if (!matches || !li_join(path,dir,entry)) return NULL;
    for (p=path+strlen(dir)+1; *p; ++p) {
        if (*p!='/') continue;
        *p=0;
        if (!li_folder(path)) return NULL;
        *p='/';
    }
    if (!li_regular(path)) return NULL;
#ifdef _WIN32
    size_t n=strlen(entry);
    if (n<5 || strcmp(entry+n-4,".exe")) return NULL;
#endif
    return strdup(path);
}

/* Only the explicit run command enters this port. No shell or PATH lookup. */
#ifdef _WIN32
static int li_run(const char *path,size_t count,void **args) {
    WCHAR line[32768],exe[LI_CAP],arg[LI_CAP];
    STARTUPINFOW startup={0};
    PROCESS_INFORMATION process={0};
    DWORD result=2;
    size_t i,n=0;
    if (!li_wide(path,exe)) return 2;
    for (i=0;i<=count;i++) {
        if (!li_wide(i?(const char *)args[i-1]:path,arg)) return 2;
        if (n+2*wcslen(arg)+4>32768) return 2;
        if (i) line[n++]=L' ';
        line[n++]=L'"';
        /* In a quoted Windows argument, double backslashes before a
           quote or the closing delimiter, then escape a literal quote. */
        for (size_t j=0; ; ) {
            size_t k=j;
            while (arg[j]==L'\\') ++j;
            size_t copies=(j-k)*((!arg[j] || arg[j]==L'"')?2:1);
            while (copies) { line[n++]=L'\\'; --copies; }
            if (!arg[j]) break;
            if (arg[j]==L'"') line[n++]=L'\\';
            line[n++]=arg[j++];
        }
        line[n++]=L'"';
    }
    line[n]=0;
    startup.cb=sizeof startup;
    if (!CreateProcessW(exe,line,NULL,NULL,FALSE,0,NULL,NULL,&startup,&process)) {
        fputs("Cannot start the installed application.\n",stderr);
        return 2;
    }
    CloseHandle(process.hThread);
    if (WaitForSingleObject(process.hProcess,INFINITE)==WAIT_OBJECT_0)
        GetExitCodeProcess(process.hProcess,&result);
    CloseHandle(process.hProcess);
    return (int)result;
}
#else
#include <sys/wait.h>
static int li_run(const char *path,size_t count,void **args) {
    char *argv[18];
    int status;
    pid_t child,done;
    if (count>16) return 2;
    argv[0]=(char *)path;
    for (size_t i=0;i<count;i++) argv[i+1]=(char *)args[i];
    argv[count+1]=NULL;
    child=fork();
    if (!child) {
        execv(path,argv);
        _exit(127);
    }
    if (child<0) return 2;
    do { done=waitpid(child,&status,0); } while (done<0 && errno==EINTR);
    if (done<0) return 2;
    if (WIFEXITED(status)) return WEXITSTATUS(status);
    return WIFSIGNALED(status)?128+WTERMSIG(status):2;
}
#endif
#endif
