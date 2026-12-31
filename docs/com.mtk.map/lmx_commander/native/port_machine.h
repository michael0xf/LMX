#ifndef LMX_COMMANDER_MACHINE_H
#define LMX_COMMANDER_MACHINE_H
#include <cJSON.h>
#include "port_machine_io.h"

/* The service chooses the bytes and labels of remote cells, never a
   local pathname. Keep the authenticated destination separate from text. */
typedef struct {
    char route[33],label[33],folder[4096],title[4160];
    cJSON *list;
    int mask,places;
} NmDir;
typedef struct {
    char route[33],path[4096],version[33],label[33];
    int remote;
} NmEnd;
typedef struct {
    NmEnd src,dst;
    char token[33],message[256],scratch[4096];
    long long at;
    int op,ready,remove,reading;
} NmPlan;
static NmPlan nm_plan;
static NmEnd nm_edited;
static int nm_editing;

/* Keep type-ahead for the panel that is awaiting a reply. The current
 * operation never consumes a future confirmation from this queue. */
typedef struct { int key,x,y; char bytes[8]; } NmKey;
static NmKey nm_keys[256];
static unsigned nm_first,nm_count;
static void nm_discard_keys(void) { nm_count=nm_first=0; }
static void nm_defer(int k,const char *text,int x,int y) {
    if (nm_count>=256) return;
    NmKey *item=&nm_keys[(nm_first+nm_count++)%256];
    item->key=k; item->x=x; item->y=y;
    memcpy(item->bytes,text,8);
}
static int nm_take(char *text,int *x,int *y) {
    if (!nm_count) return 0;
    NmKey *item=&nm_keys[nm_first++%256];
    nm_count--;
    memcpy(text,item->bytes,8);
    *x=item->x; *y=item->y;
    return item->key;
}

static void nm_wait(void) {
#ifdef _WIN32
    Sleep(1);
#else
    usleep(1000);
#endif
}
static char *nm_string(cJSON *row,const char *key) {
    return cJSON_GetStringValue(cJSON_GetObjectItemCaseSensitive(row,key));
}
static int nm_ok(cJSON *row) {
    return row && cJSON_IsTrue(cJSON_GetObjectItemCaseSensitive(row,"ok"));
}
static char *nm_reason(cJSON *row) {
    static char text[256];
    char *s=nm_string(row,"error");
    if (!s || !strcmp(s,"outcomeUnknown")) s="Connection lost";
    snprintf(text,sizeof text,"%s",s);
    return text;
}
static int nm_valid(const char *s) {
    if (!s || !*s || strlen(s)>255 || !strcmp(s,".") || !strcmp(s,"..") ||
        strpbrk(s,"/\\:")) return 0;
    for (;*s;++s) if ((unsigned char)*s<32 || *s==127) return 0;
    return 1;
}
static int nm_peer(const char *s) {
    return s && *s && strlen(s)<=32 &&
        strspn(s,"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-")==strlen(s);
}
static void nm_drop(NmDir *d) {
    if (d) { cJSON_Delete(d->list); free(d); }
}
static NmDir *nm_new(const char *route,const char *label,const char *folder,int places) {
    if (!route || (*route && !nm_peer(route)) || !nm_peer(label) || !folder || strlen(folder)>=4096) return NULL;
    NmDir *d=calloc(1,sizeof *d);
    if (!d) return NULL;
    d->list=cJSON_CreateArray();
    if (!d->list) { free(d); return NULL; }
    d->places=places;
    strcpy(d->route,route); strcpy(d->label,label); strcpy(d->folder,folder);
    if (places) strcpy(d->title,"Places   Roots");
    else snprintf(d->title,sizeof d->title,"%s:/%s",label,folder);
    return d;
}
static int nm_place(NmDir *d,const char *label,const char *route) {
    if (!d || !nm_peer(label)) return 0;
    cJSON *r=cJSON_CreateObject();
    if (!r || !cJSON_AddStringToObject(r,"name",label) ||
        !cJSON_AddStringToObject(r,"route",route) || !cJSON_AddItemToArray(d->list,r)) {
        cJSON_Delete(r); return 0;
    }
    return 1;
}
#include "port_roots.h"

/* Never copy local paths from an fsPlaces reply. Cache only the fields
 * used to address peers, keeping the existing owner/peer order. */
static int nm_peers(cJSON *reply) {
    NmDir *d=nm_new("","local","",1);
    if (!d) return 0;
    if (nm_ok(reply)) {
        nm_place(d,nm_string(reply,"owner"),"");
        cJSON *v,*a=cJSON_GetObjectItemCaseSensitive(reply,"machines");
        cJSON_ArrayForEach(v,a) {
            char *s=cJSON_GetStringValue(v);
            if (nm_peer(s)) nm_place(d,s,s);
        }
    }
    cJSON_Delete(nr_peers);
    nr_peers=d->list;
    free(d);
    return 1;
}
static NmDir *nm_places(void) {
    NmDir *d=nm_new("","local","",1);
    if (!d) return NULL;
    if (!nr_initial(d->list)) { nm_drop(d); return NULL; }
    cJSON *sources[]={nr_local,nr_peers},*v;
    for (int i=0;i<2;i++) {
        cJSON_ArrayForEach(v,sources[i]) {
            cJSON *copy=cJSON_Duplicate(v,1);
            if (!copy || !cJSON_AddItemToArray(d->list,copy)) {
                cJSON_Delete(copy);
                nm_drop(d);
                return NULL;
            }
        }
    }
    return d;
}
static int nm_page(NmDir *d,cJSON *reply,int offset) {
    cJSON *rows=cJSON_GetObjectItemCaseSensitive(reply,"entries");
    cJSON *next=cJSON_GetObjectItemCaseSensitive(reply,"next");
    if (!d || !cJSON_IsArray(rows) || !cJSON_IsNumber(next)) return -2;
    int n=cJSON_GetArraySize(rows);
    if (n>32 || offset>1000000-n || (next->valueint!=-1 && (!n || next->valueint!=offset+n))) return -2;
    while (rows->child) {
        cJSON *r=cJSON_DetachItemFromArray(rows,0);
        char *version=nm_string(r,"version");
        if (!nm_valid(nm_string(r,"name")) || !version || strlen(version)!=32 ||
            !cJSON_IsBool(cJSON_GetObjectItemCaseSensitive(r,"dir")) || !cJSON_AddItemToArray(d->list,r)) {
            cJSON_Delete(r); return -2;
        }
    }
    return next->valueint;
}
static cJSON *nm_item(NmDir *d,int i) {
    /* Only a remote directory has an implicit ".." entry. All places,
     * including the local filesystem root, are real selectable rows. */
    if (!d || i<0 || (!d->places && !i)) return NULL;
    return cJSON_GetArrayItem(d->list,d->places?i:i-1);
}
/* Rows move when a device appears or disappears. Match by local path or
 * remote route, never by display label or by a stale row number. */
static int nm_selection(NmDir *d,NmDir *old,int focus,const char *back) {
    const char *local=back,*route=NULL;
    if (!back && old) {
        if (old->places) {
            cJSON *r=nm_item(old,focus);
            local=nm_string(r,"local");
            route=nm_string(r,"route");
        } else route=old->route;
    }
    if (!local && !route) return 0;
    int i=0;
    cJSON *row;
    cJSON_ArrayForEach(row,d->list) {
        const char *s=nm_string(row,local?"local":"route");
        if (s && (local?nr_equal(local,s):!strcmp(route,s))) return i;
        ++i;
    }
    return 0;
}
/* A remote parent is identified by both route and path. A refresh or
 * a different machine with the same leaf name is not an upward step. */
static int nm_child_cursor(NmDir *parent,NmDir *from) {
    if (!from || from->places || strcmp(from->route,parent->route)) return 0;
    const char *leaf=strrchr(from->folder,'/');
    size_t len=leaf?(size_t)(leaf-from->folder):0;
    if (strlen(parent->folder)!=len || strncmp(from->folder,parent->folder,len)) return 0;
    leaf=leaf?leaf+1:from->folder;
    int index=0;
    cJSON *row;
    cJSON_ArrayForEach(row,parent->list) {
        ++index;
        if (!strcmp(nm_string(row,"name"),leaf)) return index;
    }
    return 0;
}
static int nm_folder(NmDir *d,int i) {
    return i==0 || cJSON_IsTrue(cJSON_GetObjectItemCaseSensitive(nm_item(d,i),"dir"));
}
static int nm_row(NmDir *d,int i,char *out) {
    const char *name=(i || d->places)?nm_string(nm_item(d,i),"name"):"..";
    return snprintf(out,4128,"%3d %s%s",i+1,d->places?"":nm_folder(d,i)?"/":" ",name?name:"");
}
static char *nm_join(const char *dir,const char *name) {
    static char result[4096];
    if (!dir || !nm_valid(name)) return NULL;
    size_t n=strlen(dir);
    int len=snprintf(result,sizeof result,"%s%s%s",dir,n && dir[n-1]!='/'?"/":"",name);
    return len>0 && len<(int)sizeof result?result:NULL;
}
static char *nm_child(NmDir *d,int i) {
    if (i) return nm_join(d->folder,nm_string(nm_item(d,i),"name"));
    static char parent[4096];
    strcpy(parent,d->folder);
    char *sep=strrchr(parent,'/');
    if (sep) *sep=0; else parent[0]=0;
    return parent;
}
static void nm_label(NmEnd *p,char *dst) {
    if (p->remote) snprintf(dst,8192,"%s:/%s",p->label,p->path);
    else strcpy(dst,p->path);
}
static int nm_end(NmEnd *p,NmDir *d,const char *folder,const char *name,const char *version) {
    char *path=nm_join(d?d->folder:folder,name);
    if (!path) return 0;
    strcpy(p->path,path);
    if (d) {
        p->remote=1; strcpy(p->route,d->route); strcpy(p->label,d->label);
        if (version) strcpy(p->version,version);
    }
    return 1;
}
static NmPlan *nm_begin(int op) {
    nm_abandon();
    memset(&nm_plan,0,sizeof nm_plan);
    nm_plan.op=op;
    return &nm_plan;
}
static int nm_prepare(NmDir *a,int i,const char *base,NmDir *b,const char *dest,
                      const char *leaf,const char *rename,char *src,char *dst) {
    NmPlan *j=&nm_plan;
    cJSON *item=nm_item(a,i);
    if (a && j->op!=7) leaf=nm_string(item,"name");
    if (j->op==7) {
        if (!a || !nm_end(&j->dst,a,NULL,rename,NULL)) return 0;
    } else {
        if (!nm_end(&j->src,a,base,leaf,nm_string(item,"version"))) return 0;
        if (j->op==5 || j->op==6) {
            if (!nm_end(&j->dst,b,dest,*rename?rename:leaf,NULL)) return 0;
            if (a && b && !strcmp(a->route,b->route) && !strcmp(j->src.path,j->dst.path)) return 0;
        }
    }
    nm_label(&j->src,src); nm_label(&j->dst,dst);
    return 1;
}
static int nm_saving(const char *file) {
    NmPlan *j=nm_begin(4);
    j->dst=nm_edited;
    if (!file || strlen(file)>=sizeof j->src.path) return 0;
    strcpy(j->src.path,file);
    return 1;
}
static int nm_reader(int edit) {
    NmPlan *j=&nm_plan;
    char *path=nm_scratch(j->src.path);
    if (!path || strlen(path)>=sizeof j->scratch) return 0;
    strcpy(j->scratch,path);
    j->reading=edit?2:1;
    return 1;
}
static void nm_opened(void) {
    nm_edited=nm_plan.src;
    nm_editing=1;
}
static char *nm_display(char *local) {
    static char label[8192];
    if (!nm_editing) return local;
    nm_label(&nm_edited,label);
    return label;
}
static void nm_forgot(void) {
    if (nm_editing) nm_release();
    nm_editing=0;
}
static int nm_finished(cJSON *r,long long next,int done) {
    if (!nm_ok(r) || cJSON_GetNumberValue(cJSON_GetObjectItemCaseSensitive(r,"next"))!=(double)next ||
        !!cJSON_IsTrue(cJSON_GetObjectItemCaseSensitive(r,"done"))!=done) return 0;
    if (done && (nm_plan.op==4 || nm_plan.op==6)) {
        char *version=nm_string(r,"version");
        if (!version || strlen(version)!=32) return 0;
        if (nm_plan.op==6) strcpy(nm_plan.dst.version,version);
        else strcpy(nm_edited.version,version);
    }
    return 1;
}
static int nm_valid_chunk(cJSON *r,long long off,const char *version) {
    char *s=nm_string(r,"hex"),*v=nm_string(r,"version");
    if (!s || !v || strcmp(v,version) || strlen(s)>32768 || strlen(s)%2) return 0;
    double end=cJSON_GetNumberValue(cJSON_GetObjectItemCaseSensitive(r,"next"));
    double size=cJSON_GetNumberValue(cJSON_GetObjectItemCaseSensitive(r,"size"));
    return end==off+strlen(s)/2 && end<=size && (*s || end==size) &&
        (end==size)==!!cJSON_IsTrue(cJSON_GetObjectItemCaseSensitive(r,"eof"));
}
static NmPlan *nm_job(void) { return &nm_plan; }
static NmEnd *nm_in(void) { return &nm_plan.src; }
static NmEnd *nm_out(void) { return &nm_plan.dst; }
static int nm_same(void) {
    return nm_plan.src.remote && nm_plan.dst.remote && !strcmp(nm_plan.src.route,nm_plan.dst.route);
}
static int nm_identical(NmDir *a,NmDir *b) {
    return a && b && !strcmp(a->route,b->route) && !strcmp(a->folder,b->folder);
}
static int nm_read_end(cJSON *r) {
    return cJSON_IsTrue(cJSON_GetObjectItemCaseSensitive(r,"eof"));
}
static char *nm_status(void) {
    snprintf(nm_plan.message,sizeof nm_plan.message,"%lld bytes   Esc Cancel",nm_plan.at);
    return nm_plan.message;
}
static char *nm_error(const char *msg) {
    snprintf(nm_plan.message,sizeof nm_plan.message,"%s",msg?msg:"Connection lost");
    return nm_plan.message;
}
static int nm_viewing(void) { return nm_editing; }
#endif
