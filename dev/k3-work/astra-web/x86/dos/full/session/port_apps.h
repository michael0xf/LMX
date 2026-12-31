#ifndef LMX_DOS_PORT_APPS_H
#define LMX_DOS_PORT_APPS_H
#include <process.h>
extern int nc_raw;
extern void nc_restore(void);
extern int nc_capture(void);

#define nc_apps_dos 1
#define nc_apps_android 0
/* No file associations or folder shell. Retain executable launch via PATH. */
#define nc_item_system 0
#define nc_apps_android_refresh() 0
#define nc_apps_android_count() 0
#define nc_apps_android_label(index,out,cap) 0
#define nc_apps_android_pack(index,out,cap) 0
#define nc_apps_android_stamp(info,pack) ((void)0)
static int nc_apps_folder(int index,char *out,int cap) {
    const char *p=getenv("PATH");
    if (!p || !out || index<0 || cap<2) return 0;
    while (index--) {
        p=strchr(p,';');
        if (!p) return 0;
        p++;
    }
    size_t n=strcspn(p,";");
    if (n>=2 && p[0]=='"' && p[n-1]=='"') { p++; n-=2; }
    char dos[PATH_MAX],path[PATH_MAX+8];
    if (!n || n>=sizeof dos) return 0;
    memcpy(dos,p,n);
    dos[n]=0;
    if (!realpath(dos,path) || strlen(path)>=(size_t)cap) return 0;
    strcpy(out,path);
    return 1;
}
static int nc_dos_ext(const char *suffix) {
    return suffix && (!strcasecmp(suffix,".exe") || !strcasecmp(suffix,".com") || !strcasecmp(suffix,".bat"));
}
static int nc_apps_can_start(void) { return getenv("LMX_APPLICATIONS")==NULL; }
__attribute__((no_sanitize_coverage))
static int nc_dos_exec_path(const char *path,int allow_batch) {
    char exe[PATH_MAX];
    if (!path || !*path) return -1;
    if (strlen(path)>=sizeof exe) return -1;
    _fixpath(path,exe);
    const char *suffix=strrchr(exe,'.');
    if (!nc_dos_ext(suffix)) return -1;
    /* COMMAND.COM handles .BAT files. Do not let a file name introduce
       another command or an expansion. Installer handoff accepts EXE/COM. */
    if (!strcasecmp(suffix,".bat") && (!allow_batch || strpbrk(exe," &|<>%^\"\r\n\t"))) return -1;
    return spawnl(P_WAIT,exe,exe,(char *)NULL);
}
static int nc_apps_start(const char *path) {
    if (!nc_apps_can_start() || !path || path[0]!='/') return 0;
    int active=nc_raw;
    if (active) nc_restore();
    int rc=nc_dos_exec_path(path,1);
    if (active) nc_capture();
    return rc>=0;
}
static int nc_item_action(const char *path,int action) {
    return action==0 && nc_apps_start(path);
}
#endif
