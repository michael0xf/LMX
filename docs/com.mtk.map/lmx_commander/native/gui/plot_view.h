#ifndef NC_PLOT_VIEW_H
#define NC_PLOT_VIEW_H

#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math_examples.h>
#ifdef _WIN32
#include <io.h>
#include <fcntl.h>
#endif

/* Plot is an output device. It receives the resolved arguments of ordinary
   calls in the running program. Only a completed frame replaces the image. */
void nc_math_line(double,double,double,double,int);
void nc_math_dot(double,double,int,int);
typedef struct { double x,y,u,v; int size,ink; } NcPlotMark;
typedef struct {
    NcPlotMark *marks;
    int count, room, failed;
    char note[96];
} NcPlotLayer;
typedef struct {
    NcPlotLayer current, previous, draft;
    char status[256];
    unsigned char *bytes;
    size_t used, room;
} NcPlotView;
static NcPlotLayer nc_plt_child, *nc_plt_capture;
enum { NC_PLOT_CAP = 1048576 };

static void nc_plt_add(NcPlotMark mark) {
    NcPlotLayer *l=nc_plt_capture;
    if (!l || l->failed) return;
    if (!isfinite(mark.x) || !isfinite(mark.y) || !isfinite(mark.u) || !isfinite(mark.v)) {
        l->failed=1;
        return;
    }
    if (l->count==l->room) {
        if (l->room>=NC_PLOT_CAP) { l->failed=2; return; }
        int room=l->room ? 2*l->room : 256;
        NcPlotMark *p=realloc(l->marks,room*sizeof *p);
        if (!p) { l->failed=2; return; }
        l->marks=p;
        l->room=room;
    }
    l->marks[l->count++]=mark;
}
static void nc_plt_line(double x,double y,double u,double v,int ink) {
    nc_plt_add((NcPlotMark){x,y,u,v,-1,ink});
}
static void nc_plt_dot(double x,double y,int size,int ink) {
    nc_plt_add((NcPlotMark){x,y,0,0,size<0?1:size,ink});
}
static void nc_plt_note(double value) {
    NcPlotLayer *l=nc_plt_capture;
    if (!l) { printf("%.9g\n",value); return; }
    if (!isfinite(value)) { l->failed=1; return; }
    snprintf(l->note,sizeof l->note,"note  # %.9g",value);
}

/* --run -pN uses the IDE's exact-length input. Both processes are the
   same executable. Ordinary output may precede the records and footer. */
typedef struct { char magic[8]; int count,failed; char note[96]; } NcPlotFooter;
static int nc_plt_token(const char *path) {
    if (path[0]!='-' || path[1]!='p' || !path[2] ||
        strspn(path+2,"0123456789")!=strlen(path+2)) return 0;
    nc_plt_capture=&nc_plt_child;
    return 1;
}
static int nc_plt_return(int status) {
    /* A returned integer is independent of the success of the drawing. */
    return nc_plt_capture==&nc_plt_child ? 0 : status;
}
static int nc_plt_worker_finish(int status) {
    NcPlotLayer *l=&nc_plt_child;
    if (!status) {
        NcPlotFooter end={"LMXplot",l->count,l->failed,{0}};
        memcpy(end.note,l->note,sizeof end.note);
#ifdef _WIN32
        fflush(stdout);
        _setmode(_fileno(stdout),_O_BINARY);
#endif
        if ((l->count && fwrite(l->marks,sizeof *l->marks,l->count,stdout)!=(size_t)l->count)
            || fwrite(&end,sizeof end,1,stdout)!=1 || fflush(stdout)) status=1;
    }
    free(l->marks);
    return status;
}
static char *nc_plt_example(int i) {
    return (char *)nc_examples[i>=0 && i<8 ? i : 0];
}
static NcPlotView *nc_plt_new(void) { return calloc(1,sizeof(NcPlotView)); }
static void nc_plt_cancel(NcPlotView *v) {
    free(v->bytes);
    v->bytes=NULL;
    v->used=v->room=0;
    v->status[0]=0;
}
static void nc_plt_reset(NcPlotView *v) {
    nc_plt_cancel(v);
    free(v->previous.marks);
    free(v->current.marks);
    free(v->draft.marks);
    memset(v,0,sizeof *v);
}
static void nc_plt_drop(NcPlotView *v) {
    if (v) { nc_plt_reset(v); free(v); }
}
static int nc_plt_fail(NcPlotView *v,const char *message) {
    nc_plt_cancel(v);
    snprintf(v->status,sizeof v->status,"%s",message);
    return -1;
}
static char *nc_plt_status(NcPlotView *v) {
    if (v->status[0]) return v->status;
    return v->current.note[0]?v->current.note:"Автозапуск LMX при правке";
}
static int nc_plt_history(NcPlotView *v) { return v->previous.count>0; }
static void nc_plt_local(NcPlotView *v) { nc_plt_capture=&v->draft; }
static int nc_plt_commit(NcPlotView *v) {
    nc_plt_capture=NULL;
    if (v->draft.failed) {
        free(v->draft.marks);
        memset(&v->draft,0,sizeof v->draft);
        return nc_plt_fail(v,"Не удалось построить рисунок");
    }
    free(v->previous.marks);
    v->previous=v->current;
    v->current=v->draft;
    memset(&v->draft,0,sizeof v->draft);
    nc_plt_cancel(v);
    return 1;
}
static int nc_plt_receive(NcPlotView *v,const char *p,int n) {
    size_t limit=NC_PLOT_CAP*(sizeof(NcPlotMark)+1);
    if (v->used+n>limit) return 0;
    if (v->room<v->used+n) {
        size_t room=2*(v->used+n);
        if (room>limit) room=limit;
        unsigned char *data=realloc(v->bytes,room);
        if (!data) return 0;
        v->bytes=data;
        v->room=room;
    }
    memcpy(v->bytes+v->used,p,n);
    v->used+=n;
    return 1;
}
static int nc_plt_finish(NcPlotView *v,int status) {
    NcPlotFooter end;
    if (status || v->used<sizeof end) {
        if (v->used) {
            v->bytes[v->used-1]=0;
            char *msg=(char *)v->bytes;
            if (strstr(msg,"division by zero") || strstr(msg,"divide by zero"))
                return nc_plt_fail(v,"Деление на ноль");
            if (!strncmp(msg,"IDE:",4)) {
                char detail[256];
                snprintf(detail,sizeof detail,"Проверьте код %.190s",msg+4);
                return nc_plt_fail(v,detail);
            }
        }
        return nc_plt_fail(v,"Проверьте код в IDE");
    }
    size_t offset=v->used-sizeof end;
    memcpy(&end,v->bytes+offset,sizeof end);
    if (memcmp(end.magic,"LMXplot",8) || end.count<0 || end.count>NC_PLOT_CAP ||
        offset<end.count*sizeof(NcPlotMark))
        return nc_plt_fail(v,"Неполный рисунок");
    if (end.failed) return nc_plt_fail(v,end.failed==1?"Нет конечного результата":"Слишком большой рисунок");
    size_t len=end.count*sizeof(NcPlotMark);
    memmove(v->bytes,v->bytes+offset-len,len);
    v->draft.marks=(NcPlotMark *)v->bytes;
    v->bytes=NULL;
    v->draft.count=end.count;
    end.note[sizeof end.note-1]=0;
    memcpy(v->draft.note,end.note,sizeof end.note);
    return nc_plt_commit(v);
}
static void nc_plt_draw(NcPlotView *v,int compare) {
    for (int old=compare;old>=0;--old) {
        NcPlotLayer *l=old?&v->previous:&v->current;
        for (int i=0;i<l->count;i++) {
            NcPlotMark m=l->marks[i];
            int color=old ? 0xaa83ff : m.ink;
            if (m.size<0) nc_math_line(m.x,m.y,m.u,m.v,color);
            else nc_math_dot(m.x,m.y,m.size,color);
        }
    }
}
#endif
