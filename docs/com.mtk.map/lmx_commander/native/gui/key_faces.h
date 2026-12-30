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
    int x,y,w,h,r,n,side_block,rows;
    double gap_x,gap_y,group_gap;
    double function_top,function_step;
    NcFace face[81];
} pad;

/* Split the owner's original rectangle just once. Keep a whole number
   of text cells on the content side and centre the keys in exactly
   half the pixels. An odd spare half-cell stays at the inner seam. */
int nc_keyboard_begin(int *x,int *y,int *w,int *h,int flipped,int slot_y) {
    /* Editing and changing alphabets only replace the labels. */
    static int view[9], content[4];
    int request[]={*x,*y,*w,*h,flipped,slot_y,ui.cw,ui.ch,1};
    pad.n=0;
    if (!memcmp(view,request,sizeof view)) {
        *x=content[0]; *y=content[1]; *w=content[2]; *h=content[3];
        return 1;
    }
    view[8]=0;
    pad.x=*x*ui.cw; pad.w=*w*ui.cw;
    pad.y=*y*ui.ch; pad.h=*h*ui.ch;
    /* Fit the 13 by 7 key grid below the content, or beside it for a
       wide, short pane. Do not move the outer divider. */
    if (slot_y>*y && slot_y<*y+*h) {
        /* Replace an application's keypad without splitting its editor again. */
        pad.y=slot_y*ui.ch;
        pad.h=(*y+*h-slot_y)*ui.ch;
    } else if (*h>=6 && (pad.w*7<=pad.h*13 || *w<24)) {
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
    memcpy(view,request,sizeof view);
    content[0]=*x; content[1]=*y; content[2]=*w; content[3]=*h;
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
    if (!light) {
        if (role==1) return (NcInk){NC_BLACK,NC_CYAN};
        if (role==4) return (NcInk){NC_BLACK,NC_YELLOW};
        if (role==6) return (NcInk){NC_BLACK,NC_GRAY};
        return (NcInk){NC_WHITE,NC_BRIGHT_BLUE};
    }
    if (role==1) return (NcInk){0xc9f8ff,0x125170};
    if (role==4) return (NcInk){0x042039,0x6ce5d2};
    if (role==6) return (NcInk){0xe7eaff,0x364d86};
    return (NcInk){0x122c56,0xc4e0fa};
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
    nc_fill(pad.x,pad.y,pad.w,pad.h,nc_pixel(nc_ink(40,light).bg));
    for (int i=0;i<pad.n;++i) {
        const NcFace *b=&pad.face[i];
        if (b->x-r<pad.x || b->x+r>=pad.x+pad.w || b->y-r<pad.y || b->y+r>=pad.y+pad.h ||
            b->x-r<0 || b->x+r>=ui.px || b->y-r<0 || b->y+r>=ui.py) continue;
        NcInk ink=nc_face_ink(b->role,light);
        unsigned bg=nc_pixel(ink.bg);
        /* Exactly the same disk as the hit test, including the outer pixels. */
        for (int y=-r;y<=r;++y) {
            unsigned *p=(unsigned *)ui.canvas->pixels+(b->y+y)*stride+b->x;
            for (int x=-r;x<=r;++x)
                if (x*x+y*y<=r*r) p[x]=bg;
        }
        nc_face_label(b,r,nc_pixel(ink.fg));
    }
}
#endif
