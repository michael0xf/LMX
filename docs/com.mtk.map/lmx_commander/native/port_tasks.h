#ifndef LMX_COMMANDER_PORT_TASKS_H
#define LMX_COMMANDER_PORT_TASKS_H
/* The desktop switcher uses image paths for program folders, icons and
 * file properties. Do not read arguments or launch an executable to focus it. */
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
#include <errno.h>

typedef struct { int pid; uint64_t start; char *name, *path; } NcTaskInfo;
static NcTaskInfo *nc_tasks;
static int nc_tasks_count, nc_tasks_room;
static void nc_tasks_clear(void) {
    for (int i=0;i<nc_tasks_count;i++) {
        free(nc_tasks[i].name);
        free(nc_tasks[i].path);
    }
    free(nc_tasks);
    nc_tasks=NULL;
    nc_tasks_count=nc_tasks_room=0;
}
static int nc_task_pid(int i) {
    return i>=0 && i<nc_tasks_count ? nc_tasks[i].pid : 0;
}
static char *nc_task_name(int i) {
    return nc_task_pid(i) ? nc_tasks[i].name : "";
}
static char *nc_task_path(int i) {
    return nc_task_pid(i) && nc_tasks[i].path ? nc_tasks[i].path : "";
}

/* Linux comm may end in the middle of a scalar. Replace invalid bytes and
 * control characters for display. Never use a repaired path for icon lookup. */
static char *nc_task_copy(const char *src,int path) {
    if (!src || !*src) return NULL;
    size_t n=strlen(src);
    char *out=malloc(n+1);
    if (!out) return NULL;
    const unsigned char *s=(const unsigned char *)src;
    size_t j=0;
    for (size_t i=0;i<n;) {
        unsigned a=s[i];
        size_t len=a<128 ? 1 : a<194 ? 0 : a<224 ? 2 : a<240 ? 3 : a<245 ? 4 : 0;
        if (a<32 || a==127 || len>n-i) len=0;
        for (size_t k=1;k<len;k++) if ((s[i+k]&192)!=128) len=0;
        if (len>1) {
            unsigned b=s[i+1];
            if ((a==194 && b<160) || (a==224 && b<160) || (a==237 && b>=160)
                || (a==240 && b<144) || (a==244 && b>=144)) len=0;
        }
        if (!len) {
            if (path) { free(out); return NULL; }
            out[j++]='?';
            i++;
        } else {
            memcpy(out+j,s+i,len);
            i+=len;
            j+=len;
        }
    }
    out[j]=0;
    return out;
}
static int nc_task_append(int pid,uint64_t start,const char *name,const char *path) {
    if (pid<=0) return 1;
    if (nc_tasks_count==nc_tasks_room) {
        if (nc_tasks_room>INT_MAX/2) return 0;
        int room=nc_tasks_room ? nc_tasks_room*2 : 128;
        if ((size_t)room>SIZE_MAX/sizeof *nc_tasks) return 0;
        NcTaskInfo *next=realloc(nc_tasks,(size_t)room*sizeof *nc_tasks);
        if (!next) return 0;
        nc_tasks=next;
        nc_tasks_room=room;
    }
    NcTaskInfo *t=nc_tasks+nc_tasks_count;
    t->pid=pid;
    t->start=start;
    t->name=nc_task_copy(name && *name ? name : "?",0);
    if (!t->name) return 0;
    t->path=nc_task_copy(path,1);
    nc_tasks_count++;
    return 1;
}
static int nc_task_compare(const void *a,const void *b) {
    return ((const NcTaskInfo *)a)->pid-((const NcTaskInfo *)b)->pid;
}

#if defined(_WIN32)
#include <windows.h>
#include <tlhelp32.h>
#ifndef PROCESS_QUERY_LIMITED_INFORMATION
#define PROCESS_QUERY_LIMITED_INFORMATION 0x1000
#endif
typedef BOOL (WINAPI *NcTaskImage)(HANDLE,DWORD,LPWSTR,PDWORD);
static uint64_t nc_task_birth(HANDLE handle) {
    FILETIME created,exited,kernel,user;
    if (!GetProcessTimes(handle,&created,&exited,&kernel,&user)) return 0;
    return ((uint64_t)created.dwHighDateTime<<32)|created.dwLowDateTime;
}
static HANDLE nc_task_open(DWORD pid) {
    /* QUERY_LIMITED_INFORMATION was introduced with Vista. */
    DWORD access=GetProcAddress(GetModuleHandleW(L"kernel32.dll"),"QueryFullProcessImageNameW")
        ? PROCESS_QUERY_LIMITED_INFORMATION : PROCESS_QUERY_INFORMATION;
    return OpenProcess(access,FALSE,pid);
}
static int nc_task_record(DWORD pid,const WCHAR *exe,int chars,NcTaskImage image) {
    if (!pid || pid>INT_MAX) return 1;
    char name[4*MAX_PATH+1],path[8192]={0};
    int length=chars ? WideCharToMultiByte(CP_UTF8,0,exe,chars,name,sizeof name-1,NULL,NULL) : 0;
    name[length]=0;
    HANDLE handle=nc_task_open(pid);
    uint64_t start=0;
    if (handle) {
        WCHAR buf[8192];
        DWORD size=8192;
        start=nc_task_birth(handle);
        if (image && image(handle,0,buf,&size) && size>2 && buf[1]==':'
            && WideCharToMultiByte(CP_UTF8,0,buf,-1,path+1,sizeof path-1,NULL,NULL)) {
            path[0]='/';
            for (char *s=path;*s;s++) if (*s=='\\') *s='/';
        }
        CloseHandle(handle);
    }
    return nc_task_append((int)pid,start,name,path);
}
#ifdef NC_NT32
#include "nt_tasks.h"
#endif
static void nc_task_list(void) {
    typedef HANDLE (WINAPI *Snapshot)(DWORD,DWORD);
    typedef BOOL (WINAPI *Step)(HANDLE,LPPROCESSENTRY32W);
    HMODULE kernel=GetModuleHandleW(L"kernel32.dll");
    Snapshot snapshot=(Snapshot)(void *)GetProcAddress(kernel,"CreateToolhelp32Snapshot");
    Step first=(Step)(void *)GetProcAddress(kernel,"Process32FirstW");
    Step next=(Step)(void *)GetProcAddress(kernel,"Process32NextW");
    NcTaskImage image=(NcTaskImage)(void *)GetProcAddress(kernel,"QueryFullProcessImageNameW");
    if (!snapshot || !first || !next) {
#ifdef NC_NT32
        nt_task_list();
#endif
        return;
    }
    HANDLE h=snapshot(TH32CS_SNAPPROCESS,0);
    if (h==INVALID_HANDLE_VALUE) return;
    PROCESSENTRY32W proc;
    proc.dwSize=sizeof proc;
    for (BOOL ok=first(h,&proc);ok;ok=next(h,&proc))
        if (!nc_task_record(proc.th32ProcessID,proc.szExeFile,-1,image)) break;
    CloseHandle(h);
}
#if (defined(NC_GUI) || defined(NC_NT32)) && !defined(NC_SDL_TEST)
typedef struct { DWORD pid; HWND window; } NcTaskSearch;
static BOOL CALLBACK nc_task_window(HWND w,LPARAM data) {
    NcTaskSearch *find=(NcTaskSearch *)data;
    DWORD pid=0;
    GetWindowThreadProcessId(w,&pid);
    if (pid==find->pid && IsWindowVisible(w) && !GetWindow(w,GW_OWNER)) {
        find->window=w;
        return FALSE;
    }
    return TRUE;
}
#endif
static int nc_task_raise(const NcTaskInfo *task) {
    HANDLE h=nc_task_open((DWORD)task->pid);
    if (!h) return GetLastError()==ERROR_INVALID_PARAMETER ? -2 : -1;
    int result=-1;
    DWORD code;
    if (GetExitCodeProcess(h,&code) && code!=STILL_ACTIVE) result=-2;
    else if (task->start) {
        uint64_t start=nc_task_birth(h);
        if (start && start!=task->start) result=-2;
#if (defined(NC_GUI) || defined(NC_NT32)) && !defined(NC_SDL_TEST)
        else if (start) {
            NcTaskSearch find={(DWORD)task->pid,NULL};
            EnumWindows(nc_task_window,(LPARAM)&find);
            DWORD owner=0;
            if (!find.window) result=0;
            else if (GetWindowThreadProcessId(find.window,&owner) && owner==find.pid) {
                if (IsIconic(find.window)) ShowWindowAsync(find.window,SW_RESTORE);
                result=SetForegroundWindow(find.window) ? 1 : -1;
            }
        }
#endif
    }
    CloseHandle(h);
    return result;
}
#elif defined(__APPLE__)
#include <libproc.h>
#include <sys/proc_info.h>
static uint64_t nc_task_birth(int pid,char *name) {
    struct proc_bsdinfo info;
    if (proc_pidinfo(pid,PROC_PIDTBSDINFO,0,&info,sizeof info)!=(int)sizeof info) return 0;
    if (name) snprintf(name,256,"%s",info.pbi_name[0] ? info.pbi_name : info.pbi_comm);
    return info.pbi_start_tvsec*1000000ULL+info.pbi_start_tvusec;
}
static void nc_task_list(void) {
    int size=proc_listpids(PROC_ALL_PIDS,0,NULL,0);
    if (size<=0 || size>INT_MAX-4096) return;
    size+=4096;
    pid_t *pids=malloc((size_t)size);
    if (!pids) return;
    int n=proc_listpids(PROC_ALL_PIDS,0,pids,size)/(int)sizeof *pids;
    for (int i=0;i<n;i++) {
        if (pids[i]<=0) continue;
        char name[256]={0},path[PROC_PIDPATHINFO_MAXSIZE]={0};
        uint64_t start=nc_task_birth(pids[i],name);
        if (!start && errno==ESRCH) continue;
        if (!*name) proc_name(pids[i],name,sizeof name);
        if (proc_pidpath(pids[i],path,sizeof path)<=0) path[0]=0;
        if (!nc_task_append(pids[i],start,name,path)) break;
    }
    free(pids);
}
static int nc_task_raise(const NcTaskInfo *task) {
    uint64_t start=nc_task_birth(task->pid,NULL);
    if (!start) return errno==ESRCH ? -2 : -1;
    if (!task->start) return -1;
    if (task->start!=start) return -2;
#if defined(NC_MAC_APPS) && !defined(NC_SDL_TEST)
    extern int nc_mac_focus_pid(int);
    return nc_mac_focus_pid(task->pid);
#else
    return -1;
#endif
}
#elif defined(__linux__) || defined(__wasi__)
#include <dirent.h>
#include <unistd.h>
/* /proc/pid/stat has a parenthesized comm (possibly containing spaces,
 * newlines and parentheses) followed by state and field 22, starttime. */
static int nc_task_stat(int pid,uint64_t *start,char *name) {
    char file[64],line[4096];
    snprintf(file,sizeof file,"/proc/%d/stat",pid);
    FILE *f=fopen(file,"r");
    if (!f) return errno==ENOENT || errno==ESRCH ? -2 : -1;
    size_t size=fread(line,1,sizeof line-1,f);
    fclose(f);
    line[size]=0;
    char *begin=strchr(line,'('),*end=strrchr(line,')');
    if (!begin || !end || begin>=end || end[1]!=' ') return -1;
    if (name) {
        size_t n=(size_t)(end-begin-1);
        if (n>255) n=255;
        memcpy(name,begin+1,n);
        name[n]=0;
    }
    char *field=end+2;
    if (*field=='Z' || *field=='X') return -2;
    for (int i=3;i<22;i++) {
        field=strchr(field,' ');
        if (!field) return -1;
        field++;
    }
    char *tail;
    *start=strtoull(field,&tail,10);
    return tail>field && *tail==' ' ? 1 : -1;
}
static void nc_task_list(void) {
    DIR *dir=opendir("/proc");
    if (!dir) return;
    struct dirent *entry;
    while ((entry=readdir(dir))!=NULL) {
        char *tail;
        long id=strtol(entry->d_name,&tail,10);
        if (id<=0 || id>INT_MAX || *tail) continue;
        int pid=(int)id;
        char name[256],link[64],path[8192];
        uint64_t start;
        if (nc_task_stat(pid,&start,name)!=1) continue;
        snprintf(link,sizeof link,"/proc/%d/exe",pid);
        ssize_t len=readlink(link,path,sizeof path-1);
        if (len<0 || (size_t)len>=sizeof path-1) len=0;
        path[len]=0;
        if (!nc_task_append(pid,start,name,path)) break;
    }
    closedir(dir);
}
static int nc_task_same(const NcTaskInfo *task) {
    uint64_t start;
    int ok=nc_task_stat(task->pid,&start,NULL);
    if (ok!=1) return ok;
    return start==task->start ? 1 : -2;
}
#if !defined(NC_SDL_TEST) && !defined(__wasi__)
#include <dlfcn.h>
/* XCB is optional. A private connection keeps stale-window errors out of
 * SDL's event loop. Types below are the XCB wire replies, not Xlib longs. */
typedef struct { unsigned sequence; } NcTaskCookie;
typedef struct { void *data; int rem,index; } NcTaskScreens;
typedef struct {
    uint8_t response,format;
    uint16_t sequence;
    uint32_t length,type,after,items,pad[3];
} NcTaskProperty;
typedef struct {
    uint8_t type,format;
    uint16_t sequence;
    uint32_t window,message,data[5];
} NcTaskMessage;
#define NC_TASK_SYMBOL(name,ret,args) \
    ret (*name) args=(ret (*) args)dlsym(lib,#name); if (!name) return -1
static int nc_task_x11(void *lib,const NcTaskInfo *task) {
    NC_TASK_SYMBOL(xcb_connect,void *,(const char *,int *));
    NC_TASK_SYMBOL(xcb_disconnect,void,(void *));
    NC_TASK_SYMBOL(xcb_connection_has_error,int,(void *));
    NC_TASK_SYMBOL(xcb_get_setup,const void *,(void *));
    NC_TASK_SYMBOL(xcb_setup_roots_iterator,NcTaskScreens,(const void *));
    NC_TASK_SYMBOL(xcb_screen_next,void,(NcTaskScreens *));
    NC_TASK_SYMBOL(xcb_intern_atom,NcTaskCookie,(void *,uint8_t,uint16_t,const char *));
    NC_TASK_SYMBOL(xcb_intern_atom_reply,void *,(void *,NcTaskCookie,void **));
    NC_TASK_SYMBOL(xcb_get_property,NcTaskCookie,(void *,uint8_t,uint32_t,uint32_t,uint32_t,uint32_t,uint32_t));
    NC_TASK_SYMBOL(xcb_get_property_reply,NcTaskProperty *,(void *,NcTaskCookie,void **));
    NC_TASK_SYMBOL(xcb_send_event_checked,NcTaskCookie,(void *,uint8_t,uint32_t,uint32_t,const char *));
    NC_TASK_SYMBOL(xcb_request_check,void *,(void *,NcTaskCookie));
    int screen=0,result=-1;
    void *conn=xcb_connect(NULL,&screen);
    if (!conn) return -1;
    NcTaskProperty *clients=NULL;
    NcTaskCookie *requests=NULL;
    if (xcb_connection_has_error(conn)) goto done;
    NcTaskScreens roots=xcb_setup_roots_iterator(xcb_get_setup(conn));
    while (screen-->0 && roots.rem) xcb_screen_next(&roots);
    if (!roots.rem || !roots.data) goto done;
    uint32_t root=*(uint32_t *)roots.data;
    const char *keys[]={"_NET_CLIENT_LIST","_NET_WM_PID","_NET_ACTIVE_WINDOW"};
    uint32_t atoms[3];
    for (int i=0;i<3;i++) {
        NcTaskCookie ask=xcb_intern_atom(conn,1,(uint16_t)strlen(keys[i]),keys[i]);
        uint32_t *reply=xcb_intern_atom_reply(conn,ask,NULL);
        if (!reply) goto done;
        atoms[i]=reply[2];
        free(reply);
        if (!atoms[i]) goto done;
    }
    NcTaskCookie query=xcb_get_property(conn,0,root,atoms[0],33,0,16384); /* WINDOW */
    clients=xcb_get_property_reply(conn,query,NULL);
    if (!clients || clients->format!=32 || clients->type!=33 || clients->items>clients->length ||
        clients->items>16384 || clients->after) goto done;
    result=0;
    uint32_t *windows=(uint32_t *)(clients+1);
    /* Batch reads to avoid one round-trip per window. A window may vanish
     * between the window-manager list and the property reply. */
    if (clients->items && !(requests=calloc(clients->items,sizeof *requests))) {
        result=-1;
        goto done;
    }
    for (uint32_t i=0;i<clients->items;i++)
        requests[i]=xcb_get_property(conn,0,windows[i],atoms[1],6,0,1); /* CARDINAL */
    for (uint32_t i=0;i<clients->items;i++) {
        NcTaskProperty *pid=xcb_get_property_reply(conn,requests[i],NULL);
        if (!pid) continue;
        int match=pid->format==32 && pid->type==6 && pid->items==1 && pid->length==1 &&
                  *(uint32_t *)(pid+1)==(uint32_t)task->pid;
        free(pid);
        if (!match) continue;
        result=nc_task_same(task);
        if (result!=1) break;
        /* EWMH pager request, CurrentTime. The window manager retains the
         * final decision on activation and whether to change workspaces. */
        NcTaskMessage event={33,32,0,windows[i],atoms[2],{2,0,0,0,0}};
        NcTaskCookie sent=xcb_send_event_checked(conn,0,root,(1u<<20)|(1u<<19),(const char *)&event);
        void *error=xcb_request_check(conn,sent);
        if (error || xcb_connection_has_error(conn)) result=-1;
        free(error);
        break;
    }
done:
    free(requests);
    free(clients);
    xcb_disconnect(conn);
    return result;
}
#undef NC_TASK_SYMBOL
#endif
static int nc_task_raise(const NcTaskInfo *task) {
    int result=nc_task_same(task);
    if (result!=1) return result;
#if defined(__wasi__) && !defined(NC_SDL_TEST)
    return nc_sys(38,task->pid,(int)task->start,(int)(task->start>>32),0);
#elif !defined(NC_SDL_TEST)
    const char *display=getenv("DISPLAY");
    if (!display || !*display) return -1;
    void *lib=dlopen("libxcb.so.1",RTLD_NOW|RTLD_LOCAL);
    if (!lib) return -1;
    result=nc_task_x11(lib,task);
    dlclose(lib);
    return result;
#else
    return -1;
#endif
}
#else
static void nc_task_list(void) {}
static int nc_task_raise(const NcTaskInfo *task) { (void)task; return -1; }
#endif
static int nc_tasks_refresh(void) {
    nc_tasks_clear();
    nc_task_list();
    if (nc_tasks_count>1) qsort(nc_tasks,(size_t)nc_tasks_count,sizeof *nc_tasks,nc_task_compare);
    return nc_tasks_count;
}
static int nc_task_focus(int i) {
    return nc_task_pid(i) ? nc_task_raise(nc_tasks+i) : -2;
}
#endif
