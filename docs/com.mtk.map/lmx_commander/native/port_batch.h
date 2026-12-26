#ifndef LMX_COMMANDER_BATCH_H
#define LMX_COMMANDER_BATCH_H
#include "port_machine.h"
#ifndef _WIN32
#include <dirent.h>
#endif

/* Own the plan, including both pathnames. A panel may move while the job
 * is running. The queue contains the included entries in breadth-first
 * order; an F6 removes emptied directories on the reverse pass. */
typedef struct {
    char *src,*dst;
    char version[33],identity[33];
    CmdFsStat stamp;
    int folder,skip,keep,rename;
    long long size;
} NbItem;
typedef struct {
    NmEnd from,to;
    NbItem **rows;
    int count,cap,op,book,marked,side,pos,back,done,files,active;
    long long bytes,total;
    char message[192];
} NbBatch;
static NbBatch nb;
static NbBatch *nb_job(void) { return &nb; }
static NbItem *nb_at(int i) { return i>=0 && i<nb.count?nb.rows[i]:NULL; }
static void nb_clear(void) {
    for (int i=0;i<nb.count;i++) {
        free(nb.rows[i]->src); free(nb.rows[i]->dst); free(nb.rows[i]);
    }
    free(nb.rows);
    memset(&nb,0,sizeof nb);
}
static int nb_active(void) { return nb.active; }
static char *nb_path(NmDir *d,int i) {
    static char key[4097];
    if (!d || !i) return NULL;
    char *p=nm_child(d,i);
    if (!p) return NULL;
    key[0]='/'; strcpy(key+1,p);
    return key;
}
static int nb_changed(NmDir *old,NmDir *d) {
    return !old || !d || old->places || d->places ||
           strcmp(old->route,d->route) || strcmp(old->label,d->label);
}
static int nb_start(NmDir *a,NmDir *b,const char *dest,int op,int side,int marked) {
    nb_clear();
    nb.op=op; nb.side=side; nb.book=side+(a?2:0); nb.marked=marked;
    if (a) {
        nb.from.remote=1;
        strcpy(nb.from.route,a->route); strcpy(nb.from.label,a->label);
    }
    if (b) {
        nb.to.remote=1; dest=b->folder;
        strcpy(nb.to.route,b->route); strcpy(nb.to.label,b->label);
    }
    if (!dest || strlen(dest)>=sizeof nb.to.path) return 0;
    strcpy(nb.to.path,dest);
    return 1;
}
static char *nb_copy_path(const char *base,const char *leaf) {
    char *s=nm_join(base,leaf);
    return s?strdup(s):NULL;
}
static int nb_push(const char *path,const char *dest,const char *leaf,const char *version) {
    if (!path || *path!='/' || !path[1] || strlen(path)>=4096 || !nm_valid(leaf) ||
        nb.count>=100000 || (version && strlen(version)!=32)) return 0;
    if (nb.count==nb.cap) {
        int capacity=nb.cap?nb.cap*2:32;
        NbItem **p=realloc(nb.rows,(size_t)capacity*sizeof *p);
        if (!p) return 0;
        nb.rows=p; nb.cap=capacity;
    }
    NbItem *v=calloc(1,sizeof *v);
    if (!v) return 0;
    nb.rows[nb.count++]=v;
    v->src=strdup(path);
    v->dst=nb_copy_path(dest,leaf);
    if (!v->src || !v->dst) return 0;
    if (version) strcpy(v->version,version);
    return 1;
}
static int nb_root(const char *path,const char *rename,const char *version) {
    const char *leaf=path?strrchr(path,'/'):NULL;
    if (!leaf || !nm_valid(++leaf)) return 0;
    if (rename && *rename) leaf=rename;
    if (!nb_push(path,nb.to.path,leaf,version)) return 0;
    NbItem *v=nb.rows[nb.count-1];
    if (nb.from.remote && nb.to.remote && !strcmp(nb.from.route,nb.to.route)) {
        size_t n=strlen(path+1);
        if (!strncmp(path+1,v->dst,n) && (!v->dst[n] || v->dst[n]=='/')) return 0;
        /* Moving a parent could change another source in the same plan. */
        n=strlen(v->dst);
        for (int i=0;i<nb.count;i++) {
            NbItem *u=nb.rows[i];
            const char *s=u->src+1;
            size_t m=strlen(u->dst);
            if ((!strncmp(s,v->dst,n) && (!s[n] || s[n]=='/')) ||
                (!strncmp(path+1,u->dst,m) && (!path[1+m] || path[1+m]=='/'))) return 0;
        }
    }
    for (int i=0;i+1<nb.count;i++) if (!strcmp(nb.rows[i]->dst,v->dst)) return 0;
    return 1;
}
static int nb_child(NbItem *v,cJSON *row) {
    char *name=nm_string(row,"name");
    char *path=nb_copy_path(v->src,name);
    int ok=path && nb_push(path,v->dst,name,nm_string(row,"version"));
    free(path);
    return ok;
}
static char *nb_route(void) { return nb.from.route; }
static int nb_remote(void) { return nb.from.remote; }
static int nb_same(void) {
    return nb.from.remote && nb.to.remote && !strcmp(nb.from.route,nb.to.route);
}
static int nb_remote_stat(NbItem *v,cJSON *r,int removing) {
    char *ver=nm_string(r,"version"),*id=nm_string(r,"identity");
    double n=cJSON_GetNumberValue(cJSON_GetObjectItemCaseSensitive(r,"size"));
    cJSON *dir=cJSON_GetObjectItemCaseSensitive(r,"dir");
    if (!ver || !id || strlen(ver)!=32 || strlen(id)!=32 || !cJSON_IsBool(dir) ||
        !(n>=0 && n<=9007199254740991.) || (double)(long long)n!=n) return 0;
    if (removing) {
        if (!cJSON_IsTrue(dir) || strcmp(v->identity,id)) return 0;
        strcpy(nm_plan.src.version,ver);
    } else {
        if (*v->version && strcmp(ver,v->version)) return 0;
        strcpy(v->version,ver); strcpy(v->identity,id);
        v->folder=cJSON_IsTrue(dir);
        v->size=(long long)n;
    }
    return 1;
}
static int nb_local_stat(NbItem *v) {
    CmdFsStat *m=&v->stamp;
    int ok=nm_parent(v->src) && !fstatat(nm_file.dir,nm_file.leaf,m,AT_SYMLINK_NOFOLLOW) &&
        (S_ISDIR(m->st_mode) || (S_ISREG(m->st_mode) && m->st_size>=0));
    nm_abandon();
    if (!ok) return 0;
    v->folder=S_ISDIR(m->st_mode);
    v->size=v->folder?0:m->st_size;
    return 1;
}
static int nb_size(NbItem *v) {
    if (v->size>9007199254740991LL-nb.total) return 0;
    nb.total+=v->size;
    if (!v->folder || v->rename) nb.files++;
    return 1;
}
static int nb_children(NbItem *v) {
    int fd=nm_directory(v->src);
    if (fd<0) return 0;
    CmdFsStat m;
    if (fstat(fd,&m) || !nm_identity(&m,&v->stamp)) { close(fd); return 0; }
    DIR *dir=fdopendir(fd);
    if (!dir) { close(fd); return 0; }
    int ok=1;
    for (;;) {
        errno=0;
        struct dirent *e=readdir(dir);
        if (!e) { if (errno) ok=0; break; }
        const char *name=e->d_name;
        if (!strcmp(name,".") || !strcmp(name,"..")) continue;
        char *path=nb_copy_path(v->src,name);
        ok=path && nb_push(path,v->dst,name,NULL);
        free(path);
        if (!ok) break;
    }
    if (fstat(fd,&m) || !nm_equal(&m,&v->stamp)) ok=0;
    closedir(dir);
    return ok;
}
static int nb_bound(void) {
    if (!nb.active || nb.from.remote) return 1;
    NbItem *v=nb_at(nb.pos);
    return v && nm_equal(&nm_file.stamp,&v->stamp);
}
static int nb_local_dir(int remove) {
    NbItem *v=nb_at(nb.pos);
    int ok=v && nm_parent(remove?v->src:v->dst);
    if (ok && remove) {
        CmdFsStat m;
        ok=!fstatat(nm_file.dir,nm_file.leaf,&m,AT_SYMLINK_NOFOLLOW) &&
           S_ISDIR(m.st_mode) && nm_identity(&m,&v->stamp) &&
           !unlinkat(nm_file.dir,nm_file.leaf,AT_REMOVEDIR);
    } else if (ok) ok=!mkdirat(nm_file.dir,nm_file.leaf,0700);
    nm_abandon();
    return ok;
}
static int nb_advance(char *src,char *dst,int first) {
    if (first) { nb.active=1; nb.pos=0; }
    else if (nb.back) --nb.pos;
    else {
        NbItem *v=nb_at(nb.pos);
        if (!v->folder || v->rename) { ++nb.done; nb.bytes+=v->size; }
        ++nb.pos;
    }
    for (;;) {
        if (nb.pos<0) return 0;
        if (nb.pos>=nb.count) {
            if (nb.op!=6) return 0;
            nb.pos=nb.count-1; nb.back=1;
        }
        NbItem *v=nb.rows[nb.pos];
        if (!v->skip && (!nb.back || (v->folder && !v->keep && !v->rename))) {
            int op=nb.back?8:v->folder && !v->rename?7:nb.op;
            NmPlan *j=nm_begin(op);
            j->src=nb.from; j->dst=nb.to;
            strcpy(j->src.path,v->src+nb.from.remote);
            strcpy(j->src.version,v->version);
            strcpy(j->dst.path,v->dst);
            nm_label(&j->src,src); nm_label(&j->dst,dst);
            return 1;
        }
        nb.pos+=nb.back?-1:1;
    }
}
static char *nb_status(void) {
    if (!nb.active) return nm_status();
    snprintf(nb.message,sizeof nb.message,"%d/%d files  %lld/%lld bytes  Esc Cancel",
             nb.done,nb.files,nb.bytes+nm_plan.at,nb.total);
    return nb.message;
}
static char *nb_title(const char *op) {
    snprintf(nb.message,sizeof nb.message,"%s  %d files  %lld bytes  %d entries",op,nb.files,nb.total,nb.count);
    return nb.message;
}
#endif
