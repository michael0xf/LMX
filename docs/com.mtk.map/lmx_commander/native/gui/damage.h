#ifndef NC_GUI_DAMAGE_H
#define NC_GUI_DAMAGE_H

/* Keep the last painted frame and refresh only the pixels that changed.
   A keystroke usually dirties one command cell, the caret and maybe a
   Klava key. Full-screen software rasterisation is the slow path. */
enum { NC_DAMAGE_MAX=16 };

static SDL_Rect nc_damage[NC_DAMAGE_MAX];
static int nc_damage_n, nc_damage_all;

static struct {
    int valid,px,py,cw,ch,cols,rows,light;
    int x,y,select,anchor,extent,keyboard,hot,held,grip,focused,drag;
    int firstCol,lastCol,firstRow,lastRow,terminalSelection,panels,stacked,divider;
    int keypad,paneCount,imageX,imageY,imageWidth,imageHeight;
    unsigned dialogPills,pillCount,itemCount;
    NcPaneRect dialog,panes[2];
    NcScrollTrack scroll[3];
    NcCell *cells;
    NcItemBox *items;
    unsigned itemRoom;
    char *text;
    size_t cell_n,text_n,used;
    const unsigned *qr,*photo,*paint;
    int qr_x,qr_y,qr_w,qr_h,qr_cw,qr_ch;
    int photo_w,photo_h,photo_page,photo_dx,photo_dy,photo_actual;
    int brush_active,brush_x,brush_y,brush_cx,brush_cy,brush_panX,brush_panY;
    int brush_zoom,brush_index,brush_stamp,paint_w,paint_h;
    int plot_on,plot_stamp;
    SDL_Rect plot_dst;
    int pad_n,pad_x,pad_y,pad_w,pad_h,pad_r;
    NcFace pad_face[83];
    NcGrip tracks[NC_TRACKS];
    char *editing;
    int editStart,editLength;
} nc_seen;

static void nc_damage_reset(void) {
    nc_damage_n=0;
    nc_damage_all=0;
}

static void nc_damage_close(void) {
    free(nc_seen.cells);
    free(nc_seen.items);
    free(nc_seen.text);
    free(nc_seen.editing);
    memset(&nc_seen,0,sizeof nc_seen);
    nc_damage_reset();
}

static void nc_damage_unite(SDL_Rect *a,SDL_Rect b) {
    int x1=a->x+a->w, y1=a->y+a->h, x2=b.x+b.w, y2=b.y+b.h;
    if (b.x<a->x) a->x=b.x;
    if (b.y<a->y) a->y=b.y;
    a->w=(x1>x2?x1:x2)-a->x;
    a->h=(y1>y2?y1:y2)-a->y;
}

static int nc_damage_touch(SDL_Rect a,SDL_Rect b) {
    return a.x<=b.x+b.w+2 && b.x<=a.x+a.w+2 &&
           a.y<=b.y+b.h+2 && b.y<=a.y+a.h+2;
}

static void nc_damage_add(int x,int y,int w,int h) {
    SDL_Rect r;
    int i;
    if (nc_damage_all || w<=0 || h<=0 || ui.px<=0 || ui.py<=0) return;
    if (x<0) { w+=x; x=0; }
    if (y<0) { h+=y; y=0; }
    if (x>=ui.px || y>=ui.py) return;
    if (w>ui.px-x) w=ui.px-x;
    if (h>ui.py-y) h=ui.py-y;
    if (w<=0 || h<=0) return;
    r=(SDL_Rect){x,y,w,h};
    for (i=0;i<nc_damage_n;i++) {
        if (!nc_damage_touch(nc_damage[i],r)) continue;
        nc_damage_unite(&nc_damage[i],r);
        r=nc_damage[i];
        memmove(nc_damage+i,nc_damage+i+1,(size_t)(nc_damage_n-i-1)*sizeof *nc_damage);
        --nc_damage_n; --i;
    }
    if (nc_damage_n<NC_DAMAGE_MAX) nc_damage[nc_damage_n++]=r;
    else {
        for (i=0;i<nc_damage_n;i++) nc_damage_unite(&r,nc_damage[i]);
        nc_damage[0]=r; nc_damage_n=1;
    }
}

static void nc_damage_all_screen(void) {
    nc_damage_all=1;
    nc_damage_n=1;
    nc_damage[0]=(SDL_Rect){0,0,ui.px,ui.py};
}

static void nc_damage_cell(const NcFrame *f,int i) {
    const NcCell *p;
    int extra,w;
    if (!f || i<0 || i>=f->cols*f->rows) return;
    p=f->cells+i;
    if (p->pill && p->pill<=f->pillCount) {
        const NcPill *b=f->pills+p->pill-1;
        nc_damage_add(b->x*ui.cw,b->y*ui.ch,b->w*ui.cw,b->h*ui.ch);
        return;
    }
    if (!p->width && i%f->cols) { nc_damage_cell(f,i-1); return; }
    extra=nc_nav_extra(f,i);
    w=(p->width?p->width:1)*ui.cw;
    nc_damage_add((i%f->cols)*ui.cw,(i/f->cols)*ui.ch-extra,w,ui.ch+extra);
    if ((p->role==NC_NAV_TOP || p->role==NC_TRAIL_TOP) && i/f->cols+1<f->rows)
        nc_damage_add((i%f->cols)*ui.cw,(i/f->cols)*ui.ch,w,ui.ch*2);
}

static int nc_seen_contains(int i,int cols) {
    int x,y;
    if (!nc_seen.select || nc_seen.anchor<0) return 0;
    x=i%cols; y=i/cols;
    if (x<nc_seen.firstCol || x>=nc_seen.lastCol ||
        y<nc_seen.firstRow || y>=nc_seen.lastRow) return 0;
    if (!nc_seen.terminalSelection) return 1;
    if (!nc_seen.panels) return 1;
    if (nc_seen.stacked)
        return (nc_seen.anchor/cols<nc_seen.divider+2)==(i/cols<nc_seen.divider+2);
    return (nc_seen.anchor%cols<nc_seen.divider)==(i%cols<nc_seen.divider);
}

static int nc_cell_same(const NcFrame *f,int i) {
    const NcCell *a=f->cells+i,*b=nc_seen.cells+i;
    if (a->len!=b->len || a->width!=b->width || a->role!=b->role || a->start!=b->start ||
        a->attrs!=b->attrs || a->appIcon!=b->appIcon || a->pill!=b->pill ||
        a->itemBox!=b->itemBox || a->fg!=b->fg || a->bg!=b->bg || a->trail!=b->trail)
        return 0;
    if (!a->len) return 1;
    if ((size_t)a->off+a->len>f->used || (size_t)b->off+b->len>nc_seen.used) return 0;
    return !memcmp(f->text+a->off,nc_seen.text+b->off,a->len);
}

static int nc_pad_same(void) {
    int i;
    if (pad.n!=nc_seen.pad_n || pad.x!=nc_seen.pad_x || pad.y!=nc_seen.pad_y ||
        pad.w!=nc_seen.pad_w || pad.h!=nc_seen.pad_h || pad.r!=nc_seen.pad_r)
        return 0;
    for (i=0;i<pad.n;i++) {
        const NcFace *a=&pad.face[i],*b=&nc_seen.pad_face[i];
        if (a->row!=b->row || a->col!=b->col || a->x!=b->x || a->y!=b->y ||
            a->role!=b->role || strcmp(a->label,b->label))
            return 0;
    }
    return 1;
}

static void nc_damage_pad_diff(void) {
    int i,r=pad.r>nc_seen.pad_r?pad.r:nc_seen.pad_r;
    if (pad.x!=nc_seen.pad_x || pad.y!=nc_seen.pad_y ||
        pad.w!=nc_seen.pad_w || pad.h!=nc_seen.pad_h || pad.n!=nc_seen.pad_n) {
        nc_damage_add(nc_seen.pad_x,nc_seen.pad_y,nc_seen.pad_w,nc_seen.pad_h);
        nc_damage_add(pad.x,pad.y,pad.w,pad.h);
        return;
    }
    for (i=0;i<pad.n;i++) {
        const NcFace *a=&pad.face[i],*b=&nc_seen.pad_face[i];
        if (a->x==b->x && a->y==b->y && a->role==b->role && !strcmp(a->label,b->label))
            continue;
        nc_damage_add(b->x-r,b->y-r,2*r+1,2*r+1);
        nc_damage_add(a->x-r,a->y-r,2*r+1,2*r+1);
    }
}

static void nc_damage_collect(const NcFrame *f) {
    int i,n,plot_on;
    nc_damage_reset();
    if (!f || f->failed || !ui.canvas || ui.canvas_fresh || !nc_seen.valid ||
        f->cols!=nc_seen.cols || f->rows!=nc_seen.rows ||
        ui.px!=nc_seen.px || ui.py!=nc_seen.py ||
        ui.cw!=nc_seen.cw || ui.ch!=nc_seen.ch || f->light!=nc_seen.light) {
        nc_damage_all_screen();
        return;
    }
    n=f->cols*f->rows;
    if (!nc_seen.cells || !f->cells) { nc_damage_all_screen(); return; }
    /* The same cells can be drawn as text or centred menu items.
       Changing mode also changes the shortcut colours on the bottom bar. */
    if (ui.panels!=nc_seen.panels || ui.stacked!=nc_seen.stacked ||
        (ui.panels && ui.select!=nc_seen.select)) {
        int rows=1+(ui.stacked || nc_seen.stacked);
        nc_damage_add(0,0,ui.px,ui.ch);
        nc_damage_add(0,(f->rows-rows)*ui.ch,ui.px,rows*ui.ch);
    }
    for (i=0;i<n;i++) {
        int lo=ui.anchor<ui.extent?ui.anchor:ui.extent;
        int hi=ui.anchor>ui.extent?ui.anchor:ui.extent;
        int now=ui.select && i>=lo && i<=hi && nc_selection_contains(f,i);
        int was=nc_seen_contains(i,f->cols);
        if (!nc_cell_same(f,i) || now!=was) nc_damage_cell(f,i);
    }
    /* A number, picture or centred name straddles two rows. Damage both
       when its content, focus or visibility changes, including partial menus. */
    if (f->itemCount==nc_seen.itemCount) {
        for (unsigned j=0;j<f->itemCount;j++) {
            const NcItemBox *a=f->items+j,*b=nc_seen.items+j;
            int same=a->pos==b->pos && a->w==b->w && a->side==b->side &&
                a->lines==b->lines && a->number==b->number && ui.select==nc_seen.select &&
                !strcmp(a->info,b->info);
            for (int r=0;same && r<2;r++)
                for (int k=0;k<a->w;k++)
                    if (!nc_cell_same(f,a->pos+r*f->cols+k)) { same=0; break; }
            if (same) continue;
            nc_damage_add((a->pos%f->cols)*ui.cw,(a->pos/f->cols)*ui.ch,a->w*ui.cw,2*ui.ch);
            if (a->pos!=b->pos || a->w!=b->w)
                nc_damage_add((b->pos%f->cols)*ui.cw,(b->pos/f->cols)*ui.ch,b->w*ui.cw,2*ui.ch);
        }
    }
    if (f->x!=nc_seen.x || f->y!=nc_seen.y ||
        ui.editStart!=nc_seen.editStart || ui.editLength!=nc_seen.editLength ||
        ((ui.editing==NULL)!=(nc_seen.editing==NULL)) ||
        (ui.editing && nc_seen.editing && strcmp(ui.editing,nc_seen.editing))) {
        if (nc_seen.y>=0 && nc_seen.x>=0) nc_damage_cell(f,nc_seen.y*f->cols+nc_seen.x);
        if (f->y>=0 && f->x>=0) nc_damage_cell(f,f->y*f->cols+f->x);
        if (ui.editing || nc_seen.editing) {
            int row=f->y>=0?f->y:nc_seen.y;
            if (row>=0) nc_damage_add(0,row*ui.ch,ui.px,ui.ch);
        }
    }
    for (int j=0;j<3;j++) {
        const NcScrollTrack *a=f->scroll+j,*b=nc_seen.scroll+j;
        if (!memcmp(a,b,sizeof *a) && ui.select==nc_seen.select && !!f->dialog.w==!!nc_seen.dialog.w) continue;
        if (a->h) nc_damage_add(a->x*ui.cw,a->y*ui.ch,ui.cw,a->h*ui.ch);
        if (b->h) nc_damage_add(b->x*ui.cw,b->y*ui.ch,ui.cw,b->h*ui.ch);
    }
    if (f->dialog.x!=nc_seen.dialog.x || f->dialog.y!=nc_seen.dialog.y ||
        f->dialog.w!=nc_seen.dialog.w || f->dialog.h!=nc_seen.dialog.h) {
        nc_damage_add(nc_seen.dialog.x*ui.cw,nc_seen.dialog.y*ui.ch,
                      nc_seen.dialog.w*ui.cw,nc_seen.dialog.h*ui.ch);
        nc_damage_add(f->dialog.x*ui.cw,f->dialog.y*ui.ch,
                      f->dialog.w*ui.cw,f->dialog.h*ui.ch);
    }
    if (f->paneCount!=nc_seen.paneCount ||
        memcmp(f->panes,nc_seen.panes,sizeof nc_seen.panes) ||
        f->imageX!=nc_seen.imageX || f->imageY!=nc_seen.imageY ||
        f->imageWidth!=nc_seen.imageWidth || f->imageHeight!=nc_seen.imageHeight ||
        f->itemCount!=nc_seen.itemCount || f->pillCount!=nc_seen.pillCount ||
        f->dialogPills!=nc_seen.dialogPills) {
        if (f->itemCount!=nc_seen.itemCount || f->pillCount!=nc_seen.pillCount ||
            f->dialogPills!=nc_seen.dialogPills)
            nc_damage_all_screen();
        else {
            for (i=0;i<f->paneCount;i++)
                nc_damage_add(f->panes[i].x*ui.cw,f->panes[i].y*ui.ch,
                              f->panes[i].w*ui.cw,f->panes[i].h*ui.ch);
            for (i=0;i<nc_seen.paneCount;i++)
                nc_damage_add(nc_seen.panes[i].x*ui.cw,nc_seen.panes[i].y*ui.ch,
                              nc_seen.panes[i].w*ui.cw,nc_seen.panes[i].h*ui.ch);
            nc_damage_add(f->imageX*ui.cw,f->imageY*ui.ch,
                          f->imageWidth*ui.cw,f->imageHeight*ui.ch);
            nc_damage_add(nc_seen.imageX*ui.cw,nc_seen.imageY*ui.ch,
                          nc_seen.imageWidth*ui.cw,nc_seen.imageHeight*ui.ch);
        }
    }
    if (qrLayer.pixels!=nc_seen.qr || qrLayer.x!=nc_seen.qr_x || qrLayer.y!=nc_seen.qr_y ||
        qrLayer.w!=nc_seen.qr_w || qrLayer.h!=nc_seen.qr_h) {
        nc_damage_add(nc_seen.qr_x*ui.cw,nc_seen.qr_y*ui.ch,nc_seen.qr_w*ui.cw,nc_seen.qr_h*ui.ch);
        nc_damage_add(qrLayer.x*ui.cw,qrLayer.y*ui.ch,qrLayer.w*ui.cw,qrLayer.h*ui.ch);
    }
    if (photo.shown.pixels!=nc_seen.photo || photo.shown.w!=nc_seen.photo_w ||
        photo.shown.h!=nc_seen.photo_h || photo.shown.page!=nc_seen.photo_page ||
        photo.dx!=nc_seen.photo_dx || photo.dy!=nc_seen.photo_dy ||
        photo.actual!=nc_seen.photo_actual) {
        nc_damage_add(f->imageX*ui.cw,f->imageY*ui.ch,
                      f->imageWidth*ui.cw,f->imageHeight*ui.ch);
        nc_damage_add(nc_seen.imageX*ui.cw,nc_seen.imageY*ui.ch,
                      nc_seen.imageWidth*ui.cw,nc_seen.imageHeight*ui.ch);
    }
    if (brush.active!=nc_seen.brush_active || brush.x!=nc_seen.brush_x ||
        brush.y!=nc_seen.brush_y || brush.cx!=nc_seen.brush_cx || brush.cy!=nc_seen.brush_cy ||
        brush.panX!=nc_seen.brush_panX || brush.panY!=nc_seen.brush_panY ||
        brush.zoom!=nc_seen.brush_zoom || brush.index!=nc_seen.brush_index ||
        brush.stamp!=nc_seen.brush_stamp || brush.image.data!=nc_seen.paint) {
        nc_damage_add(f->imageX*ui.cw,f->imageY*ui.ch,
                      f->imageWidth*ui.cw,f->imageHeight*ui.ch);
    }
    plot_on=nc_plot && f->serial==nc_plot_serial;
    if (plot_on!=nc_seen.plot_on || nc_plot_stamp!=nc_seen.plot_stamp ||
        nc_plot_dst.x!=nc_seen.plot_dst.x || nc_plot_dst.y!=nc_seen.plot_dst.y ||
        nc_plot_dst.w!=nc_seen.plot_dst.w || nc_plot_dst.h!=nc_seen.plot_dst.h) {
        nc_damage_add(nc_seen.plot_dst.x,nc_seen.plot_dst.y,nc_seen.plot_dst.w,nc_seen.plot_dst.h);
        if (plot_on) nc_damage_add(nc_plot_dst.x,nc_plot_dst.y,nc_plot_dst.w,nc_plot_dst.h);
    }
    if ((f->keypad && ui.keyboard)!= (nc_seen.keypad && nc_seen.keyboard) ||
        ui.keyboard!=nc_seen.keyboard || f->keypad!=nc_seen.keypad || !nc_pad_same()) {
        if (f->keypad && ui.keyboard) nc_damage_pad_diff();
        else nc_damage_add(nc_seen.pad_x,nc_seen.pad_y,nc_seen.pad_w,nc_seen.pad_h);
        if (!(nc_seen.keypad && nc_seen.keyboard) && f->keypad && ui.keyboard)
            nc_damage_add(pad.x,pad.y,pad.w,pad.h);
    }
    if (ui.hot!=nc_seen.hot || ui.held!=nc_seen.held || ui.grip!=nc_seen.grip ||
        ui.focused!=nc_seen.focused || ui.drag!=nc_seen.drag ||
        memcmp(ui.tracks,nc_seen.tracks,sizeof ui.tracks)) {
        for (i=NC_OUTER;i<NC_TRACKS;i++) {
            if (ui.tracks[i].visible)
                nc_damage_add(ui.tracks[i].box.x,ui.tracks[i].box.y,
                              ui.tracks[i].box.w,ui.tracks[i].box.h);
            if (nc_seen.tracks[i].visible)
                nc_damage_add(nc_seen.tracks[i].box.x,nc_seen.tracks[i].box.y,
                              nc_seen.tracks[i].box.w,nc_seen.tracks[i].box.h);
        }
        /* Grip tips sit beside the handle and can cover nearby cells. */
        nc_damage_all_screen();
    }
    if (!nc_damage_n) return;
    {
        long long area=0;
        for (i=0;i<nc_damage_n;i++) area+=(long long)nc_damage[i].w*nc_damage[i].h;
        if (area*2>=(long long)ui.px*ui.py) nc_damage_all_screen();
    }
}

static int nc_damage_save(const NcFrame *f) {
    size_t cells,text;
    char *copy;
    if (!f || f->failed || !f->cells) { nc_seen.valid=0; return 0; }
    cells=(size_t)f->cols*f->rows;
    text=f->used?f->used:1;
    if (cells>nc_seen.cell_n) {
        NcCell *next=realloc(nc_seen.cells,cells*sizeof *next);
        if (!next) { nc_seen.valid=0; return 0; }
        nc_seen.cells=next; nc_seen.cell_n=cells;
    }
    if (text>nc_seen.text_n) {
        char *next=realloc(nc_seen.text,text);
        if (!next) { nc_seen.valid=0; return 0; }
        nc_seen.text=next; nc_seen.text_n=text;
    }
    memcpy(nc_seen.cells,f->cells,cells*sizeof *f->cells);
    if (f->used) memcpy(nc_seen.text,f->text,f->used);
    nc_seen.used=f->used;
    copy=ui.editing?strdup(ui.editing):NULL;
    if (ui.editing && !copy) { nc_seen.valid=0; return 0; }
    free(nc_seen.editing);
    nc_seen.editing=copy;
    nc_seen.editStart=ui.editStart; nc_seen.editLength=ui.editLength;
    nc_seen.px=ui.px; nc_seen.py=ui.py; nc_seen.cw=ui.cw; nc_seen.ch=ui.ch;
    nc_seen.cols=f->cols; nc_seen.rows=f->rows; nc_seen.light=f->light;
    nc_seen.x=f->x; nc_seen.y=f->y;
    nc_seen.select=ui.select; nc_seen.anchor=ui.anchor; nc_seen.extent=ui.extent;
    nc_seen.keyboard=ui.keyboard; nc_seen.hot=ui.hot; nc_seen.held=ui.held;
    nc_seen.grip=ui.grip; nc_seen.focused=ui.focused; nc_seen.drag=ui.drag;
    nc_seen.firstCol=ui.firstCol; nc_seen.lastCol=ui.lastCol;
    nc_seen.firstRow=ui.firstRow; nc_seen.lastRow=ui.lastRow;
    nc_seen.terminalSelection=ui.terminalSelection;
    nc_seen.panels=ui.panels; nc_seen.stacked=ui.stacked; nc_seen.divider=ui.divider;
    nc_seen.keypad=f->keypad; nc_seen.paneCount=f->paneCount;
    nc_seen.imageX=f->imageX; nc_seen.imageY=f->imageY;
    nc_seen.imageWidth=f->imageWidth; nc_seen.imageHeight=f->imageHeight;
    nc_seen.dialogPills=f->dialogPills; nc_seen.pillCount=f->pillCount;
    if (f->itemCount>nc_seen.itemRoom) {
        NcItemBox *next=realloc(nc_seen.items,f->itemRoom*sizeof *next);
        if (!next) { nc_seen.valid=0; return 0; }
        nc_seen.items=next; nc_seen.itemRoom=f->itemRoom;
    }
    if (f->itemCount)
        memcpy(nc_seen.items,f->items,f->itemCount*sizeof *f->items);
    nc_seen.itemCount=f->itemCount;
    nc_seen.dialog=f->dialog;
    memcpy(nc_seen.scroll,f->scroll,sizeof nc_seen.scroll);
    memcpy(nc_seen.panes,f->panes,sizeof nc_seen.panes);
    memcpy(nc_seen.tracks,ui.tracks,sizeof ui.tracks);
    nc_seen.qr=qrLayer.pixels; nc_seen.qr_x=qrLayer.x; nc_seen.qr_y=qrLayer.y;
    nc_seen.qr_w=qrLayer.w; nc_seen.qr_h=qrLayer.h;
    nc_seen.qr_cw=qrLayer.cw; nc_seen.qr_ch=qrLayer.ch;
    nc_seen.photo=photo.shown.pixels; nc_seen.photo_w=photo.shown.w;
    nc_seen.photo_h=photo.shown.h; nc_seen.photo_page=photo.shown.page;
    nc_seen.photo_dx=photo.dx; nc_seen.photo_dy=photo.dy; nc_seen.photo_actual=photo.actual;
    nc_seen.brush_active=brush.active; nc_seen.brush_x=brush.x; nc_seen.brush_y=brush.y;
    nc_seen.brush_cx=brush.cx; nc_seen.brush_cy=brush.cy;
    nc_seen.brush_panX=brush.panX; nc_seen.brush_panY=brush.panY;
    nc_seen.brush_zoom=brush.zoom; nc_seen.brush_index=brush.index;
    nc_seen.brush_stamp=brush.stamp; nc_seen.paint=brush.image.data;
    nc_seen.paint_w=brush.image.w; nc_seen.paint_h=brush.image.h;
    nc_seen.plot_on=nc_plot && f->serial==nc_plot_serial;
    nc_seen.plot_stamp=nc_plot_stamp; nc_seen.plot_dst=nc_plot_dst;
    nc_seen.pad_n=pad.n; nc_seen.pad_x=pad.x; nc_seen.pad_y=pad.y;
    nc_seen.pad_w=pad.w; nc_seen.pad_h=pad.h; nc_seen.pad_r=pad.r;
    memcpy(nc_seen.pad_face,pad.face,sizeof pad.face);
    nc_seen.valid=1;
    return 1;
}

#endif
