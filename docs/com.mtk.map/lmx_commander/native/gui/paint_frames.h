#ifndef NC_PAINT_FRAMES_H
#define NC_PAINT_FRAMES_H
/* Each untouched frame borrows the viewer's immutable pixels. A stroke
 * detaches just the frame being painted. The current bitmap is authoritative
 * even after Ctrl+Z or a resize. Flush its pointer before changing slots. */
typedef struct NcPaintCell {
    unsigned *pixels;
    int delay, owned;
} NcPaintCell;
int nc_paint_frames(void) { return brush.count?brush.count:1; }
int nc_paint_frame(void) { return brush.index; }
static void nc_strip_sync(void) {
    if(brush.cells) brush.cells[brush.index].pixels=brush.image.data;
}
static void nc_strip_free(void) {
    if(!brush.cells) { free(brush.image.data); return; }
    nc_strip_sync();
    for(int i=0;i<brush.count;i++) if(brush.cells[i].owned) free(brush.cells[i].pixels);
    free(brush.cells);
}
static int nc_strip_open(const NcRaster *r) {
    int n=r?r->count:1;
    NcPaintCell *cells=calloc(n,sizeof *cells);
    if(!cells) return 0;
    if(r) {
        for(int i=0;i<n;i++) cells[i]=(NcPaintCell){r->frames[i],r->delays[i],0};
        brush.image=(NcBitmap){cells[0].pixels,r->w,r->h,0};
        brush.animated=1;
    } else cells[0]=(NcPaintCell){brush.image.data,10,1};
    brush.cells=cells;
    brush.capacity=brush.count=n;
    return 1;
}
static int nc_strip_writable(void) {
    if(!brush.cells || brush.cells[brush.index].owned) return 1;
    size_t bytes=(size_t)brush.image.w*brush.image.h*sizeof(unsigned);
    unsigned *pixels=malloc(bytes);
    if(!pixels) return 0;
    memcpy(pixels,brush.image.data,bytes);
    brush.image.data=pixels;
    brush.cells[brush.index]=(NcPaintCell){pixels,brush.cells[brush.index].delay,1};
    return 1;
}
static void nc_strip_select(int index,int edited) {
    free(brush.undo.data);
    brush.undo=(NcBitmap){0};
    brush.index=index;
    brush.image.data=brush.cells[index].pixels;
    brush.stroke=brush.pan=brush.changed=0;
    ++brush.stamp;
    if(edited) brush.animated=brush.image.dirty=1;
}
void nc_paint_strip(int on) {
    brush.playing=brush.stroke=brush.pan=0;
    brush.strip=on && (brush.cells || nc_strip_open(NULL));
}
int nc_paint_delay(int value) {
    if(!brush.cells) return value<0?10:0;
    NcPaintCell *cell=brush.cells+brush.index;
    if(value<0) return cell->delay;
    if(value>65535) return 0;
    if(cell->delay!=value) {
        cell->delay=value;
        brush.animated=brush.image.dirty=1;
        if(brush.undo.data) brush.undo.dirty=1;
    }
    return 1;
}
int nc_paint_seek(int to,int move) {
    if(to<0 || to>=brush.count || to==brush.index) return 0;
    nc_strip_sync();
    if(move) {
        NcPaintCell tmp=brush.cells[brush.index];
        brush.cells[brush.index]=brush.cells[to];
        brush.cells[to]=tmp;
    }
    nc_strip_select(to,move);
    return 1;
}
int nc_paint_duplicate(void) {
    int n=brush.count,at=brush.index+1;
    size_t bytes=(size_t)brush.image.w*brush.image.h*sizeof(unsigned);
    if(!n || n>=512 || !bytes || bytes>NC_IMAGE_RASTER/(n+1)) return 0;
    nc_strip_sync();
    if(n==brush.capacity) {
        int capacity=n>256?512:n*2;
        NcPaintCell *p=realloc(brush.cells,capacity*sizeof *p);
        if(!p) return 0;
        brush.cells=p;
        brush.capacity=capacity;
    }
    unsigned *data=malloc(bytes);
    if(!data) return 0;
    memcpy(data,brush.image.data,bytes);
    memmove(brush.cells+at+1,brush.cells+at,(n-at)*sizeof *brush.cells);
    brush.cells[at]=(NcPaintCell){data,brush.cells[at-1].delay,1};
    brush.count++;
    nc_strip_select(at,1);
    return 1;
}
int nc_paint_remove(void) {
    int at=brush.index;
    if(brush.count<2) return 0;
    if(brush.cells[at].owned) free(brush.image.data);
    brush.count--;
    memmove(brush.cells+at,brush.cells+at+1,(brush.count-at)*sizeof *brush.cells);
    nc_strip_select(at==brush.count?at-1:at,1);
    return 1;
}
static uint64_t nc_strip_interval(void) {
    int delay=nc_paint_delay(-1);
    return (uint64_t)(delay?delay:1)*10;
}
int nc_paint_play(int on) {
    if(on<0) on=!brush.playing;
    brush.playing=on && brush.strip && brush.count>1;
    if(brush.playing) brush.deadline=NC_PAINT_TICKS()+nc_strip_interval();
    return brush.playing;
}
/* Shorten only the current poll. At most one new frame per event turn. */
static int nc_paint_tick(int *wait) {
    if(!brush.playing) return 0;
    uint64_t now=NC_PAINT_TICKS();
    if(now>=brush.deadline) {
        nc_paint_seek((brush.index+1)%brush.count,0);
        brush.deadline=now+nc_strip_interval();
        return 1;
    }
    int left=(int)(brush.deadline-now);
    if(*wait<0 || *wait>left) *wait=left;
    return 0;
}
static int nc_strip_encode(void) {
    unsigned *data[512];
    int delays[512];
    nc_strip_sync();
    for(int i=0;i<brush.count;i++) {
        data[i]=brush.cells[i].pixels;
        delays[i]=brush.cells[i].delay;
    }
    return NC_PAINT_GIF(data,delays,brush.count,brush.image.w,brush.image.h,&brush.encoded);
}
#endif
