/* Test-only second endpoint. Feed the actual terminal bytes into an
   independent VT implementation. No stdout parsing in the GUI. */
#include <vterm.h>
#include <wchar.h>
static VTerm *nc_vt;
static VTermScreen *nc_surface;
static int nc_visible;
static int nc_property(VTermProp prop,VTermValue *value,void *arg) {
    (void)arg;
    if (prop==VTERM_PROP_CURSORVISIBLE) nc_visible=value->boolean;
    return 1;
}
static void nc_observe(const char *s,int n) {
    if (vterm_input_write(nc_vt,s,n)!=(size_t)n) abort();
}
static void nc_compare_begin(const NcFrame *f) {
    static const VTermScreenCallbacks callbacks={.settermprop=nc_property};
    nc_vt=vterm_new(f->rows,f->cols);
    vterm_set_utf8(nc_vt,1);
    nc_surface=vterm_obtain_screen(nc_vt);
    vterm_screen_set_callbacks(nc_surface,&callbacks,NULL);
    vterm_screen_reset(nc_surface,1);
    nc_observe("\033[?7l",5);
}
static unsigned nc_color(VTermColor c) {
    if (VTERM_COLOR_IS_INDEXED(&c)) return NC_INDEX+c.indexed.idx;
    return ((unsigned)c.rgb.red<<16)|(c.rgb.green<<8)|c.rgb.blue;
}
static void nc_compare_end(const NcFrame *f) {
    VTermPos pos;
    vterm_state_get_cursorpos(vterm_obtain_state(nc_vt),&pos);
    if (!!nc_visible!=(f->y>=0) || (nc_visible && (f->y!=pos.row || f->x!=pos.col))) {
        fprintf(stderr,"cursor mismatch visible=%d at %d,%d expected %d,%d\n",
            nc_visible,pos.row,pos.col,f->y,f->x); abort();
    }
    for (int i=0;i<f->cols*f->rows;++i) {
        VTermScreenCell got={0};
        const NcCell *p=&f->cells[i];
        pos.row=i/f->cols; pos.col=i%f->cols;
        if (!vterm_screen_get_cell(nc_surface,pos,&got)) abort();
        NcInk ink=nc_ink(nc_nav_ink(p),f->light);
        if (p->width==0) {
            if (got.chars[0]!=(uint32_t)-1) goto mismatch;
            continue;
        }
        if (got.width!=p->width || ink.fg!=nc_color(got.fg) || ink.bg!=nc_color(got.bg)) goto mismatch;
        if (!p->len) {
            if (got.chars[0] && got.chars[0]!=' ') goto mismatch;
            continue;
        }
        int at=0,k=0;
        while (at<p->len) {
            wchar_t ch=0;
            mbstate_t st={0};
            size_t n=mbrtowc(&ch,f->text+p->off+at,p->len-at,&st);
            if (!n || n>4 || k>=VTERM_MAX_CHARS_PER_CELL || (uint32_t)ch!=got.chars[k]) goto mismatch;
            at+=(int)n; ++k;
        }
        if (k<VTERM_MAX_CHARS_PER_CELL && got.chars[k]) goto mismatch;
        continue;
mismatch:
        fprintf(stderr,"cell %d,%d got U+%x width %d fg=%x bg=%x expected '%.*s' width %d fg=%x bg=%x\n",
            pos.row,pos.col,got.chars[0],got.width,nc_color(got.fg),nc_color(got.bg),
            p->len,p->len?f->text+p->off:"",p->width,ink.fg,ink.bg);
        abort();
    }
#ifdef NC_MIRROR
    extern void nc_compare_pixels(const NcFrame *frame);
    /* The mirror renders terminal colours and glyph positions, not SDL
       navigation shapes. Preserve the original action IDs for the next tap. */
    NcFrame mirror=*f;
    size_t size=(size_t)f->cols*f->rows*sizeof *f->cells;
    mirror.cells=malloc(size);
    if (!mirror.cells) abort();
    memcpy(mirror.cells,f->cells,size);
    for (int i=0;i<f->cols*f->rows;i++) mirror.cells[i].role=nc_nav_ink(f->cells+i);
    nc_compare_pixels(&mirror);
    free(mirror.cells);
#endif
    vterm_free(nc_vt);
}
