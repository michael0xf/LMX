#ifndef NC_MATH_PLOT_H
#define NC_MATH_PLOT_H

/* The device caches a square plot, separate from the text viewport. The
   LMX demonstrations supply normalized coordinates with positive Y up. */
static SDL_Surface *nc_plot;
static SDL_Rect nc_plot_dst;
static unsigned long long nc_plot_serial;
static unsigned nc_plot_stamp;

void nc_math_close(void) {
    if (nc_plot) SDL_DestroySurface(nc_plot);
    nc_plot=NULL;
}
int nc_math_begin(int x,int y,int w,int h,unsigned long long serial,int refresh) {
    nc_plot_serial=serial;
    int width=w*ui.cw, height=h*ui.ch;
    int side=width<height?width:height;
    if (side<2 || !ui.canvas) {
        nc_math_close();
        return -1;
    }
    SDL_Rect dst={x*ui.cw+(width-side)/2,y*ui.ch+(height-side)/2,side,side};
    nc_plot_dst=dst;
    if (!nc_plot || nc_plot->w!=side) {
        nc_math_close();
        nc_plot=SDL_CreateSurface(side,side,SDL_PIXELFORMAT_ARGB8888);
        if (!nc_plot) return -1;
        refresh=1;
    }
    if (!refresh) return 0;
    ++nc_plot_stamp;
    SDL_FillSurfaceRect(nc_plot,NULL,0xff08162a);
    return 1;
}
static void nc_math_blit(void) {
    if (nc_plot && ui.frame->serial==nc_plot_serial &&
        nc_visible(nc_plot_dst.x,nc_plot_dst.y,nc_plot_dst.w,nc_plot_dst.h))
        SDL_BlitSurface(nc_plot,NULL,ui.canvas,&nc_plot_dst);
}
static inline int nc_math_coord(double x) {
    return (int)((x+1.0)*0.5*(nc_plot->w-1)+0.5);
}
static inline void nc_math_pixel(int x,int y,unsigned color,int additive) {
    if ((unsigned)x>=(unsigned)nc_plot->w || (unsigned)y>=(unsigned)nc_plot->h) return;
    unsigned *p=(unsigned *)((Uint8 *)nc_plot->pixels+y*nc_plot->pitch)+x;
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
