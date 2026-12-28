#ifndef NC_PORT_GPS_PLOT_H
#define NC_PORT_GPS_PLOT_H
#include <qr/port_qr_view.h>
#include <math.h>

/* The same primitives draw the SDL raster and the terminal's half cells.
   The route and the projection are owned by L2. Clip before conversion
   to integer pixels, including lines whose endpoints are both outside. */
#define NC_GP_BACK    0xff102032u
#define NC_GP_GRID    0xff20344au
#define NC_GP_GHOST   0xff526984u
#define NC_GP_LINE    0xff76c7f8u
#define NC_GP_ARROW   0xfff0f8ffu
#define NC_GP_MARK    0xff00ffffu
#define NC_GP_FIRST   0xff79ec98u
#define NC_GP_LAST    0xffff7585u
#define NC_GP_CURSOR  0xffffaa00u
static inline void nc_gp_clear(unsigned *p,int w,int h) {
    for (int y=0;y<h;y++)
        for (int x=0;x<w;x++)
            p[y*w+x]=(x%(w/6+1)==0 || y%(h/5+1)==0)?NC_GP_GRID:NC_GP_BACK;
}
static inline int nc_gp_clip(double origin,double delta,double limit,double *t0,double *t1) {
    if (delta==0) return origin>=0 && origin<=limit;
    double a=-origin/delta,b=(limit-origin)/delta;
    if (a>b) { double swap=a; a=b; b=swap; }
    if (a>*t0) *t0=a;
    if (b<*t1) *t1=b;
    return *t0<=*t1;
}
static inline void nc_gp_arrow(unsigned *p,int w,int h,double x,double y,double u,double v) {
    if (!isfinite(u) || !isfinite(v) || u<0 || v<0 || u>w-1 || v>h-1) return;
    double len=hypot(u-x,v-y);
    if (!(len>0) || !isfinite(len)) return;
    int cx=(int)round(u),cy=(int)round(v);
#ifndef NC_GUI
    int sector=(int)round(atan2(v-y,u-x)*1.2732395447351627);
    p[cy*w+cx]=NC_GP_ARROW-(unsigned)((sector+8)%8);
#else
    double ex=(u-x)*7.5/len,ey=(v-y)*7.5/len;
    for (int s=-1;s<=1;s+=2)
        nc_qr_stroke(p,w,h,cx,cy,(int)round(cx-ex+s*ey*.7),
                     (int)round(cy-ey-s*ex*.7),1,NC_GP_ARROW);
#endif
}
static inline int nc_gp_line(unsigned *p,int w,int h,double x,double y,
                             double u,double v,unsigned color,int direction) {
    double dx=u-x,dy=v-y,a=0,b=1;
    if (!isfinite(dx) || !isfinite(dy) ||
        !nc_gp_clip(x,dx,w-1,&a,&b) || !nc_gp_clip(y,dy,h-1,&a,&b)) return 0;
    int r=nc_qr_cw()>=5;
    int ax=(int)round(fmax(0,fmin(w-1,x+a*dx))),ay=(int)round(fmax(0,fmin(h-1,y+a*dy)));
    int bx=(int)round(fmax(0,fmin(w-1,x+b*dx))),by=(int)round(fmax(0,fmin(h-1,y+b*dy)));
    nc_qr_stroke(p,w,h,ax,ay,bx,by,r,color);
    if (direction && hypot(bx-ax,by-ay)>(r?26:5))
        nc_gp_arrow(p,w,h,ax,ay,(ax+bx)*.5,(ay+by)*.5);
    return 1;
}
static inline void nc_gp_dot(unsigned *p,int w,int h,double x,double y,unsigned color) {
    if (!isfinite(x) || !isfinite(y) || x<0 || y<0 || x>w-1 || y>h-1) return;
    int cx=(int)round(x),cy=(int)round(y);
    int radius=0;
    if (nc_qr_cw()>=5)
        radius=color==NC_GP_CURSOR?8:color==NC_GP_FIRST || color==NC_GP_LAST?5:
               color==NC_GP_MARK?3:1;
    for (int j=-radius;j<=radius;j++) if ((unsigned)(cy+j)<(unsigned)h)
        for (int i=-radius;i<=radius;i++) if ((unsigned)(cx+i)<(unsigned)w) {
            int d=i*i+j*j;
            if (color!=NC_GP_LAST && d>radius*radius) continue;
            if (color==NC_GP_CURSOR && d>4 && d<36) continue;
            p[(cy+j)*w+(cx+i)]=color;
        }
}
static inline void nc_gp_present(const unsigned *p,int x,int y,int w,int h) {
#ifdef NC_GUI
    nc_qr_layer(p,x,y,w,h);
#else
    for (int row=0;row<h;row++,p+=2*w) {
        int n=nc_frame_line(y+row,x,w,3);
        for (int j=0;j<n;j++) {
            unsigned a=p[j],b=p[j+w];
            int mask=(a!=NC_GP_BACK && a!=NC_GP_GRID)+2*(b!=NC_GP_BACK && b!=NC_GP_GRID);
            if (a==NC_GP_CURSOR || b==NC_GP_CURSOR) {
                nc_frame_ink(5); nc_frame_glyph("◎",3U,1);
            } else if (a==NC_GP_FIRST || b==NC_GP_FIRST) {
                nc_frame_ink(7); nc_frame_glyph("●",3U,1);
            } else if (a==NC_GP_LAST || b==NC_GP_LAST) {
                nc_frame_ink(5); nc_frame_glyph("■",3U,1);
            } else if (NC_GP_ARROW-a<8 || NC_GP_ARROW-b<8) {
                static const char *const arrow[]={"→","↘","↓","↙","←","↖","↑","↗"};
                unsigned dir=NC_GP_ARROW-a<8?NC_GP_ARROW-a:NC_GP_ARROW-b;
                nc_frame_ink(3); nc_frame_glyph(arrow[dir],3U,1);
            } else if (mask) {
                nc_frame_ink(a==NC_GP_MARK || b==NC_GP_MARK?1:
                             a==NC_GP_GHOST || b==NC_GP_GHOST?6:3);
                nc_frame_glyph(mask==1?"▀":mask==2?"▄":"█",3U,1);
            } else {
                nc_frame_ink(3); nc_frame_glyph(" ",1U,1);
            }
        }
    }
#endif
}
#endif
