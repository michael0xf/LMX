/* Linux graphical entry. Announce an interactive launch before the generated
   program reads its graph. Leave scripts, tools and redirected output alone. */
#ifdef LMX_BUNDLED_MUSL
#include <errno.h>
#include <limits.h>
#include <string.h>
#include <unistd.h>

/* With an explicit musl interpreter /proc/self/exe names the interpreter.
   The adjacent launcher owns lmx.lmx and can also execute a script again
   after a panel changes its working directory. */
static char *nc_session_executable(void) {
    static char launcher[PATH_MAX];
    if (!launcher[0]) {
        char path[PATH_MAX];
        ssize_t n=readlink("/proc/self/exe",path,sizeof path);
        if (n<=0 || (size_t)n>=sizeof path) return NULL;
        path[n]=0;
        char *leaf=strrchr(path,'/');
        if (!leaf || (size_t)(leaf-path)+sizeof "/lmx">sizeof path) return NULL;
        strcpy(leaf,"/lmx");
        strcpy(launcher,path);
    }
    return launcher;
}

static ssize_t nc_program_readlink(const char *path,char *buffer,size_t size) {
    if (strcmp(path,"/proc/self/exe")) return readlink(path,buffer,size);
    const char *launcher=nc_session_executable();
    if (!launcher) { errno=ENOENT; return -1; }
    size_t n=strlen(launcher);
    if (n>size) n=size;
    memcpy(buffer,launcher,n);
    return (ssize_t)n;
}
#define readlink nc_program_readlink
#endif

#define main nc_commander_main
#include "product/lmx.c"
#undef main
#ifdef LMX_BUNDLED_MUSL
#undef readlink
#endif

int main(int argc,char **argv) {
    if (argc==1 && isatty(STDERR_FILENO))
        fputs("LMX Commander: loading...\n",stderr);
    return nc_commander_main(argc,argv);
}
