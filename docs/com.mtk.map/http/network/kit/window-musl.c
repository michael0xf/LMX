/* Standalone entry for the Linux desktop bundle. The loader and all GUI
   components are found relative to this executable, never to the caller. */
#define _GNU_SOURCE
#include <errno.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#ifndef LMX_MUSL_LOADER
#define LMX_MUSL_LOADER "ld-musl-x86_64.so.1"
#endif

int main(int argc,char **argv) {
    char dir[PATH_MAX],loader[PATH_MAX],app[PATH_MAX];
    ssize_t n=readlink("/proc/self/exe",dir,sizeof dir);
    if (n<=0 || (size_t)n>=sizeof dir) {
        fputs("LMX: cannot locate the window launcher.\n",stderr);
        return 2;
    }
    dir[n]=0;
    char *end=strrchr(dir,'/');
    if (!end || (size_t)(end-dir)+sizeof "/" LMX_MUSL_LOADER>sizeof loader) {
        fputs("LMX: invalid window installation path.\n",stderr);
        return 2;
    }
    *end=0;
    strcpy(loader,dir);
    strcat(loader,"/" LMX_MUSL_LOADER);
    strcpy(app,dir);
    strcat(app,"/lmx-gui");

    char **args=calloc((size_t)argc+5,sizeof *args);
    if (!args) { perror("LMX: window arguments"); return 2; }
    args[0]=loader;
    args[1]="--library-path";
    args[2]=dir;
    args[3]=app;
    for (int i=1;i<argc;++i) args[i+3]=argv[i];
    execv(loader,args);
    fprintf(stderr,"LMX: cannot start %s: %s. Extract the whole package and check execute permissions.\n",
            loader,strerror(errno));
    free(args);
    return 2;
}
