#ifndef NC_ITEM_FACES_H
#define NC_ITEM_FACES_H
/* A smaller label uses the same platform picker and monochrome rasterizer.
   Request the actual pixel size, never stretch or resample a glyph. */
typedef struct { void *font; int cw,ch,attempted; } NcSmallFace;
static NcSmallFace nc_small_faces[129];
static NcSmallFace nc_detail; /* borrows the cached face for this grid */
static void nc_close_small_faces(void) {
    for (size_t i=0;i<SDL_arraysize(nc_small_faces);i++)
        if (nc_small_faces[i].font) nc_font_close(nc_small_faces[i].font);
    memset(nc_small_faces,0,sizeof nc_small_faces);
    memset(&nc_detail,0,sizeof nc_detail);
}
static void *nc_small_face(int pixels,int *cw,int *ch) {
    if (pixels<4 || pixels>256) return NULL;
    NcSmallFace *f=nc_small_faces+(pixels+1)/2;
    if (!f->attempted) {
        f->attempted=1;
        f->font=nc_font_open("monospace",pixels,&f->cw,&f->ch);
    }
    *cw=f->cw; *ch=f->ch;
    return f->font;
}
/* A centred one-line title leaves half a row free below it. */
static const NcSmallFace *nc_detail_face(void) {
    if (!nc_detail.attempted) {
        int px=nc_gui_pixels(ui.details?ui.details:ui.initial/2);
        nc_detail=(NcSmallFace){ui.font,ui.cw,ui.ch,1};
        for (px=SDL_min(px,ui.ch/2)&~1;px>=4;px-=2) {
            int w,h;
            void *font=nc_small_face(px,&w,&h);
            if (font && w>0 && h>0 && h<=ui.ch/2) {
                nc_detail=(NcSmallFace){font,w,h,1};
                break;
            }
        }
    }
    return &nc_detail;
}

/* The three button slots share the same pitch. Round up to whole grid
   cells for hit testing, then centre a true pixel square inside the slot. */
int nc_item_cells(int width) {
    int cells=(2*ui.ch+ui.cw-1)/ui.cw;
    return SDL_max(2,SDL_min(cells,(width-5)/3));
}

typedef struct {
    const char *line[2];
    int len[2],width;
    NcSmallFace face;
} NcFacts;

/* The card stores an ASCII byte count and timestamp separated by two
   spaces. When necessary, stack those two fields at the right edge.
   A single centred name leaves half a row below it. */
static NcFacts nc_facts(const char *s,int width,int lines) {
    NcFacts m={0};
    if (!s || !*s || width<=0) return m;
    m.face=*nc_detail_face();
    m.line[1]=s;
    int n=(int)strlen(s);
    int maxWidth=width*ui.cw;
    const char *split=strstr(s,"  ");
    /* Keep the size before the date on a single baseline when that
       still leaves at least six letters and a gap on the second row. */
    if (lines==2 && split && n*m.face.cw>maxWidth-7*ui.cw) {
        m.line[0]=s;
        m.len[0]=(int)(split-s);
        m.line[1]=split+2;
        n-=m.len[0]+2;
    }
    m.len[1]=n;
    int longest=SDL_max(n,m.len[0]);
    if (lines==2) maxWidth=SDL_max(ui.cw,maxWidth-3*ui.cw);
    for (int size=(m.face.ch-1)&~1;size>=4 && longest*m.face.cw>maxWidth;size-=2) {
        int w,h;
        void *font=nc_small_face(size,&w,&h);
        if (font && w>0 && h>0 && h<=ui.ch/2 && w<m.face.cw)
            m.face=(NcSmallFace){font,w,h,1};
    }
    if (!m.face.font || m.face.ch>ui.ch/2 || m.face.cw<=0) return (NcFacts){0};
    m.width=SDL_min(longest*m.face.cw,maxWidth);
    return m;
}
int nc_item_tail(int width,const char *info) {
    NcFacts m=nc_facts(info,width,2);
    if (!m.width) return width;
    return SDL_max(1,width-(m.width+ui.cw-1)/ui.cw-1);
}

static int nc_box_visible(const NcFrame *f,const NcCell *row,unsigned id,int n) {
    for (int i=0;i<n;i++)
        if (row[i].itemBox!=id || row[f->cols+i].itemBox!=id ||
            row[i].pill || row[f->cols+i].pill) return 0;
    return 1;
}

/* Both number and file facts are left-to-right ASCII. The caller places
   the measured run at the centre or at the bottom right of its box. */
static void nc_item_run(const NcSmallFace *font,const char *s,int n,int x,int y,unsigned ink) {
    if (!n || !nc_visible(x,y,n*font->cw,font->ch)) return;
    int stride=ui.canvas->pitch/4;
    unsigned *dst=(unsigned *)ui.canvas->pixels+y*stride+x;
    for (int j=0;j<n;j++,dst+=font->cw)
        nc_font_draw(font->font,s+j,1,dst,stride,font->cw,font->ch,ink);
}

/* A two-digit ordinal should stay legible beside the title. Keep the
   same size as the list grows until the digits need a smaller face. */
static void nc_item_number_label(int value,int x,int cy,int width,unsigned fg) {
    char number[24];
    int n=snprintf(number,sizeof number,"%d",value);
    for (int size=(ui.ch*3/4)&~1;size>=4;size-=2) {
        NcSmallFace face={0};
        face.font=nc_small_face(size,&face.cw,&face.ch);
        int length=n*face.cw;
        if (face.font && face.cw>0 && length<=width && face.ch>0 && face.ch<=ui.ch) {
            nc_item_run(&face,number,n,x+(width-length)/2,cy-face.ch/2,fg);
            return;
        }
    }
}

static void nc_draw_items(const NcFrame *f,int modal) {
    for (unsigned id=1;id<=f->itemCount;id++) {
        const NcItemBox *b=f->items+id-1;
        int col=b->pos%f->cols,row=b->pos/f->cols,w=b->w;
        const NcPaneRect *d=&f->dialog;
        int inside=d->w && col>=d->x && row>=d->y && col+w<=d->x+d->w && row+2<=d->y+d->h;
        int x=col*ui.cw,y=row*ui.ch,h=2*ui.ch,cy=y+ui.ch;
        if (inside!=modal || x+w*ui.cw>ui.px || y+h>ui.py || !nc_visible(x,y,w*ui.cw,h)) continue;
        const NcCell *cells=f->cells+b->pos;
        int s=b->side,pitch=s*ui.cw,side=SDL_min(pitch,h);
        int start=2*s,end=w-s,right=x+end*ui.cw;
        if (nc_box_visible(f,cells,id,s)) {
            unsigned fg=nc_pixel(nc_window_ink(f,b->pos).fg);
            nc_draw_item_icon(cells->appIcon,x+(pitch-side)/2,cy-side/2,side,fg);
        }
        if (nc_box_visible(f,cells+s,id,s)) {
            unsigned fg=nc_pixel(nc_window_ink(f,b->pos+s).fg);
            nc_item_number_label(b->number,x+pitch,cy,pitch,fg);
        }
        for (int line=0;line<b->lines;line++) {
            int dy=y+(b->lines==1?ui.ch/2:line*ui.ch);
            for (int j=start;j<end;j++) {
                int i=b->pos+line*f->cols+j;
                const NcCell *p=f->cells+i;
                if (!p->len || !p->width || p->itemBox!=id || p->pill || j+p->width>end) continue;
                if (b->lines==1 && !nc_box_visible(f,cells+j,id,p->width)) continue;
                nc_draw(x+j*ui.cw,dy,p->width*ui.cw,f->text+p->off,p->len,
                        nc_pixel(nc_window_ink(f,i).fg));
            }
        }
        NcFacts m=nc_facts(b->info,end-start,b->lines);
        int count=(m.width+ui.cw-1)/ui.cw;
        if (count && nc_box_visible(f,cells+end-count,id,count)) {
            NcInk ink=nc_window_ink(f,b->pos+end-1);
            unsigned fg=nc_pixel(ink.bg==NC_BLUE?NC_GRAY:ink.fg);
            for (int i=0;i<2;i++) {
                int n=SDL_min(m.len[i],m.width/m.face.cw);
                nc_item_run(&m.face,m.line[i],n,right-n*m.face.cw,y+h-(2-i)*m.face.ch,fg);
            }
        }
        if (nc_box_visible(f,cells+end,id,s)) {
            int dot=SDL_max(1,side/14),mid=right+pitch/2;
            unsigned fg=nc_pixel(nc_window_ink(f,b->pos+end).fg);
            for (int j=-1;j<=1;j++) nc_fill(mid+j*2*dot-dot/2,cy-dot/2,dot,dot,fg);
        }
    }
}
#endif
