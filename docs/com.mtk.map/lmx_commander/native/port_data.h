#ifndef NC_PORT_DATA_H
#define NC_PORT_DATA_H
#include <errno.h>
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>
#include "../../../../lmx-dev/libraries/install/lmx_app_root.h"
#ifdef _WIN32
#include <port_files.h>
#endif

/* Window, terminal and the installer share one portable directory. Never
 * create a profile in the launcher's working directory or a login profile.
 * Windows paths here use the same /C:/... spelling as the file panels. */
static int nc_data_open(char *out,size_t capacity,int create) {
    char root[8192];
    if (!lmx_app_root(root,sizeof root)) return -1;
    char *base=realpath(root,NULL);
    if (!base) return -1;
    size_t n=strlen(base);
    int flags=O_RDONLY|O_DIRECTORY|O_NOFOLLOW|O_CLOEXEC;
    int parent=open(base,flags);
    int len=snprintf(out,capacity,"%s%sdata",base,n && base[n-1]=='/'?"":"/");
    free(base);
    if (parent<0) return -1;
    if (len<=0 || (size_t)len>=capacity ||
        (create && mkdirat(parent,"data",0700) && errno!=EEXIST)) {
        close(parent);
        return -1;
    }
    int dir=openat(parent,"data",flags);
    close(parent);
#ifndef _WIN32
    struct stat st;
    if (dir>=0 && (fstat(dir,&st) || st.st_uid!=geteuid() || (st.st_mode&0022))) {
        close(dir);
        return -1;
    }
#endif
    return dir;
}
static int nc_data_dir(char *out,size_t capacity) {
    int dir=nc_data_open(out,capacity,1);
    if (dir<0) return 0;
    close(dir);
    return 1;
}
static int nc_data_file(char *out,size_t capacity,const char *name) {
    if (!nc_data_dir(out,capacity)) return 0;
    size_t n=strlen(out);
    int len=snprintf(out+n,capacity-n,"/%s",name);
    return len>0 && (size_t)len<capacity-n;
}
#endif
