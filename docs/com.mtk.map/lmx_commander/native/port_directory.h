#ifndef NC_DIRECTORY_H
#define NC_DIRECTORY_H
#include <dirent.h>
#include <wchar.h>
#include <errno.h>
#include <sys/stat.h>
#include <stdlib.h>
#include <unistd.h>
#include <string.h>

/* The handle owns the absolute directory, names and their order. No chdir. */
typedef struct {
    char *base;
    struct dirent **items;
    int n;
} NcDirectory;
static int nc_parent_first(const struct dirent **a,const struct dirent **b) {
    int p=!strcmp((*b)->d_name,"..")-!strcmp((*a)->d_name,"..");
    if(!p) p=((*b)->d_type==DT_DIR)-((*a)->d_type==DT_DIR);
    return p?p:strcmp((*a)->d_name,(*b)->d_name);
}
static int nc_visible(const struct dirent *item) { return strcmp(item->d_name,".")!=0; }
static void *nc_dir(const char *name) {
    NcDirectory *d=calloc(1,sizeof *d);
    if(!d) return NULL;
    d->base=realpath(name,NULL);
    if(!d->base || (d->n=scandir(d->base,&d->items,nc_visible,nc_parent_first))<0) {
        free(d->base); free(d); return NULL;
    }
    return d;
}
static void nc_drop(void *handle) {
    NcDirectory *d=handle;
    if(!d) return;
    while(d->n>0) free(d->items[--d->n]);
    free(d->base);free(d->items);free(d);
}
static int nc_size(void *handle) { return handle?((NcDirectory*)handle)->n:0; }
static char *nc_base(void *handle) { return handle?((NcDirectory*)handle)->base:""; }
static char *nc_name(void *handle,int i) {
    NcDirectory *d=handle;
    return d && i>=0 && i<d->n?d->items[i]->d_name:"";
}
static char *nc_path(void *handle,const char *leaf) {
    static char paths[8][8192];
    static unsigned slot;
    char *s=paths[slot++%8];
    const char *dir=nc_base(handle);
    if(leaf && leaf[0]=='/') return (char *)leaf;
    if(!leaf || !*leaf || snprintf(s,8192,"%s%s%s",dir,strcmp(dir,"/")?"/":"",leaf)>=8192) return "";
    return s;
}
static int nc_folder(void *h,int i) {
    struct stat st;
    NcDirectory *d=h;
    if(!d || i<0 || i>=d->n) return 0;
    if(d->items[i]->d_type==DT_DIR) return 1;
    if(d->items[i]->d_type!=DT_UNKNOWN && d->items[i]->d_type!=DT_LNK) return 0;
    return !stat(nc_path(h,nc_name(h,i)),&st) && S_ISDIR(st.st_mode);
}
static char *nc_initial(int side) {
    char *v=getenv(side?"LMX_RIGHT":"LMX_LEFT");
    return v && *v?v:".";
}
/* No ambiguous control characters in a confirmation prompt. */
static int nc_safe_path(const char *path) {
    mbstate_t state={0};
    while (*path) {
        wchar_t ch;
        size_t n=mbrtowc(&ch,path,MB_CUR_MAX,&state);
        if(n==(size_t)-1 || n==(size_t)-2 || !n || wcwidth(ch)<=0) return 0;
        path+=n;
    }
    return 1;
}
#endif
