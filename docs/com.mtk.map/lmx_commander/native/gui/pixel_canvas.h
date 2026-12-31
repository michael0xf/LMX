/* Target-independent pixel surface for the Commander viewer and Paint.
   A packed buffer uses an unsigned-pixel pitch. Indexed displays provide
   a sink instead. All layout, clipping and pixel sampling happen here. */
#ifndef NC_PIXEL_CANVAS_H
#define NC_PIXEL_CANVAS_H
static inline void nc_draw_view(NcSurface s,NcViewport r,int lens) {
    NcBitmap b=brush.image;
    int z=lens?brush.zoom:1;
    NcPaintView *v=&brush.view[lens];
    *v=(NcPaintView){r.x,r.y,r.w,r.h,0,0,z};
    if (lens) {
        v->left=r.x+(r.w-z)/2-brush.cx*z;
        v->top=r.y+(r.h-z)/2-brush.cy*z;
    } else {
        brush.panX=nc_pan(brush.panX,b.w,r.w);
        brush.panY=nc_pan(brush.panY,b.h,r.h);
        v->left=r.x+(r.w>b.w?(r.w-b.w)/2:-brush.panX);
        v->top=r.y+(r.h>b.h?(r.h-b.h)/2:-brush.panY);
    }
    int gap=lens?0:2;
    int ax=v->left+brush.x*z-gap,ay=v->top+brush.y*z-gap;
    int bx=ax+2*gap+z-1,by=ay+2*gap+z-1;
    NcViewport clip=nc_intersect(r,s.clip);
    for (int y=clip.y;y<clip.y+clip.h;y++) for (int x=clip.x;x<clip.x+clip.w;x++) {
        int dx=x-v->left,dy=y-v->top;
        unsigned rgb=lens?0xff192535:0xff101923;
        if (dx>=0 && dy>=0 && dx<b.w*z && dy<b.h*z) {
            rgb=nc_picture_colour(b.data[dy/z*b.w+dx/z],x-r.x,y-r.y);
            if (z>=8 && (!(dx%z) || !(dy%z))) rgb=0xff000000u|((rgb&0xfefefe)>>1);
        }
        /* Outline the selected pixel without replacing its centre at 1:1. */
        if (x>=ax-1 && x<=bx+1 && y>=ay-1 && y<=by+1) {
            if (x<ax || x>bx || y<ay || y>by) rgb=0xff161616;
            else if (x==ax || x==bx || y==ay || y==by) rgb=0xffffde57;
        }
        nc_put_pixel(s,x,y,rgb);
    }
}
static inline void nc_draw_paint(NcSurface s,NcViewport r) {
    int split=r.w/2;
    if (!brush.image.data || split<2 || r.h<1) return;
    nc_draw_view(s,(NcViewport){r.x,r.y,split-1,r.h},0);
    nc_draw_view(s,(NcViewport){r.x+split+1,r.y,r.w-split-1,r.h},1);
}

/* Device adapters convert native messages into these actions. A negative
   result delegates to the ordinary LMX event loop (menus, controls, etc). */
enum { NC_POINT_MOVE, NC_POINT_DRAW, NC_POINT_PICK, NC_POINT_PAN,
       NC_POINT_RELEASE, NC_POINT_WHEEL };
static inline int nc_paint_pointer(int x,int y,int action,int drag,int wheel) {
    if (!brush.active) return -1;
    if (action==NC_POINT_RELEASE) { brush.stroke=brush.pan=0; return 0; }
    if (brush.strip || !brush.image.data) return -1;
    if (action==NC_POINT_MOVE && brush.pan) {
        brush.panX+=brush.dragX-x; brush.panY+=brush.dragY-y;
        brush.dragX=x; brush.dragY=y;
        return 1205;
    }
    for (int i=0;i<2;i++) {
        NcPaintView v=brush.view[i];
        if (x<v.x || y<v.y || x>=v.x+v.w || y>=v.y+v.h || !v.zoom) continue;
        if (action==NC_POINT_WHEEL) {
            if (wheel) nc_paint_zoom(wheel>0?1:-1);
            return 1205;
        }
        if (action==NC_POINT_PAN) {
            if (!i) { brush.pan=1; brush.dragX=x; brush.dragY=y; brush.stroke=0; }
            return 0;
        }
        if (x<v.left || y<v.top) break;
        int px=(x-v.left)/v.zoom,py=(y-v.top)/v.zoom;
        if (px>=brush.image.w || py>=brush.image.h) break;
        int ox=brush.x,oy=brush.y;
        nc_paint_mark(px,py,!i);
        if (action==NC_POINT_PICK) nc_paint_pick();
        if (action==NC_POINT_DRAW) {
            brush.stroke=1+i;
            if (!nc_paint_put()) return 1206;
        } else if (action==NC_POINT_MOVE && brush.stroke==1+i && drag) {
            if (!nc_paint_stroke(ox,oy,0)) return 1206;
        } else brush.stroke=0;
        return 1205;
    }
    brush.stroke=0;
    return -1;
}
#endif
