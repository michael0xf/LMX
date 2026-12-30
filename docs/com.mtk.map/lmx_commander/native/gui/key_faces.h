#ifndef NC_KEY_FACES_H
#define NC_KEY_FACES_H
/* Draw an actual keyboard even on devices whose fonts lack U+2328.
   A dialog overwriting any cell of the button also removes its hit area. */
static int nc_launcher_at(const NcFrame *f,int col,int row) {
    if (!f || f->failed || col<0 || col>=f->cols || row<0 || row>=f->rows) return 0;
    const NcCell *line=f->cells+row*f->cols;
    if (line[col].role!=NC_KEY_BUTTON) return 0;
    int left=col;
    while (left && !line[left].start && col-left<NC_KEY_BUTTON_WIDTH) --left;
    if (!line[left].start || col-left>=NC_KEY_BUTTON_WIDTH || left+NC_KEY_BUTTON_WIDTH>f->cols) return 0;
    for (int j=0;j<NC_KEY_BUTTON_WIDTH;j++)
        if (line[left+j].role!=NC_KEY_BUTTON || (j && line[left+j].start)) return 0;
    return 1;
}
static void nc_draw_launcher(int x,int y,int h) {
    int w=NC_KEY_BUTTON_WIDTH*ui.cw;
    unsigned ink=0xff09224d,face=0xffffdb74;
    nc_fill(x,y,w,h,ink);
    int cut=SDL_max(1,h/6);
    for (int j=0;j<h;j++) {
        int inset=SDL_max(0,cut-SDL_min(j,h-1-j));
        nc_fill(x+inset,y+j,w-2*inset,1,face);
    }
    int pitch=SDL_max(1,SDL_min((w-4)/7,h/4));
    int size=SDL_max(1,pitch*2/3);
    int l=x+(w-6*pitch-size)/2, t=y+(h-2*pitch-size)/2;
    for (int row=0;row<2;row++)
        for (int k=0;k<7-row;k++)
            nc_fill(l+k*pitch+row*(pitch/2),t+row*pitch,size,size,ink);
    nc_fill(l,t+2*pitch,size,size,ink);
    nc_fill(l+pitch,t+2*pitch,4*pitch+size,size,ink);
    nc_fill(l+6*pitch,t+2*pitch,size,size,ink);
}
/* Compositing and input share pixel geometry. The character grid only
   supplies the bounding box of the pane. */
typedef struct {
    int row,col,x,y,role;
    char label[16];
} NcFace;
static struct {
    int x,y,w,h,r,n,side_block,rows;
    double gap_x,gap_y,group_gap;
    double function_top,function_step;
    NcFace face[81];
} pad;

/* Split the owner's original rectangle just once. Keep a whole number
   of text cells on the content side and centre the keys in exactly
   half the pixels. An odd spare half-cell stays at the inner seam. */
int nc_keyboard_begin(int *x,int *y,int *w,int *h,int flipped) {
    pad.n=0;
    pad.x=*x*ui.cw; pad.w=*w*ui.cw;
    pad.y=*y*ui.ch; pad.h=*h*ui.ch;
    /* Fit the 13 by 7 key grid below the content, or beside it for a
       wide, short pane. Do not move the outer draggable divider. */
    if (*h>=6 && (pad.w*7<=pad.h*13 || *w<24)) {
        pad.h/=2;
        if (flipped) *y+=*h-*h/2;
        else pad.y+=*h*ui.ch-pad.h;
        *h/=2;
    } else if (*w>=24 && *h>=3) {
        pad.w/=2;
        if (flipped) *x+=*w-*w/2;
        else pad.x+=*w*ui.cw-pad.w;
        *w/=2;
    } else return 0;
    /* Allow one gap per eleven pixels of key diameter. Try the extra
       three columns at the original key size, then grow into the row
       they free up. Keep sizing independent of gap distribution. */
    int diameter=SDL_min(pad.w*11/(13*12),pad.h*22/(7*22+23));
    diameter=SDL_min(diameter,513);
    if (diameter<3) return 0;
    if (!(diameter&1)) --diameter;
    pad.side_block=pad.w*11>=diameter*(16*11+17);
    if (pad.side_block) {
        diameter=SDL_min(pad.w*11/(16*11+17),pad.h*22/(6*22+21));
        diameter=SDL_min(diameter,513);
        if (!(diameter&1)) --diameter;
    }
    pad.r=diameter/2;
    int columns=pad.side_block?16:13;
    pad.rows=7-pad.side_block;
    pad.gap_x=(pad.w-columns*diameter)/(double)(columns+pad.side_block);
    const int expanded=4-pad.side_block;
    int gaps=pad.rows+1, free_y=pad.h-pad.rows*diameter;
    /* Count each gap once and each expanded gap once more. Round the
       wide layout only at the final key centres, never between rows. */
    if (pad.side_block) {
        pad.gap_y=free_y/(double)(gaps+expanded);
        pad.group_gap=2*pad.gap_y;

        /* Keep F1 through Caps Lock on the original five-row span.
           Its four large steps and two letter steps are independent
           of the spacing between the number and letter rows now. */
        const double ratio=59.0/(143.0/3);
        int margin=(free_y+5)/11;
        double step=(pad.h-margin)/(2+4*ratio);
        int gap=(int)(ratio*step+0.5)-diameter;
        gap=SDL_min(gap,(free_y-margin)/4);
        double half_gap=(free_y-margin-4*gap)/4.0;
        pad.function_top=margin+gap-half_gap;
        pad.function_step=4.0*(diameter+gap)/3;
    } else {
        /* Retain the compact layout's equal whole-pixel group gaps. */
        int unit=free_y/(gaps+expanded);
        int spare=free_y%(gaps+expanded);
        pad.group_gap=2*unit+spare/expanded;
        pad.gap_y=unit+(spare%expanded)/(double)(gaps-expanded);
    }
    return 1;
}

static double nc_row_top(int line) {
    /* Separate the function row only when it sits above the numbers. */
    int expanded=(line>=1)+(!pad.side_block && line>=2)+(line==pad.rows-1);
    int single=1+line-expanded;
    return line*(2*pad.r+1)+single*pad.gap_y+expanded*pad.group_gap;
}

static double nc_main_slot(int row,int col) {
    if (row==0) {
        if (col==0) return 0; /* Esc lines up with Tab in both layouts. */
        /* Align compact Delete with Caps Lock at the right edge. */
        int extra=(*nc_key_title(2)!=0)+(*nc_key_title(3)!=0);
        double start=pad.side_block?0:(extra?0.5:1);
        if (col<3) return start+col;
        if (col==9) return pad.side_block && !extra?11:12;
        return start+col+1+(col==8)-(col>=7?2-extra:0);
    }
    if (row==1) return col+(col>=9); /* F1 at the left edge, one empty slot before F10. */
    if (row==6) {
        /* Keep the arrow pairs together on either side of Space. */
        return 0.5+1.5*col-0.5*((col>=3)+(col>=7));
    }
    /* Numbers and letters retain their stagger in both layouts. */
    return col+((row&1)?0:0.5);
}

void nc_keycap(int row,int col,int role,const char *label) {
    if (pad.n>=(int)SDL_arraysize(pad.face) || pad.r<1 || !label || !*label) return;
    NcFace *b=&pad.face[pad.n++];
    b->row=row; b->col=col; b->role=role;
    /* Preserve logical key IDs. Only the visible layout changes. */
    int d=2*pad.r+1;
    int side=pad.side_block && row==1;
    double slot,y;
    if (side) {
        slot=13+col%3;
        y=pad.function_top+(col/3)*pad.function_step;
    } else {
        int line=row-(pad.side_block && row>1);
        slot=nc_main_slot(row,col);
        y=nc_row_top(line);
    }
    double x=slot*d+(slot+0.5+side)*pad.gap_x;
    b->x=pad.x+pad.r+(int)(x+0.5);
    b->y=pad.y+pad.r+(int)(y+0.5);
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
    if (role==6) return (NcInk){0xe7eaff,0x364d86};
    return light ? (NcInk){0x122c56,0xc4e0fa} : (NcInk){0xe8f6ff,0x1e467d};
}
/* Shrinking the font renderer's destination makes narrow vertical strokes
   disappear. For longer labels, rasterize at the normal cell size first
   and average the covered pixels when fitting them into the disk. */
static void nc_face_label(const NcFace *b,int r,unsigned bg,unsigned fg) {
    /* A Japanese font can map U+005C to a yen sign. Keep a literal
       backslash recognizable without changing the input code or U+00A5. */
    if (!strcmp(b->label,"\\") && r>=4) {
        int half=SDL_max(2,SDL_min(r*2/3,ui.ch*2/5));
        int stroke=SDL_max(1,half/4);
        for (int y=-half;y<=half;y++)
            nc_fill(b->x+y/2-stroke/2,b->y+y,stroke,1,fg);
        return;
    }
    /* U+232B is often supplied by a wide fallback glyph and gets clipped
       in a single cell. Paint the conventional Backspace icon instead. */
    if (!strcmp(b->label,"⌫") && r>=4) {
        int half=SDL_max(2,r/2), tip=b->x-half, right=b->x+half;
        int left=tip+half/2, top=b->y-half/2, bottom=b->y+half/2;
        int stroke=SDL_max(1,r/12), rise=bottom-top;
        nc_fill(left,top,right-left+1,stroke,fg);
        nc_fill(left,bottom-stroke+1,right-left+1,stroke,fg);
        nc_fill(right-stroke+1,top,stroke,rise+1,fg);
        for (int y=top;y<=bottom;y++) {
            int dx=abs(y-b->y)*(left-tip)/SDL_max(1,b->y-top);
            nc_fill(tip+dx,y,stroke,1,fg);
        }
        int center=(left+right)/2, arm=SDL_max(1,half/3);
        for (int i=-arm;i<=arm;i++) {
            nc_fill(center+i,b->y+i,stroke,stroke,fg);
            nc_fill(center+i,b->y-i,stroke,stroke,fg);
        }
        return;
    }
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
        if (b->x-r<pad.x || b->x+r>=pad.x+pad.w || b->y-r<pad.y || b->y+r>=pad.y+pad.h ||
            b->x-r<0 || b->x+r>=ui.px || b->y-r<0 || b->y+r>=ui.py) continue;
        NcInk ink=nc_face_ink(b->role,light);
        unsigned bg=nc_pixel(ink.bg);
        /* A one-pixel antialiased rim, clipped to the hit circle. */
        for (int y=-r;y<=r;++y) {
            unsigned *p=(unsigned *)ui.canvas->pixels+(b->y+y)*stride+b->x;
            for (int x=-r;x<=r;++x) {
                int d=r*r-x*x-y*y;
                if (d<0) continue;
                if (d>=r || (b->row==6 && !y && ((b->col==4 && x==r) || (b->col==5 && x==-r)))) p[x]=bg;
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
