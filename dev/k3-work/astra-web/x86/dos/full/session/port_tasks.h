#ifndef LMX_DOS_PORT_TASKS_H
#define LMX_DOS_PORT_TASKS_H
/* Foreground DOS applications relinquish control on exit. Never publish
   a finished launch slot as a live PID or claim it owns a desktop window. */
static char nc_task_image[PATH_MAX+8];
static int nc_task_self;
static void nc_tasks_clear(void) { nc_task_self=0; nc_task_image[0]=0; }
static int nc_tasks_refresh(void) {
    nc_tasks_clear();
    if (!__dos_argv0 || !realpath(__dos_argv0,nc_task_image)) return 0;
    nc_task_self=getpid();
    return nc_task_self>0;
}
static int nc_task_pid(int i) { return i==0 ? nc_task_self : 0; }
static char *nc_task_path(int i) { return nc_task_pid(i) ? nc_task_image : ""; }
static char *nc_task_name(int i) {
    char *path=nc_task_path(i), *p=strrchr(path,'/');
    return p ? p+1 : path;
}
static int nc_task_focus(int i) { return nc_task_pid(i) ? 0 : -2; }
static int nc_child_pid(int slot) { (void)slot; return 0; }
#endif
