/* Standalone entry for Linux bundles. Resolve everything relative to the
   launcher, independent of the caller's working directory and shell. */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#ifdef LMX_MIR
#include <sys/resource.h>
#endif

#ifndef LMX_MUSL_LOADER
#define LMX_MUSL_LOADER "ld-musl-x86_64.so.1"
#endif

static char *local(const char *dir,const char *leaf) {
    char *path;
    if (asprintf(&path,"%s/%s",dir,leaf)<0) {
        perror("LMX: program path");
        exit(2);
    }
    return path;
}

int main(int argc,char **argv) {
    char dir[PATH_MAX];
    ssize_t n=readlink("/proc/self/exe",dir,sizeof dir);
    if (n<=0 || (size_t)n>=sizeof dir) {
        fputs("LMX: cannot locate the launcher.\n",stderr);
        return 2;
    }
    dir[n]=0;
    char *end=strrchr(dir,'/');
    if (!end) return 2;
    *end=0;

    /* Both users of this directory parse path lists. musl separates
       entries on a colon or newline, ALSA on a colon or space. Pass the
       directory itself across exec when it cannot be expressed literally.
       The handle must survive exec and must not occupy a standard stream. */
    char handle[64];
    const char *base=*dir ? dir : "/";
    if (strpbrk(base," :\n")) {
        int fd=open(base,O_PATH|O_DIRECTORY);
        if (fd>=0 && fd<3) {
            int high=fcntl(fd,F_DUPFD,3);
            close(fd);
            fd=high;
        }
        if (fd<0) { perror("LMX: installation directory"); return 2; }
        snprintf(handle,sizeof handle,"/proc/self/fd/%d",fd);
        base=handle;
    }
    char **args=calloc((size_t)argc+18,sizeof *args);
    if (!args) { perror("LMX: program arguments"); return 2; }
    size_t count=0;
    args[count++]=local(dir,LMX_MUSL_LOADER);
    args[count++]="--library-path";
    args[count++]=(char *)base;
    /* The bundled client has its own plugin ABI. Keep explicit user paths. */
    const char *root=getenv("ALSA_CONFIG_DIR"),*file=getenv("ALSA_CONFIG_PATH");
    if ((!root || !*root) && (!file || !*file)
        && !access(local(dir,"alsa/alsa.conf"),R_OK)
        && setenv("ALSA_CONFIG_DIR",local(base,"alsa"),1)) {
        perror("LMX: ALSA configuration");
        return 2;
    }
#ifdef LMX_MIR
    /* Eager code generation needs a larger stack. Keep the hard limit and
       any larger soft limit already selected by the caller. */
    struct rlimit stack;
    const rlim_t needed=64UL*1024*1024;
    if (getrlimit(RLIMIT_STACK,&stack)) { perror("LMX: stack"); return 2; }
    if (stack.rlim_cur<needed) {
        stack.rlim_cur=needed;
        if (setrlimit(RLIMIT_STACK,&stack)) { perror("LMX: stack"); return 2; }
    }
    args[count++]=local(dir,"c2m");
    args[count++]="-w";
    args[count++]="-L";
    args[count++]=(char *)base;
    args[count++]="-llmxlibraries";
    args[count++]=local(dir,"commander.bmir");
    char *gui=local(dir,"sdl.bmir");
    if (!access(gui,R_OK)) {
        args[count++]="-lSDL3";
        args[count++]="-lncfont";
        args[count++]="-lnc_image";
        args[count++]=gui;
    }
    args[count++]="-O0";
    args[count++]="-eg";
#else
    args[count++]=local(dir,"lmx-gui");
#endif
    for (int i=1;i<argc;++i) args[count++]=argv[i];
    execv(args[0],args);
    fprintf(stderr,"LMX: cannot start %s: %s. Extract the whole package and check execute permissions.\n",
            args[0],strerror(errno));
    return 2;
}
