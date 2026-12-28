#ifndef NC_KEY_FACES_H
#define NC_KEY_FACES_H
/* Compositing and input share pixel geometry. The character grid only
   supplies the bounding box of the pane. */
typedef struct {
    int row,col,x,y,role;
    char label[16];
} NcFace;
static struct {
    int x,y,w,h,dx,dy,r,n;
    NcFace face[87];
} pad;

void nc_keyboard_begin(int x,int y,int w,int h) {
    pad.n=0;
    pad.x=x*ui.cw; pad.w=w*ui.cw;
    pad.y=y*ui.ch; pad.h=h*ui.ch;
    int step=pad.w/13;
    if (step>pad.h/7) step=pad.h/7;
    pad.dx=pad.w/13;
    if (pad.dx>step*5/4) pad.dx=step*5/4;
    pad.dy=pad.h/7;
    if (pad.dy>step*5/4) pad.dy=step*5/4;
    pad.r=(step-1)/2-step/24;
    if (pad.r>256) pad.r=256;
}
void nc_keycap(int row,int col,int role,const char *label) {
    if (pad.n>=87 || pad.r<1 || !label || !*label) return;
    int n=12+(row&1);
    NcFace *b=&pad.face[pad.n++];
    b->row=row; b->col=col; b->role=role;
    b->x=pad.x+(pad.w+(2*col+1-n)*pad.dx)/2;
    /* Adjacent disks share a tangent between two consecutive pixel centres.
       Keep the rest of the bottom row on its normal staggered grid. */
    if (row==6 && (col==5 || col==6))
        b->x=pad.x+pad.w/2+(col==5?-pad.r-1:pad.r);
    b->y=pad.y+(pad.h+(2*row-6)*pad.dy)/2;
    snprintf(b->label,sizeof b->label,"%s",label);
}
static int nc_key_hit(float x,float y) {
    if (!ui.keyboard || !ui.frame || !ui.frame->keypad || !pad.n) return 0;
    int px=(int)(x*ui.px/ui.logicalW), py=(int)(y*ui.py/ui.logicalH);
    if (px<pad.x || px>=pad.x+pad.w || py<pad.y || py>=pad.y+pad.h) return 0;
    for (int i=0;i<pad.n;++i) {
        const NcFace *b=&pad.face[i];
        int dx=px-b->x, dy=py-b->y;
        if (dx>=-pad.r && dx<=pad.r && dy>=-pad.r && dy<=pad.r &&
            dx*dx+dy*dy<=pad.r*pad.r) return 1600+16*b->row+b->col;
    }
    return -1; /* Inside pane but outside every key. Consume without input. */
}
static NcInk nc_face_ink(int role,int light) {
    if (role==1) return (NcInk){0xc9f8ff,0x125170};
    if (role==4) return (NcInk){0x042039,0x6ce5d2};
    if (role==5) return (NcInk){0xffedee,0x873951};
    if (role==6) return (NcInk){0xe7eaff,0x364d86};
    return light ? (NcInk){0x122c56,0xc4e0fa} : (NcInk){0xe8f6ff,0x1e467d};
}
/* Shrinking the font renderer's destination makes narrow vertical strokes
   disappear. For longer labels, rasterize at the normal cell size first
   and average the covered pixels when fitting them into the disk. */
static void nc_face_label(const NcFace *b,int r,unsigned bg,unsigned fg) {
    int columns=0,bytes=(int)strlen(b->label);
    for (int i=0;i<bytes;++i) if ((b->label[i]&192)!=128) ++columns;
    int w=ui.cw*columns,h=ui.ch,stride=ui.canvas->pitch/4;
    unsigned *center=(unsigned *)ui.canvas->pixels+b->y*stride+b->x;
    if (w<=r*5/3 && h<=r*3/2) {
        nc_font_draw(ui.font,b->label,bytes,center-h/2*stride-w/2,stride,w,h,fg);
        return;
    }
    if (w<1 || h<1 || w>512 || h>256 || r<3) return;
    int width=r*5/3,height=width*h/w;
    if (height>r*3/2) { height=r*3/2; width=height*w/h; }
    if (!width || !height) return;
    unsigned *pixels=malloc((size_t)w*h*sizeof *pixels);
    if (!pixels) return;
    for (int i=0;i<w*h;i++) pixels[i]=bg;
    if (nc_font_draw(ui.font,b->label,bytes,pixels,w,w,h,fg)) {
        for (int y=0;y<height;y++) for (int x=0;x<width;x++) {
            unsigned red=0,green=0,blue=0;
            int left=x*w,top=y*h;
            for (int v=top/height;v*height<top+h;v++) {
                int dy=SDL_min((v+1)*height,top+h)-SDL_max(v*height,top);
                for (int u=left/width;u*width<left+w;u++) {
                    int dx=SDL_min((u+1)*width,left+w)-SDL_max(u*width,left);
                    unsigned weight=dx*dy,p=pixels[v*w+u];
                    red+=weight*((p>>16)&255); green+=weight*((p>>8)&255); blue+=weight*(p&255);
                }
            }
            int index=(y-height/2)*stride+x-width/2;
            unsigned area=w*h;
            if (red!=area*((bg>>16)&255) || green!=area*((bg>>8)&255) || blue!=area*(bg&255))
                center[index]=0xff000000u|(red/area<<16)|(green/area<<8)|(blue/area);
        }
    }
    free(pixels);
}
static void nc_draw_keys(int light) {
    int r=pad.r, stride=ui.canvas->pitch/4;
    for (int i=0;i<pad.n;++i) {
        const NcFace *b=&pad.face[i];
        if (b->x-r<0 || b->x+r>=ui.px || b->y-r<0 || b->y+r>=ui.py) continue;
        NcInk ink=nc_face_ink(b->role,light);
        unsigned bg=nc_pixel(ink.bg);
        /* A one-pixel antialiased rim, clipped to the hit circle. */
        for (int y=-r;y<=r;++y) {
            unsigned *p=(unsigned *)ui.canvas->pixels+(b->y+y)*stride+b->x;
            for (int x=-r;x<=r;++x) {
                int d=r*r-x*x-y*y;
                if (d<0) continue;
                if (d>=r || (b->row==6 && !y && ((b->col==5 && x==r) || (b->col==6 && x==-r)))) p[x]=bg;
                else {
                    unsigned a=128+127*d/r, z=256-a, prev=p[x];
                    p[x]=0xff000000u|((((bg&0xff00ff)*a+(prev&0xff00ff)*z)>>8)&0xff00ff)|
                         ((((bg&0xff00)*a+(prev&0xff00)*z)>>8)&0xff00);
                }
            }
        }
        nc_face_label(b,r,bg,nc_pixel(ink.fg));
    }
}
#endif
