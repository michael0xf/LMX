#ifndef NC_PORT_NAVIGATION_H
#define NC_PORT_NAVIGATION_H

/* IDs come from the same layout document as the desktop viewer.
   Keep both query and cursor out of the shell command / editor text. */
#define NC_NAV 60
#define NC_NAV_OFF 70
#define NC_NAV_FOCUS 85
#define NC_NAV_HINT 86
#define NC_NAV_MISS 87
#define NC_NAV_MATCH 4
#define NC_NAV_SELECTED 8
#define NC_NAV_TOP 90
#define NC_TRAIL_TOP 92
#define NC_NAV_TAP 1540
#define NC_NAV_TURN 9
static inline int nc_nav_field(int role) {
    return role==NC_NAV+5 || role==NC_NAV_HINT || role==NC_NAV_MISS ||
           role==NC_NAV_OFF+5 || role==NC_NAV_FOCUS;
}
/* Query padding, text, and the empty part of a focused field may have
   different roles. Use their actual contiguous cells after layout. */
static inline int nc_nav_field_width(int x,int y,int *left) {
    const NcFrame *f=&nc_frame;
    if (f->failed || x<0 || y<0 || x>=f->cols || y>=f->rows) return 0;
    const NcCell *row=f->cells+y*f->cols;
    if (!nc_nav_field(row[x].role)) return 0;
    int start=x,end=x+1;
    while (start>0 && nc_nav_field(row[start-1].role)) --start;
    while (end<f->cols && nc_nav_field(row[end].role)) ++end;
    *left=start;
    return end-start;
}
static inline int nc_nav_action(const char *id) {
    static const char *const names[]={"prev-page","half-page-up","find-up","search-all",
                                      "find-input","find-down","half-page-down","next-page"};
    for (int i=0;i<8;i++) if (!strcmp(id,names[i])) return i+1;
    return 0;
}
/* A terminal cannot depend on font fallback for emoji or on support for
   U+2397/U+2398. Linux virtual consoles have a still smaller glyph set.
   Keep the document's captions unchanged in the window and its action
   IDs unchanged everywhere. */
static inline char *nc_nav_caption(int action,char *caption) {
#ifdef NC_GUI
    (void)action;
#else
    static int basic=-1;
    if (basic<0) {
        const char *term=getenv("TERM");
        basic=term && !strcmp(term,"linux");
    }
    switch (action) {
        case 1: return basic ? "<" : "⇞";
        case 2: return basic ? "^-" : caption;
        case 3: return basic ? "^?" : "↑⌕";
        case 6: return basic ? "?v" : "⌕↓";
        case 7: return basic ? "-v" : caption;
        case 8: return basic ? ">" : "⇟";
    }
#endif
    return caption;
}
static inline char *nc_nav_query(int slot) {
    static char queries[3][4096];
    return queries[slot];
}
/* Local screen search has no access to the child process. Match complete
   UTF-8 cells and keep the terminal's own colours and attributes intact. */
static int nc_nav_match[3]={-1,-1,-1};
static inline int nc_nav_visible(int slot,int x,int from,int w,int limit,int direction) {
    NcFrame *f=&nc_frame;
    const char *query=nc_nav_query(slot);
    if (f->failed || !*query || x<0 || w<=0 || x+w>f->cols ||
        from<0 || from>=limit || limit>f->rows) return 0;
    int total=w*(limit-from),pos=nc_nav_match[slot];
    if (pos<0 || pos>=total) pos=direction<0?0:total-1;
    int count=direction?total:1;
    size_t length=strlen(query);
    while (count--) {
        pos=(pos+direction+total)%total;
        int col=pos%w;
        NcCell *line=f->cells+(from+pos/w)*f->cols+x;
        if (!line[col].width) continue;
        size_t bytes=0;
        int end=col;
        while (end<w && bytes<length) {
            NcCell *cell=line+end;
            const char *s=cell->len?f->text+cell->off:" ";
            size_t n=cell->len?cell->len:1;
            if (n>length-bytes || memcmp(query+bytes,s,n)) break;
            bytes+=n;
            end+=cell->width?cell->width:1;
        }
        if (bytes==length) {
            nc_nav_match[slot]=pos;
            for (int i=col;i<end && i<w;i++) line[i].attrs|=NC_NAV_MATCH;
            return 1;
        }
    }
    nc_nav_match[slot]=-1;
    return 0;
}
static inline void nc_nav_reset(int slot) { nc_nav_match[slot]=-1; }
static inline int nc_nav_bind(int slot,int context) {
    static int last[3];
    if (last[slot]==context) return 0;
    last[slot]=context;
    nc_nav_reset(slot);
    *nc_nav_query(slot)=0;
    return 1;
}
/* Keep the action for hit testing. Mark the full span so partial
   repaints cover both the old and new focus, including the top row. */
static inline void nc_nav_select(int x,int y,int width) {
    NcFrame *f=&nc_frame;
    if (f->failed || x<0 || x>=f->cols || y<0 || y>=f->rows) return;
    if (width>f->cols-x) width=f->cols-x;
    NcCell *p=f->cells+y*f->cols+x;
    for (int i=0;i<width;i++) p[i].attrs|=NC_NAV_SELECTED;
}
static inline void nc_nav_double(int x,int y,int w) {
    nc_frame_line(y-1,x,w,NC_NAV_TOP);
}
/* The body and all its existing mouse handlers use y+1. Only the title
   is drawn one row higher to free a line for the document's header. */
static inline void nc_nav_lift(int x,int y,int w,int rows,int height,int active,int focus,int files) {
    NcFrame *f=&nc_frame;
    if (!f->failed && y>=rows && y<f->rows && x>=0 && w>0 && x+w<=f->cols) {
        if (rows>0) {
            NcCell *row=f->cells+y*f->cols+x;
            memcpy(row-rows*f->cols,row,(size_t)w*sizeof *row);
            nc_frame_line(y,x,w,40);
#ifdef NC_GUI
            /* Frame.prepare reserved the upper half before the title was
               lifted. Extend the whole path, including its separators. */
            if (rows==2 && y>rows) {
                NcCell *title=row-rows*f->cols;
                int left=0,right=w;
                while (left<right && !title[left].trail) ++left;
                while (right>left && !title[right-1].trail) --right;
                if (right>left) {
                    nc_frame_line(y-rows-1,x+left,right-left,NC_TRAIL_TOP);
                    for (int i=left;i<right;i++) title[i-f->cols].trail=title[i].trail;
                }
            }
#endif
        }
#if defined(NC_GUI) || defined(NC_MIRROR)
        if (f->paneCount<2 && height>0 && height<=f->rows-y)
            f->panes[f->paneCount++]=(NcPaneRect){x,y-rows,w,height+rows,active,
                y+1,focus>=0 && focus<height-2?y+1+focus:-1,files};
#else
        (void)height; (void)active; (void)focus; (void)files;
#endif
    }
}

/* Only the window has a paint canvas and a separate menu renderer. */
#ifdef NC_GUI
#define nc_prompt_span(x,w) nc_gui_prompt_span((x),(w),nc_frame.keypad)
#define nc_nav_panels(shown) nc_gui_panels(shown)
#define nc_nav_paint() nc_paint_active()
#define nc_nav_picture() nc_picture_active()
#else
#define nc_gui_orient() 0
#define nc_prompt_span(x,w) 0
#define nc_nav_panels(shown) ((void)(shown))
#define nc_nav_paint() 0
#define nc_nav_picture() 0

static inline int nc_nav_ink(const NcCell *cell) {
    int role=cell->role;
    if ((cell->attrs & (NC_NAV_SELECTED|NC_NAV_MATCH)) || role==NC_NAV_FOCUS) return 4;
    if (role==NC_NAV_HINT || role==NC_NAV_OFF+5) return 6;
    if (role==NC_NAV_MISS) return 5;
    if (role==NC_KEY_BUTTON) return 31;
    if (role>NC_NAV && role<=NC_NAV+8 && role!=NC_NAV+5) return 32-(role&1);
    return role;
}
#endif

/* A terminal reports SGR cell coordinates, not SDL button IDs. Look up
   the actual cell after painting so a modal overlay owns covered clicks. */
static inline int nc_nav_hit(int x,int y) {
    const NcFrame *f=&nc_frame;
    if (f->failed || !f->cells || x<0 || y<0 || x>=f->cols || y>=f->rows) return 1202;
    int role=f->cells[y*f->cols+x].role;
    if (role==NC_NAV_FOCUS || role==NC_NAV_HINT || role==NC_NAV_MISS) role=NC_NAV+5;
    return role>NC_NAV && role<=NC_NAV+8 ? NC_NAV_TAP+role-NC_NAV : 1202;
}
#endif
