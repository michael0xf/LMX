#ifndef NC_KEY_FACES_H
#define NC_KEY_FACES_H
/* A dialog overwriting any cell of the button also removes its hit area. */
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
/* Compositing and input share pixel geometry. The character grid only
   supplies the bounding box of the pane. */
typedef struct {
    int row,col,x,y,role;
    char label[16];
} NcFace;
static struct {
    int x,y,w,h,r,n,side_block,rows,shift;
    double gap_x,gap_y,group_gap;
    NcFace face[83];
} pad;

/* Register the band on every frame, including cached key layouts. */
int nc_keyboard_begin(int page,int *x,int *y,int *w,int *h,int slot_y) {
    static int view[4];
    pad.n=0;
    int left=*x,top=*y,width=*w,height=*h;
    if (slot_y>*y && slot_y<*y+*h) {
        /* The calculator already placed its own band above this slot. */
        top=slot_y;
        height=*y+*h-slot_y;
    } else {
        int stacked=*h>=6 && (*w*ui.cw*7<=*h*ui.ch*13 || *w<24);
        if (!stacked && (*w<24 || *h<3)) return 0;
        int first=nc_panel_split(page,1,*x,*y,*w,*h,stacked,stacked?3:12,stacked?2:10,0);
        if (!first) return 0;
        if (stacked) {
            height=*h-first-1;
            top+=first+1;
            *h=first;
        } else {
            width=*w-first-1;
            left+=first+1;
            *w=first;
        }
    }
    pad.x=left*ui.cw; pad.w=SDL_min(width*ui.cw,SDL_max(1,ui.view.width-2*ui.cw));
    pad.y=top*ui.ch; pad.h=height*ui.ch;
    int request[]={pad.x,pad.y,pad.w,pad.h};
    if (!memcmp(view,request,sizeof view)) return 1;
    /* Allow one gap per eleven pixels of key diameter. The staggered
       side block needs 3.5 columns. Include the gap between blocks
       when checking whether it fits at the original key size. */
    int diameter=SDL_min(pad.w*11/(13*12),pad.h*22/(7*22+23));
    diameter=SDL_min(diameter,513);
    if (diameter<3) return 0;
    if (!(diameter&1)) --diameter;
    /* 16.5 diameters and 17.5 gaps, counted in half units. */
    int wide_diameter=pad.w*22/(33*11+35);
    pad.side_block=wide_diameter>=diameter;
    if (pad.side_block) {
        diameter=SDL_min(wide_diameter,pad.h*22/(6*22+21));
        diameter=SDL_min(diameter,513);
        if (!(diameter&1)) --diameter;
    }
    pad.r=diameter/2;
    double columns=pad.side_block?16.5:13;
    pad.rows=7-pad.side_block;
    pad.gap_x=(pad.w-columns*diameter)/(columns+pad.side_block);
    const int expanded=4-pad.side_block;
    int gaps=pad.rows+1, free_y=pad.h-pad.rows*diameter;
    /* Count each gap once and each expanded gap once more. Round the
       wide layout only at the final key centres, never between rows. */
    if (pad.side_block) {
        pad.gap_y=free_y/(double)(gaps+expanded);
        pad.group_gap=2*pad.gap_y;
    } else {
        /* Retain the compact layout's equal whole-pixel group gaps. */
        int unit=free_y/(gaps+expanded);
        int spare=free_y%(gaps+expanded);
        pad.group_gap=2*unit+spare/expanded;
        pad.gap_y=unit+(spare%expanded)/(double)(gaps-expanded);
    }
    pad.shift=nc_key_stagger(diameter,pad.gap_x,pad.gap_y);
    memcpy(view,request,sizeof view);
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
        if (col==1) return pad.side_block?1:1.5; /* Reconnect */
        if (col>=9) return col+2; /* Backspace, Delete */
        /* AI, layouts and AltGr form
           one uninterrupted group even without a local layout. */
        int missing=!*nc_key_title(2);
        return col+1-0.5*pad.side_block+0.5*missing-(col>=6?missing:0);
    }
    if (row==1) return col; /* F1 through Fγ and the compact Caps Lock */
    if (row==6) {
        /* Keep the arrow pairs together on either side of Space. */
        return 0.5+1.5*col-0.5*((col>=3)+(col>=7));
    }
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
        /* F3 at the top right, alternate rows half a step left.
           The fifth row has only Caps Lock, between Fβ and Fγ. */
        int line=col/3;
        slot=col==12 ? 14.5 : 13.5+col%3-0.5*(line&1);
        y=nc_row_top(0)+line*(d+pad.gap_y);
    } else {
        int line=row-(pad.side_block && row>1);
        slot=nc_main_slot(row,col);
        y=nc_row_top(line);
    }
    double x=slot*d+(slot+0.5+side)*pad.gap_x;
    b->x=pad.x+pad.r+(int)(x+0.5);
    /* Empty calculator commands keep their physical slots. Only the
       optional language key and the side block change the column order. */
    int column=side?col%3:col-(row==0 && col>5 && !*nc_key_title(2));
    b->y=pad.y+pad.r+(int)(y+0.5)+nc_key_offset(column,pad.shift);
    snprintf(b->label,sizeof b->label,"%s",label);
}
static int nc_key_hit(float x,float y) {
    if (!ui.keyboard || !ui.frame || !ui.frame->keypad || !pad.n) return 0;
    int px=(int)(x), py=(int)(y);
    if (px<pad.x || px>=pad.x+pad.w || py<pad.y || py>=pad.y+pad.h) return 0;
    for (int i=0;i<pad.n;++i) {
        const NcFace *b=&pad.face[i];
        int dx=px-b->x, dy=py-b->y;
        if (dx>=-pad.r && dx<=pad.r && dy>=-pad.r && dy<=pad.r &&
            dx*dx+dy*dy<=pad.r*pad.r) return 1600+16*b->row+b->col;
    }
    return -1; /* Inside pane but outside every key. Consume without input. */
}
/* Draw long labels at their final pixel size. Cache by caption length
   and key radius so a repaint never needs to resample a bitmap. */
typedef struct { void *font; int r,cw,ch; } NcLabelFont;
static NcLabelFont labels[sizeof pad.face[0].label];
static void nc_close_labels(void) {
    for (int i=0;i<(int)SDL_arraysize(labels);i++)
        if (labels[i].font) nc_font_close(labels[i].font);
    memset(labels,0,sizeof labels);
}
static void nc_face_label(const NcFace *b,int r,unsigned fg) {
    int columns=0,bytes=(int)strlen(b->label);
    for (int i=0;i<bytes;++i) if ((b->label[i]&192)!=128) ++columns;
    if (!columns || columns>=(int)SDL_arraysize(labels)) return;
    if (columns==1 && ui.ch<=2*r+1) {
        /* A fallback face may need more than one monospace cell. */
        int w=SDL_min(2*ui.cw,2*r);
        nc_draw(b->x-w/2,b->y-ui.ch/2,w,b->label,bytes,fg);
        return;
    }
    void *face=ui.font;
    int cw=ui.cw,ch=ui.ch;
    int maxw=8*r/5,maxh=6*r/5; /* rectangle inscribed in the key */
    /* Keep short labels at text size when their cell box
       fits the key. Longer labels still need a smaller native face. */
    if (cw*columns<=2*r && ch<=2*r+1) {
        maxw=2*r;
        maxh=2*r+1;
    }
    if (cw*columns>maxw || ch>maxh) {
        NcLabelFont *f=&labels[columns];
        if (f->r!=r) {
            if (f->font) nc_font_close(f->font);
            f->r=r;
            f->font=NULL;
            int px=SDL_min(maxh,maxw*ch/(cw*columns));
            for (px=(px+1)&~1;px>=4;px-=2) {
                void *small=nc_font_open("monospace",px,&f->cw,&f->ch);
                if (!small) continue;
                if (f->cw*columns<=maxw && f->ch<=maxh) { f->font=small; break; }
                nc_font_close(small);
            }
        }
        if (!f->font) return;
        face=f->font; cw=f->cw; ch=f->ch;
    }
    int stride=ui.canvas->pitch/4;
    unsigned *dst=(unsigned *)ui.canvas->pixels+(b->y-ch/2)*stride+b->x-cw*columns/2;
    for (int i=0;i<bytes;) {
        int n=nc_utf8(b->label+i);
        if (!n) break;
        nc_font_draw(face,b->label+i,n,dst,stride,cw,ch,fg);
        i+=n;
        dst+=cw;
    }
}
static void nc_draw_keys(int light) {
    int r=pad.r, stride=ui.canvas->pitch/4;
    if (!nc_visible(pad.x,pad.y,pad.w,pad.h)) return;
    nc_fill(pad.x,pad.y,pad.w,pad.h,nc_pixel(nc_ink(40,light).bg));
    for (int i=0;i<pad.n;++i) {
        const NcFace *b=&pad.face[i];
        if (b->x-r<pad.x || b->x+r>=pad.x+pad.w || b->y-r<pad.y || b->y+r>=pad.y+pad.h ||
            b->x-r<0 || b->x+r>=ui.px || b->y-r<0 || b->y+r>=ui.py) continue;
        if (!nc_visible(b->x-r,b->y-r,2*r+1,2*r+1)) continue;
        NcInk ink=nc_button_ink(b->role,light);
        unsigned bg=nc_pixel(ink.bg);
        /* Exactly the same disk as the hit test, including the outer pixels. */
        for (int y=-r;y<=r;++y) {
            int py=b->y+y;
            if (ui.clip_on && (py<ui.clip.y || py>=ui.clip.y+ui.clip.h)) continue;
            unsigned *p=(unsigned *)ui.canvas->pixels+py*stride+b->x;
            for (int x=-r;x<=r;++x) {
                int px=b->x+x;
                if (ui.clip_on && (px<ui.clip.x || px>=ui.clip.x+ui.clip.w)) continue;
                if (x*x+y*y<=r*r) p[x]=bg;
            }
        }
        nc_face_label(b,r,nc_pixel(ink.fg));
    }
}
#endif
