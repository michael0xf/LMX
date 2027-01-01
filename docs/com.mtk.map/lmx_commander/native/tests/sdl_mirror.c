/* Test-only second translation unit. Exercise the production SDL renderer
   on every frame whose text and colours libvterm has just verified. */
#define NC_GUI 1
#include "../gui/port_sdl.c"

static void require_sdl(int ok) {
    if (!ok) {
        fprintf(stderr,"SDL mirror: %s\n",SDL_GetError());
        abort();
    }
}
void nc_compare_pixels(const NcFrame *f) {
    if (!ui.window) {
        require_sdl(SDL_SetHint(SDL_HINT_VIDEO_DRIVER,"dummy"));
        require_sdl(SDL_SetHint(SDL_HINT_NO_SIGNAL_HANDLERS,"1"));
        require_sdl(nc_gui_open(12));
        int w=0,h=0;
        void *face=nc_font_open("monospace",nc_gui_pixels(0),&w,&h);
        require_sdl(face && nc_gui_use_font(face,w,h));
        atexit(nc_gui_close);
    }
    if (f->cols!=ui.cols || f->rows!=ui.rows || ui.view.width!=f->cols*ui.cw) {
        /* This test mirrors the terminal's grid, including narrow TTYs. */
        ui.view.columns=f->cols;
        require_sdl(SDL_SetWindowSize(ui.window,f->cols*ui.cw,f->rows*ui.ch));
        require_sdl(SDL_SyncWindow(ui.window));
        SDL_PumpEvents();
        SDL_FlushEvents(SDL_EVENT_FIRST,SDL_EVENT_LAST);
        require_sdl(nc_size() && ui.cols==f->cols && ui.rows==f->rows);
    }
    nc_present(f);
    SDL_Surface *screen=SDL_GetWindowSurface(ui.window);
    require_sdl(screen && screen->w==ui.px && screen->h==ui.py);
    SDL_Surface *copy=SDL_ConvertSurface(screen,SDL_PIXELFORMAT_ARGB8888);
    require_sdl(copy!=NULL);
    /* Compute one isolated reference tile at a time. This catches drawing
       across cell boundaries, displaced rows and a stale or missing cursor. */
    unsigned *tile=malloc(2*ui.cw*ui.ch*sizeof *tile);
    if (!tile) abort();
    for (int row=0;row<f->rows;row++) for (int col=0;col<f->cols;col++) {
        const NcCell *p=&f->cells[row*f->cols+col];
        if (!p->width) continue;
        int width=p->width*ui.cw;
        NcInk ink=nc_ink(p->role,f->light);
        unsigned bg=nc_pixel(ink.bg),fg=nc_pixel(ink.fg);
        for (int j=0;j<width*ui.ch;j++) tile[j]=bg;
        const char *s=p->len?f->text+p->off:NULL;
        if (p->len && !(p->len==1 && *s==' ') &&
            !nc_font_draw(ui.font,s,p->len,tile,width,width,ui.ch,fg))
            require_sdl(nc_font_draw(ui.font,"?",1,tile,width,width,ui.ch,fg));
        if (row==f->y && col<=f->x && f->x<col+p->width)
            for (int y=ui.ch-2;y<ui.ch;y++)
                for (int x=0;x<ui.cw;x++) tile[y*width+(f->x-col)*ui.cw+x]=0xffffff55;
        for (int y=0;y<ui.ch;y++) {
            const unsigned *line=(unsigned *)copy->pixels+(row*ui.ch+y)*(copy->pitch/4)+col*ui.cw;
            if (memcmp(line,tile+y*width,width*sizeof *tile)) {
                fprintf(stderr,"SDL pixel mismatch at row %d, cell %d, scanline %d\n",row,col,y);
                abort();
            }
        }
    }
    free(tile);
    SDL_DestroySurface(copy);
    ui.frame=NULL;
}
