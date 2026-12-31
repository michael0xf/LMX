#ifndef LMX_DOS_LOADER_H
#define LMX_DOS_LOADER_H

#include <process.h>
#include <stddef.h>
#include <string.h>

/* Long names can alias existing directories on short-name FAT. Reject
   ambiguous module tags before a lookup, install or removal. */
static int li_dos_component(const char *name,size_t n)
{
    const char *dot = memchr(name,'.',n);
    size_t base = dot ? (size_t)(dot-name) : n;
    if (!base || base>8 || (dot && (n-base>4 || n==base+1))) return 0;
    for (size_t i=0; i<n; ++i) {
        unsigned char ch=name[i];
        if (ch<=32 || ch>=127 || strchr("+,;=[]",ch) ||
            (ch=='.' && i!=base)) return 0;
    }
    return 1;
}

/* Execute only the exact installed image. Never pass the signed path or
   user-supplied arguments through COMMAND.COM or a PATH search. */
static int li_run(const char *path,size_t count,void **args)
{
    char *argv[18];
    size_t n=strlen(path);
    if (count>16 || n<5 || strcasecmp(path+n-4,".exe")) return 2;
    argv[0]=(char *)path;
    for (size_t i=0;i<count;i++) argv[i+1]=(char *)args[i];
    argv[count+1]=NULL;
    int status=spawnv(P_WAIT,path,argv);
    return status<0 ? 2 : status;
}

#endif
