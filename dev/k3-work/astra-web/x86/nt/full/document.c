/* NT 4 document preview. The shared codec has first refusal (including
   JPEG passthrough). Only rasterize a complete, supported page here.
   No shell, PostScript, external resources, or embedded font programs. */
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <math.h>
#include <ctype.h>
#include <string.h>
#include <stdlib.h>
#include <stdbool.h>
#include <stdio.h>

typedef struct { double a,b,c,d,x,y; } Matrix;
static const Matrix identity={1,0,0,1,0,0};
static Matrix compose(Matrix m,Matrix t){
    return (Matrix){m.a*t.a+m.c*t.b,m.b*t.a+m.d*t.b,
                    m.a*t.c+m.c*t.d,m.b*t.c+m.d*t.d,
                    m.a*t.x+m.c*t.y+m.x,m.b*t.x+m.d*t.y+m.y};
}
typedef struct {
    HDC dc;
    HBITMAP bitmap,previous;
    unsigned *bits;
    int w,h,scale,commands;
} Canvas;
typedef struct {
    Matrix m;
    COLORREF fill,stroke;
    double width;
    int evenodd;
} Style;

static int canvas(Canvas *c,double w,double h,int white){
    if(c->dc || !(w>0 && h>0 && w<=8192 && h<=8192)) return 0;
    c->w=(int)ceil(w);
    c->h=(int)ceil(h);
    int count=c->w*c->h;
    if(count>8388608) return 0;
    c->scale=count<=2097152?2:1;
    BITMAPINFO info={0};
    info.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);
    info.bmiHeader.biWidth=c->w*c->scale;
    info.bmiHeader.biHeight=-c->h*c->scale;
    info.bmiHeader.biPlanes=1;
    info.bmiHeader.biBitCount=32;
    c->dc=CreateCompatibleDC(NULL);
    if(!c->dc) return 0;
    c->bitmap=CreateDIBSection(c->dc,&info,DIB_RGB_COLORS,(void **)&c->bits,NULL,0);
    if(!c->bitmap || !(c->previous=SelectObject(c->dc,c->bitmap))) return 0;
    memset(c->bits,white?255:0,4u*count*c->scale*c->scale);
    SetBkMode(c->dc,TRANSPARENT);
    SetTextAlign(c->dc,TA_LEFT|TA_BASELINE);
    return 1;
}
static void dispose(Canvas *c){
    if(c->previous) SelectObject(c->dc,c->previous);
    if(c->bitmap) DeleteObject(c->bitmap);
    if(c->dc) DeleteDC(c->dc);
}
static int coord(double v){return (int)floor(v+0.5);}
static int point(Matrix m,double x,double y,POINT *p){
    double u=m.a*x+m.c*y+m.x,v=m.b*x+m.d*y+m.y;
    if(!(fabs(u)<=1000000 && fabs(v)<=1000000)) return 0;
    p->x=coord(u); p->y=coord(v);
    return 1;
}
static int vertex(Canvas *c,Matrix m,double x,double y,int move){
    POINT p;
    if(++c->commands>131072 || !point(m,x,y,&p)) return 0;
    return move?MoveToEx(c->dc,p.x,p.y,NULL):LineTo(c->dc,p.x,p.y);
}
static int curve(Canvas *c,Matrix m,const double *v){
    POINT pts[3];
    for(int i=0;i<3;i++) if(!point(m,v[2*i],v[2*i+1],pts+i)) return 0;
    return ++c->commands<=131072 && PolyBezierTo(c->dc,pts,3);
}
static int finish(Canvas *c,Style s,int fill,int stroke){
    HDC dc=c->dc;
    if(!EndPath(dc)) return 0;
    fill=fill && s.fill!=CLR_INVALID;
    stroke=stroke && s.stroke!=CLR_INVALID;
    if(!fill && !stroke) return AbortPath(dc);
    double width=s.width*sqrt(fabs(s.m.a*s.m.d-s.m.b*s.m.c));
    if(stroke && !(width>=0 && width<=2048)) return 0;
    HPEN pen=stroke?CreatePen(PS_SOLID,max(1,coord(width)),s.stroke):NULL;
    HBRUSH brush=fill?CreateSolidBrush(s.fill):NULL;
    HGDIOBJ oldp=pen?SelectObject(dc,pen):NULL;
    HGDIOBJ oldb=brush?SelectObject(dc,brush):NULL;
    int ok=(!fill || oldb) && (!stroke || oldp) &&
           SetPolyFillMode(dc,s.evenodd?ALTERNATE:WINDING) &&
           (fill?(stroke?StrokeAndFillPath(dc):FillPath(dc)):StrokePath(dc));
    if(oldp) SelectObject(dc,oldp);
    if(oldb) SelectObject(dc,oldb);
    if(pen) DeleteObject(pen);
    if(brush) DeleteObject(brush);
    return ok;
}
static int box(Canvas *c,Matrix m,double x,double y,double w,double h){
    return vertex(c,m,x,y,1) && vertex(c,m,x+w,y,0) &&
           vertex(c,m,x+w,y+h,0) && vertex(c,m,x,y+h,0) && CloseFigure(c->dc);
}

static int number(const char **cursor,double *value){
    const char *p=*cursor;
    while(*p && strchr(" \t\r\n,",*p)) p++;
    if(!*p || !strchr("0123456789+-.",*p)) return 0;
    char *end;
    *value=strtod(p,&end);
    if(end==p || !(fabs(*value)<=1000000)) return 0;
    *cursor=end;
    return 1;
}

#include "document_svg.h"
#include "document_pdf.h"

/* A DIB has no reliable alpha channel on NT. With solid colours, equality
   against a second background gives an exact coverage mask per sample. */
unsigned *nt_document(const unsigned char *src,int bytes,int kind,int page,int *w,int *h){
    Canvas c={0},mask={0};
    unsigned *data=NULL;
    if(kind==-2){
        if(!svg_render(&c,src,bytes,0) || !svg_render(&mask,src,bytes,1) ||
           mask.w!=c.w || mask.h!=c.h) goto done;
    }else if(!pdf_render(&c,src,bytes,page)) goto done;
    if(!GdiFlush()) goto done;
    data=malloc(4u*c.w*c.h);
    if(!data) goto done;
    int n=c.scale;
    for(int y=0;y<c.h;y++) for(int x=0;x<c.w;x++){
        unsigned r=0,g=0,b=0,a=0;
        for(int j=0;j<n;j++) for(int i=0;i<n;i++){
            int k=(y*n+j)*c.w*n+x*n+i;
            unsigned v=c.bits[k]&0xffffff;
            if(mask.bits && (mask.bits[k]&0xffffff)!=v) continue;
            r+=v>>16; g+=(v>>8)&255; b+=v&255; a++;
        }
        data[y*c.w+x]=a?(((255*a+n*n/2)/(n*n))<<24) |
                          ((r/a)<<16) | ((g/a)<<8) | (b/a):0;
    }
    *w=c.w; *h=c.h;
done:
    dispose(&mask);
    dispose(&c);
    return data;
}
