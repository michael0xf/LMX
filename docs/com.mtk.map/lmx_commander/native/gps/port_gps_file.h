#ifndef NC_GPS_FILE_H
#define NC_GPS_FILE_H
#include "port_gps_file_time.h"
#include <port_table_file.h>
#include <expat.h>
#include <limits.h>
#include <ctype.h>

/* A suspended parser owns at most one point and a bounded read buffer.
 * Pass one indexes track labels. Pass two yields points in file order.
 * The L2 owner decides which tracks to keep and when to yield control. */
typedef struct {
    FILE *fp;
    XML_Parser xml;
    long long size,done;
    int depth,track,segment,point,version,extensions;
    int trkDepth,segDepth,ptDepth,extDepth,capture,field;
    int suspended,final,building,failed;
    char *names,*selected;
    int total,room,used,capacity;
    int *labels;
    char bytes[32768];
    char name[256],lat[256],lon[256],time[256],height[256],speed[256];
    char preview[1024],mapping[128];
    int map[9];
} NcGpsReader;

static int nc_gps_ext(const char *path,const char *suffix) {
    if (!path || strlen(path)<strlen(suffix)) return 0;
    path+=strlen(path)-strlen(suffix);
    while (*suffix) if (tolower((unsigned char)*path++)!=*suffix++) return 0;
    return 1;
}
static int nc_gps_kind(const char *path) {
    if (nc_gps_ext(path,".gpx")) return 1;
    if (nc_gps_ext(path,".csv")) return 2;
    if (nc_gps_ext(path,".tsv")) return 3;
    return 0;
}
static const char *nc_gps_name(int version,const char *s) {
    if (!version) return strchr(s,'|')?NULL:s;
    const char *ns=version==11?"http://www.topografix.com/GPX/1/1|":
        "http://www.topografix.com/GPX/1/0|";
    return strncmp(s,ns,strlen(ns))?NULL:s+strlen(ns);
}
static void nc_gps_reject(NcGpsReader *r) {
    r->failed=1;
    XML_StopParser(r->xml,XML_FALSE);
}
static void XMLCALL nc_gps_no_dtd(void *ctx,const XML_Char *n,const XML_Char *a,
        const XML_Char *b,int subset) {
    (void)n;(void)a;(void)b;(void)subset;
    nc_gps_reject(ctx);
}
static char *nc_gps_field(NcGpsReader *r) {
    if (r->field==1) return r->name;
    if (r->field==2) return r->time;
    if (r->field==3) return r->height;
    return r->speed;
}
static void XMLCALL nc_gps_enter(void *ctx,const XML_Char *element,const XML_Char **attr) {
    NcGpsReader *r=ctx;
    int d=++r->depth;
    if (d>128 || r->capture) { nc_gps_reject(r); return; }
    if (d==1) {
        if (!strcmp(element,"http://www.topografix.com/GPX/1/1|gpx")) r->version=11;
        else if (!strcmp(element,"http://www.topografix.com/GPX/1/0|gpx")) r->version=10;
        else if (strcmp(element,"gpx")) nc_gps_reject(r);
        return;
    }
    const char *name=nc_gps_name(r->version,element);
    if (!name) {
        r->extensions=1;
        /* Device speed in the Garmin v2 trackpoint extension or a GPX
         * emitted by this writer. Do not accept unrelated local names. */
        if (!r->extDepth || (strcmp(element,"https://michael0xf.github.io/LMX/gpx/1|speed") &&
                strcmp(element,"http://www.garmin.com/xmlschemas/TrackPointExtension/v2|speed"))) return;
        name="speed";
    }
    if (d==2 && !strcmp(name,"trk")) {
        if (r->track>=1000000 || (r->building && r->track>=r->total)) {
            nc_gps_reject(r); return;
        }
        r->track++;
        r->trkDepth=d;
        r->segment=r->point=0;
        r->name[0]=0;
        return;
    }
    if (r->trkDepth && d==3 && !strcmp(name,"trkseg")) {
        r->segDepth=d;
        r->segment++;
        return;
    }
    if (r->segDepth && d==4 && !strcmp(name,"trkpt")) {
        r->ptDepth=d;
        r->point++;
        r->lat[0]=r->lon[0]=r->speed[0]=r->time[0]=r->height[0]=0;
        for (;attr && *attr;attr+=2) {
            char *value=!strcmp(attr[0],"lat")?r->lat:!strcmp(attr[0],"lon")?r->lon:NULL;
            if (!value) { r->extensions=1; continue; }
            if (strlen(attr[1])>=256) { nc_gps_reject(r); return; }
            strcpy(value,attr[1]);
        }
        return;
    }
    if (r->trkDepth && d==3 && !strcmp(name,"name")) {
        r->extensions=1;
        r->field=1;
    } else if (r->ptDepth && d==5 && !strcmp(name,"extensions")) {
        r->extDepth=d;
        r->extensions=1;
        return;
    } else if (r->ptDepth && d==5 && !strcmp(name,"time")) r->field=2;
    else if (r->ptDepth && d==5 && !strcmp(name,"ele")) r->field=3;
    else if (r->ptDepth && (d==5 || r->extDepth) && !strcmp(name,"speed")) r->field=4;
    else { r->extensions=1; return; }
    r->capture=d;
    nc_gps_field(r)[0]=0;
}
static void XMLCALL nc_gps_chars(void *ctx,const XML_Char *text,int len) {
    NcGpsReader *r=ctx;
    if (!r->capture) return;
    char *s=nc_gps_field(r);
    int n=(int)strlen(s);
    if (len>255-n) {
        if (r->field!=1) { nc_gps_reject(r); return; }
        len=255-n;
        while (len && (text[len]&0xc0)==0x80) len--;
    }
    memcpy(s+n,text,(size_t)len);
    s[n+len]=0;
}
static void XMLCALL nc_gps_leave(void *ctx,const XML_Char *element) {
    (void)element;
    NcGpsReader *r=ctx;
    int d=r->depth--;
    if (d==r->capture) {
        char *p=nc_gps_field(r);
        size_t len=strlen(p);
        while (len && isspace((unsigned char)p[len-1])) p[--len]=0;
        size_t a=strspn(p," \t\r\n");
        if (a) memmove(p,p+a,len-a+1);
        r->capture=0;
    } else if (d==r->extDepth) r->extDepth=0;
    else if (d==r->ptDepth) {
        r->ptDepth=0;
        if (r->building && r->selected[r->track-1]) XML_StopParser(r->xml,XML_TRUE);
    } else if (d==r->segDepth) r->segDepth=0;
    else if (d==r->trkDepth) {
        r->trkDepth=0;
        if (r->building) return;
        if (r->total==r->room) {
            int cap=r->room?r->room*2:4;
            int *p=realloc(r->labels,(size_t)cap*sizeof *p);
            if (!p) { nc_gps_reject(r); return; }
            r->labels=p;
            r->room=cap;
        }
        /* One offset per track. Unnamed tracks share the fallback text. */
        if (!r->name[0]) { r->labels[r->total++]=-1; return; }
        int len=(int)strlen(r->name)+1;
        if (r->used+len>r->capacity) {
            int cap=r->capacity?r->capacity*2:256;
            char *p=realloc(r->names,(size_t)cap);
            if (!p) { nc_gps_reject(r); return; }
            r->names=p;
            r->capacity=cap;
        }
        r->labels[r->total++]=r->used;
        char *label=r->names+r->used;
        memcpy(label,r->name,(size_t)len);
        r->used+=len;
        for (char *p=label;*p;p++) if ((unsigned char)*p<32) *p=' ';
    }
}
static int nc_gps_parser(NcGpsReader *r,int building) {
    if (r->xml) XML_ParserFree(r->xml);
    r->xml=XML_ParserCreateNS(NULL,'|');
    if (!r->xml || fseek(r->fp,0,SEEK_SET)) return 0;
    r->depth=r->track=r->suspended=r->final=r->version=0;
    r->done=0;
    r->building=building;
    XML_SetUserData(r->xml,r);
    XML_SetElementHandler(r->xml,nc_gps_enter,nc_gps_leave);
    XML_SetCharacterDataHandler(r->xml,nc_gps_chars);
    XML_SetStartDoctypeDeclHandler(r->xml,nc_gps_no_dtd);
    return 1;
}
static void nc_gps_free(NcGpsReader *r) {
    if (!r) return;
    if (r->xml) XML_ParserFree(r->xml);
    if (r->fp) fclose(r->fp);
    free(r->names);
    free(r->labels);
    free(r->selected);
    free(r);
}
static NcGpsReader *nc_gps_open(const char *path,const CmdFsStat *stamp,int gpx) {
    NcGpsReader *r=calloc(1,sizeof *r);
    if (!r) return NULL;
    CmdFsStat opened;
    r->fp=nc_tf_stream(nc_tf_source(path),"rb");
    if (!r->fp || fstat(fileno(r->fp),&opened) || !nm_equal(&opened,stamp) ||
        opened.st_size<1 || opened.st_size>INT_MAX || (gpx && !nc_gps_parser(r,0))) {
        nc_gps_free(r); return NULL;
    }
    r->size=opened.st_size;
    return r;
}
static int nc_gps_progress(NcGpsReader *r) {
    return (int)(r->done*100/r->size);
}
static int nc_gps_read(NcGpsReader *r) {
    size_t n=fread(r->bytes,1,sizeof r->bytes,r->fp);
    if (ferror(r->fp) || (!n && !feof(r->fp))) return -1;
    r->done+=n;
    r->final=feof(r->fp);
    return r->done>r->size?-1:(int)n;
}
/* Return -1 for error, 0 after a chunk, 1 for a point, 2 at EOF. */
static int nc_gps_next(NcGpsReader *r) {
    enum XML_Status status;
    if (r->suspended) status=XML_ResumeParser(r->xml);
    else {
        int n=nc_gps_read(r);
        if (n<0) return -1;
        status=XML_Parse(r->xml,r->bytes,n,r->final);
    }
    if (r->failed || status==XML_STATUS_ERROR) return -1;
    r->suspended=(status==XML_STATUS_SUSPENDED);
    if (r->suspended) return 1;
    if (!r->final) return 0;
    return r->building && r->track!=r->total?-1:2;
}
static int nc_gps_select(NcGpsReader *r,int *ids,int n) {
    if (n<0 || r->total<=0) return 0;
    free(r->selected);
    r->selected=calloc((size_t)r->total,1);
    if (!r->selected) return 0;
    if (n==0) memset(r->selected,1,(size_t)r->total);
    for (int i=0;i<n;i++) r->selected[ids[i]]=1;
    return nc_gps_parser(r,1);
}
static char *nc_gps_track_name(NcGpsReader *r,int index) {
    if (index<0 || index>=r->total) return "";
    int offset=r->labels[index];
    return offset<0?"(без имени)":r->names+offset;
}
static int nc_gps_separator(NcGpsReader *r,int tsv) {
    if (tsv) return '\t';
    int sep=',',quoted=0;
    for (int i=0;i<(int)sizeof r->bytes;i++) {
        int c=fgetc(r->fp);
        if (c==EOF || c=='\r' || c=='\n') break;
        if (c=='"') quoted=!quoted;
        if (!quoted && (c==';' || c=='\t')) { sep=c; break; }
    }
    if (ferror(r->fp) || fseek(r->fp,0,SEEK_SET)) return 0;
    return sep;
}

/* CSV fields retain their spelling in the shared sheet. The mapping dialog
 * uses one-based numbers, 0 for an omitted optional column. */
static void nc_gps_column(NcGpsReader *r,int col,const char *field) {
    static const char *const keys[][10]={
        {"latitude","lat","latitude_deg","latitude (deg)","широта","Широта","ШИРОТА",NULL},
        {"longitude","lon","lng","long","longitude_deg","longitude (deg)","долгота","Долгота","ДОЛГОТА",NULL},
        {"time","datetime","timestamp","utc","date_time","время","Время","ВРЕМЯ",NULL},
        {"elevation","ele","alt","altitude","height","alt_m","высота","Высота","ВЫСОТА",NULL},
        {"speed","device_speed","speed_mps","velocity","скорость","Скорость","СКОРОСТЬ",NULL},
        {NULL},
        {"track","trk","track_id","трек","Трек",NULL},
        {"segment","seg","segment_id","сегмент","Сегмент",NULL},
        {"point","point_id","number","точка","Точка",NULL}
    };
    char word[64];
    size_t n=0;
    while (*field && isspace((unsigned char)*field)) field++;
    while (*field && n+1<sizeof word) {
        unsigned char c=(unsigned char)*field++;
        word[n++]=(char)(c<128?tolower(c):c);
    }
    while (n && isspace((unsigned char)word[n-1])) n--;
    word[n]=0;
    for (int i=0;i<9;i++)
        for (int j=0;keys[i][j];j++)
            if (!strcmp(keys[i][j],word)) {
                if (!r->map[i]) r->map[i]=col+1;
                r->map[5]=1;
                return;
            }
}
static char *nc_gps_mapping(NcGpsReader *r,int columns) {
    int *m=r->map;
    /* Never guess a column already assigned to another field. */
    for (int k=0;k<2;k++) if (!m[k]) {
        for (int col=1;col<=columns;col++) {
            int taken=0;
            for (int j=0;j<9;j++) if (j!=5 && m[j]==col) taken=1;
            if (!taken) { m[k]=col; break; }
        }
    }
    if (!m[5]) {
        if (columns>=3) m[2]=3;
        if (columns>=4) m[3]=4;
        if (columns>=5) m[4]=5;
    }
    snprintf(r->mapping,sizeof r->mapping,"%d,%d,%d,%d,%d,%d",m[0],m[1],m[2],m[3],m[4],m[5]);
    return r->mapping;
}
static int nc_gps_map(NcGpsReader *r,int columns,const char *s) {
    if (!s || !*s) s=r->mapping;
    int chosen[6]={0,0,0,0,0,r->map[5]},i=0;
    for (;;) {
        if (i>=6 || !*s) return 0;
        char *end;
        long n=strtol(s,&end,10);
        if (end==s || n<0 || (i<2 && !n) || n>(i==5?1:columns)) return 0;
        if (i<5 && n) for (int j=0;j<i;j++) if (chosen[j]==n) return 0;
        chosen[i++]=(int)n;
        while (*end==' ' || *end=='\t') end++;
        if (!*end) break;
        if (*end!=',') return 0;
        s=end+1;
    }
    if (i<2) return 0;
    memcpy(r->map,chosen,sizeof chosen);
    if (!chosen[5]) r->map[6]=r->map[7]=r->map[8]=0;
    return 1;
}
static void nc_gps_show(NcGpsReader *r,int col,const char *s) {
    if (!col) r->preview[0]=0;
    size_t n=strlen(r->preview);
    if (n+1>=sizeof r->preview) return;
    snprintf(r->preview+n,sizeof r->preview-n,"%s%s",col?"  |  ":"",s);
    for (char *p=r->preview+n;*p;p++) if ((unsigned char)*p<32) *p=' ';
}
static int nc_gps_index(const char *s,int fallback) {
    if (!s || !*s) return fallback;
    char *end;
    long n=strtol(s,&end,10);
    return *end || n<=0 || n>=INT_MAX?fallback:(int)n;
}
static char *nc_gps_decimal(char *s) {
    if (!s || !*s) return s;
    char *comma=strchr(s,',');
    if (comma) {
        *comma='.';
        char *end;
        double x=strtod(s,&end);
        if (*end || end==s || !isfinite(x)) *comma=',';
    }
    return s;
}

typedef struct {
    FILE *fp;
    NcSheetTemp tmp;
    int kind,started;
    long long length;
} NcGpsWriter;
static void nc_gps_abort(NcGpsWriter *w) {
    if (!w) return;
    if (w->fp) fclose(w->fp);
    nc_tf_release(&w->tmp);
    free(w);
}
static NcGpsWriter *nc_gps_begin(const char *path,CmdFsStat *stamp) {
    NcGpsWriter *w=calloc(1,sizeof *w);
    if (!w) return NULL;
    w->tmp.parent=w->tmp.dir=-1;
    w->kind=nc_gps_kind(path);
    if (w->kind && nc_tf_begin(&w->tmp,path,stamp)==1 && (w->fp=nc_tf_create(&w->tmp,stamp))) {
        const char *start=w->kind==1?"<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            "<gpx version=\"1.1\" creator=\"LMX\" xmlns=\"http://www.topografix.com/GPX/1/1\""
            " xmlns:lmx=\"https://michael0xf.github.io/LMX/gpx/1\">\n":
            w->kind==2?"time,latitude,longitude,elevation,device_speed,track,segment,point\r\n":
            "time\tlatitude\tlongitude\televation\tdevice_speed\ttrack\tsegment\tpoint\r\n";
        if (fputs(start,w->fp)>=0) return w;
    }
    nc_gps_abort(w);
    return NULL;
}
static int nc_gps_escaped(FILE *f,const char *s,int sep) {
    int quote=sep && (strchr(s,sep) || strpbrk(s,"\"\r\n"));
    if (quote && fputc('"',f)<0) return 0;
    while (*s) {
        unsigned char c=(unsigned char)*s++;
        if (sep) {
            if (quote && c=='"' && fputc('"',f)<0) return 0;
            if (fputc(c,f)<0) return 0;
        } else {
            if (c<32 && c!=9 && c!=10 && c!=13) return 0;
            const char *escaped=c=='&'?"&amp;":c=='<'?"&lt;":c=='>'?"&gt;":c=='"'?"&quot;":NULL;
            if ((escaped?fputs(escaped,f):fputc(c,f))<0) return 0;
        }
    }
    return !quote || fputc('"',f)>=0;
}
static int nc_gps_row(NcGpsWriter *w,int boundary,const char *time,const char *lat,const char *lon,
        const char *height,const char *speed,const char *track,int segment,const char *number,int zone) {
    FILE *f=w->fp;
    if (w->kind!=1) {
        int sep=w->kind==2?',':'\t';
        const char *fields[]={time,lat,lon,height,speed,track};
        for (int j=0;j<6;j++) if (!nc_gps_escaped(f,fields[j],sep) || fputc(sep,f)<0) return 0;
        return fprintf(f,"%d%c",segment,sep)>0 && nc_gps_escaped(f,number,sep) && fputs("\r\n",f)>=0;
    }
    if (boundary) {
        if (w->started && fputs("</trkseg>\n",f)<0) return 0;
        if (boundary==2) {
            if (w->started && fputs("</trk>\n",f)<0) return 0;
            if (fputs("<trk>\n",f)<0) return 0;
        }
        if (fputs("<trkseg>\n",f)<0) return 0;
    }
    w->started=1;
    if (fputs("<trkpt lat=\"",f)<0 || !nc_gps_escaped(f,lat,0) || fputs("\" lon=\"",f)<0 ||
            !nc_gps_escaped(f,lon,0) || fputs("\">",f)<0) return 0;
    if (*height && (fputs("<ele>",f)<0 || !nc_gps_escaped(f,height,0) || fputs("</ele>",f)<0)) return 0;
    if (*time) {
        char iso[64];
        if (nc_gps_iso(iso,nc_gps_utc(time,zone))) time=iso;
        else if (!nc_gps_local(time) || strlen(time)<19) return 0;
        if (fputs("<time>",f)<0 || !nc_gps_escaped(f,time,0) || fputs("</time>",f)<0) return 0;
    }
    if (*speed && (fputs("<extensions><lmx:speed>",f)<0 || !nc_gps_escaped(f,speed,0) ||
            fputs("</lmx:speed></extensions>",f)<0)) return 0;
    return fputs("</trkpt>\n",f)>=0;
}
static int nc_gps_seal(NcGpsWriter *w) {
    FILE *f=w->fp;
    int ok=w->kind!=1 || fputs("</trkseg>\n</trk>\n</gpx>\n",f)>=0;
    if (ferror(f) || fflush(f)) ok=0;
    long n=ftell(f);
    w->fp=NULL;
    if (fclose(f) || n<=0 || !ok) return 0;
    int fd=nc_tf_reopen(&w->tmp);
    if (fd<0) return 0;
    return !close(fd) && w->tmp.sealed.st_size==n;
}
static int nc_gps_allowed(const char *src,const CmdFsStat *original,const char *path,const CmdFsStat *out) {
    return src && path && original && !nc_tf_same(src,path) && (!out || !nm_identity(original,out));
}
#endif
