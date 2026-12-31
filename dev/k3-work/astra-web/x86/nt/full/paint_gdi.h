/* Pixel coordinates are relative to the DIB until the final blit. Keep
   both view transforms for mouse hit testing between paints. */
static void nt_view(unsigned *dst,int stride,int x,int w,int h,int lens){
    NcBitmap b=brush.image;
    int z=lens?brush.zoom:1;
    NcPaintView *v=&brush.view[lens];
    *v=(NcPaintView){x,0,w,h,0,0,z};
    if(lens){
        v->left=x+(w-z)/2-brush.cx*z;
        v->top=(h-z)/2-brush.cy*z;
    }else{
        brush.panX=nc_pan(brush.panX,b.w,w);
        brush.panY=nc_pan(brush.panY,b.h,h);
        v->left=x+(w>b.w?(w-b.w)/2:-brush.panX);
        v->top=h>b.h?(h-b.h)/2:-brush.panY;
    }
    int d=lens?0:2, size=z+2*d;
    int ax=v->left+brush.x*z-d, ay=v->top+brush.y*z-d;
    for(int j=0;j<h;j++){
        int sy=j-v->top;
        unsigned *row=dst+j*stride;
        for(int i=x;i<x+w;i++){
            int sx=i-v->left;
            unsigned rgb=lens?0x192535:0x101923;
            if(sx>=0 && sx<b.w*z && sy>=0 && sy<b.h*z){
                rgb=nc_picture_colour(b.data[(sy/z)*b.w+sx/z],i-x,j);
                if(z>=8 && (!(sy%z) || !(sx%z))) rgb=(rgb&0xfefefe)>>1;
            }
            int edge=max(max(ax-i,i-ax-size+1),max(ay-j,j-ay-size+1));
            if(edge==0) rgb=0xffde57;
            if(edge==1) rgb=0x161616;
            row[i]=rgb;
        }
    }
}
static RECT canvas;
void nt_picture_draw(HDC dc,int cw,int ch){
    RECT r=viewer.cells;
    int w=(r.right-r.left)*cw,h=(r.bottom-r.top)*ch;
    int left=r.left*cw,top=r.top*ch;
    SetRectEmpty(&canvas);
    if(w<1 || h<1 || w>NC_IMAGE_RASTER/4 || h>NC_IMAGE_RASTER/(4*w)) return;
    /* Allocate at most the visible area. A zoomed canvas can be many
       times the size of available memory on a 32-bit workstation. */
    unsigned *data=calloc((size_t)w*h,sizeof *data);
    if(!data) return;
    if(brush.active){
        if(w<8 || !brush.image.data){free(data);return;}
        canvas=(RECT){left,top,left+w,top+h};
        nt_view(data,w,0,w/2-1,h,0);
        nt_view(data,w,w/2+1,w-w/2-1,h,1);
    }else if(pic.pixels){
        int dx=0,dy=0,sw=pic.w,sh=pic.h;
        if(viewer.actual){
            w=sw=min(w,sw);
            h=sh=min(h,sh);
            dx=viewer.dx=nc_pan(viewer.dx,pic.w,w);
            dy=viewer.dy=nc_pan(viewer.dy,pic.h,h);
        }else if((int64_t)w*sh>(int64_t)h*sw){
            w=max(1,(int)((int64_t)sw*h/sh));
        }else{
            h=max(1,(int)((int64_t)sh*w/sw));
        }
        left+=((r.right-r.left)*cw-w)/2;
        top+=((r.bottom-r.top)*ch-h)/2;
        for(int y=0;y<h;y++){
            unsigned *src=pic.pixels+(dy+(int)((int64_t)y*sh/h))*pic.w+dx;
            for(int x=0;x<w;x++)
                data[y*w+x]=nc_picture_colour(src[(int64_t)x*sw/w],x,y);
        }
    }else{free(data);return;}
    BITMAPINFO info={0};
    info.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);
    info.bmiHeader.biWidth=w;
    info.bmiHeader.biHeight=-h;
    info.bmiHeader.biPlanes=1;
    info.bmiHeader.biBitCount=32;
    info.bmiHeader.biCompression=BI_RGB;
    StretchDIBits(dc,left,top,w,h,0,0,w,h,data,&info,DIB_RGB_COLORS,SRCCOPY);
    free(data);
}

/* -1 delegates to normal Commander controls, 0 consumes the event,
   1205 requests a fresh frame and 1206 reports a failed undo allocation. */
int nt_picture_mouse(UINT msg,int x,int y,WPARAM buttons){
    if(!brush.active) return -1;
    if(msg==WM_LBUTTONUP || msg==WM_MBUTTONUP || msg==WM_CAPTURECHANGED){
        brush.stroke=brush.pan=0;
        return 0;
    }
    if(IsRectEmpty(&canvas) || !brush.image.data)
        return msg==WM_LBUTTONDOWN?-1:0;
    x-=canvas.left; y-=canvas.top;
    if(msg==WM_MOUSEMOVE && brush.pan){
        brush.panX+=brush.dragX-x; brush.panY+=brush.dragY-y;
        brush.dragX=x; brush.dragY=y;
        return 1205;
    }
    if(y<0 || y>=canvas.bottom-canvas.top){
        brush.stroke=0;
        return msg==WM_LBUTTONDOWN?-1:0;
    }
    if(brush.strip) return 0;
    for(int i=0;i<2;i++){
        NcPaintView v=brush.view[i];
        if(x<v.x || x>=v.x+v.w) continue;
        if(msg==WM_MOUSEWHEEL){
            nc_paint_zoom((SHORT)HIWORD(buttons)>0?1:-1);
            return 1205;
        }
        if(!i && msg==WM_MBUTTONDOWN){
            brush.pan=1; brush.dragX=x; brush.dragY=y; brush.stroke=0;
            return 0;
        }
        if(x<v.left || y<v.top) break;
        int px=(x-v.left)/v.zoom,py=(y-v.top)/v.zoom;
        if(px>=brush.image.w || py>=brush.image.h) break;
        int ox=brush.x,oy=brush.y;
        nc_paint_mark(px,py,!i);
        if(msg==WM_RBUTTONDOWN) nc_paint_pick();
        if(msg==WM_LBUTTONDOWN){
            brush.stroke=1+i;
            if(!nc_paint_put()) return 1206;
        }else if(msg==WM_MOUSEMOVE && brush.stroke==1+i && (buttons&MK_LBUTTON)){
            if(!nc_paint_stroke(ox,oy,0)) return 1206;
        }else brush.stroke=0;
        return 1205;
    }
    brush.stroke=0;
    return 0;
}
