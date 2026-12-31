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
    NcViewport r0={0,0,w,h};
    NcSurface surface={data,w,r0,NULL};
    if(brush.active){
        if(w<8 || !brush.image.data){free(data);return;}
        canvas=(RECT){left,top,left+w,top+h};
        nc_draw_paint(surface,r0);
    }else if(pic.pixels){
        nc_draw_picture(surface,r0,&pic,viewer.actual,&viewer.dx,&viewer.dy);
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
    int action;
    switch(msg){
    case WM_LBUTTONUP: case WM_MBUTTONUP: case WM_CAPTURECHANGED:
        return nc_paint_pointer(0,0,NC_POINT_RELEASE,0,0);
    case WM_LBUTTONDOWN: action=NC_POINT_DRAW; break;
    case WM_RBUTTONDOWN: action=NC_POINT_PICK; break;
    case WM_MBUTTONDOWN: action=NC_POINT_PAN; break;
    case WM_MOUSEMOVE: action=NC_POINT_MOVE; break;
    case WM_MOUSEWHEEL: action=NC_POINT_WHEEL; break;
    default: return -1;
    }
    if(IsRectEmpty(&canvas)) return msg==WM_LBUTTONDOWN?-1:0;
    int result=nc_paint_pointer(x-canvas.left,y-canvas.top,action,buttons&MK_LBUTTON,(SHORT)HIWORD(buttons));
    return result<0 && msg!=WM_LBUTTONDOWN?0:result;
}
