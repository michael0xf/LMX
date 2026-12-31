#ifndef NC_MATH_RASTER_H
#define NC_MATH_RASTER_H
/* The host owns nc_plot, its byte pitch and the lifetime of its ARGB buffer. */
static inline int nc_math_coord(double x) {
    return (int)((x+1.0)*0.5*(nc_plot->w-1)+0.5);
}
static inline void nc_math_pixel(int x,int y,unsigned color,int additive) {
    if ((unsigned)x>=(unsigned)nc_plot->w || (unsigned)y>=(unsigned)nc_plot->h) return;
    unsigned *p=(unsigned *)((unsigned char *)nc_plot->pixels+y*nc_plot->pitch)+x;
    if (additive) {
        unsigned r=((*p>>16)&255)+((color>>16)&255);
        unsigned g=((*p>>8)&255)+((color>>8)&255);
        unsigned b=(*p&255)+(color&255);
        color=((r>255?255:r)<<16)|((g>255?255:g)<<8)|(b>255?255:b);
    }
    *p=0xff000000|color;
}
/* A zero-size dot adds light at one pixel, for density plots. */
void nc_math_dot(double x,double y,int size,int color) {
    if (!nc_plot || !(x>=-1.0 && x<=1.0 && y>=-1.0 && y<=1.0)) return;
    int cx=nc_math_coord(x),cy=nc_math_coord(-y);
    if (size<=1) {
        nc_math_pixel(cx,cy,(unsigned)color,size==0);
        return;
    }
    int radius=size>16000 ? 16 : (int)(((long long)size*nc_plot->w+500)/1000);
    if (radius<1) radius=1;
    if (radius>16) radius=16;
    for (int j=-radius;j<=radius;++j)
        for (int i=-radius;i<=radius;++i)
            if (i*i+j*j<=radius*radius) nc_math_pixel(cx+i,cy+j,(unsigned)color,0);
}
void nc_math_line(double x0,double y0,double x1,double y1,int color) {
    if (!nc_plot || !(x0>=-1.0 && x0<=1.0 && y0>=-1.0 && y0<=1.0 &&
                       x1>=-1.0 && x1<=1.0 && y1>=-1.0 && y1<=1.0)) return;
    int x=nc_math_coord(x0),y=nc_math_coord(-y0),tx=nc_math_coord(x1),ty=nc_math_coord(-y1);
    int dx=abs(tx-x),sx=x<tx?1:-1,dy=-abs(ty-y),sy=y<ty?1:-1,err=dx+dy;
    for (;;) {
        nc_math_pixel(x,y,(unsigned)color,0);
        if (x==tx && y==ty) break;
        int step=2*err;
        if (step>=dy) { err+=dy; x+=sx; }
        if (step<=dx) { err+=dx; y+=sy; }
    }
}
#endif
