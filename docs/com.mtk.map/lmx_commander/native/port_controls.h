#ifndef NC_PORT_CONTROLS_H
#define NC_PORT_CONTROLS_H
#include <dirent.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <string.h>
#include <stdio.h>
#ifdef _WIN32
#include <port_files.h>
#endif

/* Cache one stat per file. Sorting never consults the filesystem inside a
   comparison. Keep .. and directories ahead of the files in every mode. */
enum { NC_ORDER_NAME, NC_ORDER_EXT, NC_ORDER_SIZE, NC_ORDER_TIME };
typedef struct {
    struct dirent *item;
    const char *extension;
    unsigned long long value;
    int reverse;
} NcOrderEntry;
static int nc_control_compare(const void *a,const void *b) {
    const NcOrderEntry *x=a,*y=b;
    int p=!strcmp(x->item->d_name,".."),q=!strcmp(y->item->d_name,"..");
    if (p!=q) return q-p;
    int l=x->item->d_type==DT_DIR,r=y->item->d_type==DT_DIR;
    if (l!=r) return r-l;
    if (x->reverse) { x=b; y=a; }
    if (x->extension) {
        int cmp=strcmp(x->extension,y->extension);
        if (cmp) return cmp;
    }
    if (x->value!=y->value) return x->value>y->value?-1:1;
    return strcmp(x->item->d_name,y->item->d_name);
}
static int nc_control_sort(const char *folder,void *entries,int count,int mode,int reverse) {
    if (count<2) return 1;
    struct dirent **items=entries;
    NcOrderEntry *order=calloc((size_t)count,sizeof *order);
    if (!order) return 0;
    for (int i=0;i<count;i++) {
        char path[8192];
        order[i].item=items[i];
        order[i].reverse=reverse;
        if (mode==NC_ORDER_NAME || !strcmp(items[i]->d_name,"..")) continue;
        if (mode==NC_ORDER_EXT) {
            const char *name=items[i]->d_name,*dot=strrchr(name,'.');
            /* .profile has no extension, .profile.bak has one. */
            order[i].extension=dot && dot!=name && items[i]->d_type!=DT_DIR ? dot+1 : "";
            continue;
        }
        if (mode==NC_ORDER_SIZE && items[i]->d_type==DT_DIR) continue;
        int n=snprintf(path,sizeof path,"%s%s%s",folder,strcmp(folder,"/")?"/":"",items[i]->d_name);
        if (n<0 || (size_t)n>=sizeof path) continue;
#ifdef _WIN32
        WCHAR *name=nc_normal(path);
        WIN32_FILE_ATTRIBUTE_DATA data;
        int ok=name && *name && GetFileAttributesExW(name,GetFileExInfoStandard,&data);
        free(name);
        if (!ok) continue;
        if (mode==NC_ORDER_TIME) order[i].value=((unsigned long long)data.ftLastWriteTime.dwHighDateTime<<32)
                                   |data.ftLastWriteTime.dwLowDateTime;
        else order[i].value=((unsigned long long)data.nFileSizeHigh<<32)|data.nFileSizeLow;
#else
        struct stat st;
        if (lstat(path,&st)) continue;
        if (mode==NC_ORDER_TIME) order[i].value=(unsigned long long)st.st_mtime^(1ULL<<63);
        else order[i].value=st.st_size<0?0:(unsigned long long)st.st_size;
#endif
    }
    qsort(order,(size_t)count,sizeof *order,nc_control_compare);
    for (int i=0;i<count;i++) items[i]=order[i].item;
    free(order);
    return 1;
}
#ifdef NC_GUI
extern char *nc_control_paste(void);
#else
static char *nc_control_paste(void) { return NULL; }
#endif
#endif
