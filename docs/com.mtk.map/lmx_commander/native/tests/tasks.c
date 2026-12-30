/* Linux: cc -std=c99 -Wall -Wextra -Werror tests/tasks.c -ldl -o /tmp/tasks
 * Windows: x86_64-w64-mingw32-gcc -DNC_GUI tests/tasks.c -luser32 -o tasks.exe */
#define _POSIX_C_SOURCE 200809L
#include "../port_tasks.h"
#include <assert.h>
#ifdef __linux__
#include <sys/wait.h>
#include <sys/prctl.h>
#endif
#ifdef __APPLE__
#include <unistd.h>
#endif

int main(void) {
    assert(!nc_task_pid(-1) && !*nc_task_name(-1) && !*nc_task_path(-1));
    assert(nc_task_focus(-1)==-2);
    char *name=nc_task_copy("Ab\n\xff\xf0\x9f",0);
    assert(name && !strcmp(name,"Ab????"));
    free(name);
    assert(!nc_task_copy("A\nB",1));
#ifdef __linux__
    unsetenv("DISPLAY");
    assert(prctl(PR_SET_NAME,"name) ( \nfoo",0,0,0)==0);
    /* Keep the fixture alive until the snapshot has been checked. */
    int ready[2],index=-1;
    assert(pipe(ready)==0);
    int child=fork();
    assert(child>=0);
    if (!child) {
        char x;
        close(ready[1]);
        if (read(ready[0],&x,1)<0) _exit(1);
        _exit(0);
    }
    close(ready[0]);
#endif
#ifdef _WIN32
    int pid=(int)GetCurrentProcessId();
#else
    int pid=getpid();
#endif
    int count=nc_tasks_refresh(),mine=-1;
    assert(count>0);
    for (int i=0;i<count;i++) {
        assert(nc_task_pid(i)>nc_task_pid(i-1));
        assert(*nc_task_name(i) && nc_task_path(i));
        if (nc_task_pid(i)==pid) mine=i;
#ifdef __linux__
        if (nc_task_pid(i)==child) index=i;
#endif
    }
    assert(mine>=0 && *nc_task_path(mine));
    nc_tasks[mine].start++;
    assert(nc_task_focus(mine)==-2);
    nc_tasks[mine].start--;
#ifdef __linux__
    assert(!strcmp(nc_task_name(mine),"name) ( ?foo"));
    assert(nc_task_focus(mine)==-1);
    assert(index>=0 && nc_task_focus(index)==-1);
    close(ready[1]);
    assert(waitpid(child,NULL,0)==child);
    assert(nc_task_focus(index)==-2);
#endif
    nc_tasks_clear();
    assert(!nc_task_pid(mine));
    nc_tasks_clear();
    puts("PASS task metadata, PID identity and UTF-8");
}
