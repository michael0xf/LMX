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
#include "math_raster.h"
#endif
