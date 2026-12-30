/* Only linked into NC_SDL_CHECK builds. Use SDL's event queue and the
   normal application loop, never dispatch private Commander commands. */
static void nc_test_assert(int ok,const char *text) {
    if (ok) return;
    fprintf(stderr,"SDL check failed: %s\n",text);
    exit(12);
}
static int nc_test_has(const char *s) {
    const NcFrame *f=ui.frame;
    if (!f || f->failed) return 0;
    char *buf=malloc(f->used+f->cols+1);
    for (int y=0;y<f->rows;++y) {
        size_t len=0;
        for (int x=0;x<f->cols;++x) {
            const NcCell *p=f->cells+y*f->cols+x;
            if (p->len) { memcpy(buf+len,f->text+p->off,p->len); len+=p->len; }
            else if (p->width) buf[len++]=' ';
        }
        buf[len]=0;
        if (strstr(buf,s)) { free(buf); return 1; }
    }
    free(buf); return 0;
}
static void nc_test_key(SDL_Keycode k,SDL_Keymod m) {
    SDL_Event e={0};
    e.type=SDL_EVENT_KEY_DOWN; e.key.key=k; e.key.mod=m;
    nc_test_assert(SDL_PushEvent(&e),"push key");
}
static int nc_test_photos(void) {
    static int phase=0,index=0;
    static const char *names[]={"a.bmp","b.gif","c.jpg","d.png","e.webp"};
    if (phase==0) {
        nc_test_key(SDLK_DOWN,0); ++phase;
    } else if (phase==1) {
        nc_test_key(SDLK_F3,0); ++phase;
    } else if (phase==2) {
        if (photo.worker) return 1;
        const NcFrame *f=ui.frame;
        nc_test_assert(f->imageX>0 && f->imageWidth<f->cols && nc_picture_ready(),"F3 opposite");
        nc_test_assert(nc_test_has(names[index]) && nc_test_has("2 x 1"),"image header");
        int x=(f->imageX+f->imageWidth/4)*ui.cw;
        int y=(f->imageY+f->imageHeight/2)*ui.ch;
        unsigned *pixels=ui.canvas->pixels;
        nc_test_assert((pixels[y*(ui.canvas->pitch/4)+x]&0xffffff00)==0xffff0000,"left pixel");
        if (++index<5) nc_test_key(SDLK_PAGEDOWN,0);
        else { nc_test_key(SDLK_F3,0); ++phase; }
    } else if (phase==3) {
        nc_test_assert(ui.frame->imageX==0 && ui.frame->imageWidth==ui.cols,"F3 expand");
        nc_test_key(SDLK_RETURN,0); ++phase;
    } else if (phase==4) {
        nc_test_assert(photo.actual && nc_test_has("1:1"),"actual pixels");
        nc_test_key(SDLK_PAGEDOWN,0); ++phase;
    } else if (phase==5) {
        if (photo.worker) return 1;
        nc_test_assert(nc_test_has("Invalid or unsupported image"),"damaged file");
        nc_test_key(SDLK_PAGEUP,0); ++phase;
    } else if (phase==6) {
        if (photo.worker) return 1;
        nc_test_assert(nc_picture_ready() && nc_test_has("2 x 1"),"recovery");
        nc_test_key(SDLK_ESCAPE,0); ++phase;
    } else if (phase==7) {
        nc_test_assert(ui.frame->imageX>0,"back to opposite");
        nc_test_key(SDLK_ESCAPE,0); ++phase;
    } else if (phase==8) {
        nc_test_assert(!nc_picture_active() && !ui.frame->imageWidth,"closed");
        nc_test_key(SDLK_HOME,0); ++phase;
        puts("PASS SDL F3 BMP GIF JPEG PNG WebP, expand, 1:1, invalid file and recovery");
    } else return 0;
    return 1;
}
static int nc_test_editor(void) {
    static int phase;
    SDL_Event e={0};
    switch (phase) {
    case 0:
        nc_test_key(SDLK_END,0);
        break;
    case 1:
        nc_test_key(SDLK_F4,0);
        break;
    case 2:
        nc_test_assert(nc_test_has("Edit  "),"F4 editor");
        nc_test_assert(SDL_SetClipboardText("# alpha\r\n# beta\n"),"editor clipboard");
        nc_test_key(SDLK_INSERT,SDL_KMOD_SHIFT);
        break;
    case 3:
        nc_test_assert(nc_test_has("Edit *") && nc_test_has("# alpha") && nc_test_has("# beta") &&
                       nc_test_has("3:1"),"editor multiline paste");
        e.type=SDL_EVENT_WINDOW_CLOSE_REQUESTED;
        nc_test_assert(SDL_PushEvent(&e),"window close");
        break;
    case 4:
        nc_test_assert(nc_test_has("DISCARD CHANGES"),"close must ask");
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 5:
        nc_test_assert(nc_test_has("Edit *") && nc_test_has("# beta"),"cancel keeps changes");
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 6:
        nc_test_assert(nc_test_has("DISCARD CHANGES"),"discard prompt");
        e.type=SDL_EVENT_TEXT_INPUT; e.text.text="y";
        nc_test_assert(SDL_PushEvent(&e),"confirm discard");
        break;
    case 7:
        nc_test_assert(!nc_test_has("Edit *") && nc_test_has("example.lmx"),"back to files");
        nc_test_key(SDLK_HOME,0);
        puts("PASS SDL multiline paste, close request, cancel and discard");
        break;
    default: return 0;
    }
    ++phase;
    return 1;
}
#include "sdl_vim.h"
#include "sdl_machine.h"
#include "sdl_paint.h"
#include "sdl_gif.h"
#include "sdl_math.h"
static void nc_test_drive(void) {
    static int step,turns;
    if (getenv("LMX_SDL_MACHINE")) {
        if (!SDL_HasEvents(SDL_EVENT_FIRST,SDL_EVENT_LAST)) nc_test_machine();
        return;
    }
    if (getenv("LMX_SDL_GIF")) {
        if (!SDL_HasEvents(SDL_EVENT_FIRST,SDL_EVENT_LAST)) nc_test_gif();
        return;
    }
    if (++turns>500) nc_test_assert(0,"event loop did not make progress");
    if (SDL_HasEvents(SDL_EVENT_FIRST,SDL_EVENT_LAST)) return;
    if (getenv("LMX_SDL_PAINT")) { nc_test_paint(); return; }
    if (getenv("LMX_SDL_MATH")) { nc_test_math(); return; }
    if (nc_test_photos() || nc_test_editor() || nc_test_vim()) return;
    SDL_Event e={0};
    switch (++step) {
    case 1:
        nc_test_assert(nc_ink(40,0).fg==0x55ffff && nc_ink(40,0).bg==0x010180 &&
            nc_ink(41,0).fg==0 && nc_ink(41,0).bg==0x00aaaa &&
            nc_ink(42,0).fg==0xffffff && nc_ink(44,0).fg==0xffff55,"file pane colours");
        nc_test_assert(((unsigned *)ui.canvas->pixels)[ui.cols*ui.cw-1]==0xff00aaaa,"Commander menu pixels");
        {
            const NcFrame *f=ui.frame;
            unsigned *pixels=ui.canvas->pixels;
            nc_test_assert(f->paneCount==2,"both pane outlines on first paint");
            for (int i=0;i<2;i++) {
                const NcPaneRect *p=&f->panes[i];
                int unit=nc_gui_pixels(1),stride=ui.canvas->pitch/4;
                int edge=(p->y+1)*ui.ch*stride+p->x*ui.cw;
                unsigned cyan=i?0xff00aaaa:0xff55ffff;
                nc_test_assert(p->files && p->active==(i==0) &&
                    pixels[edge]==cyan && pixels[edge+unit]!=cyan && pixels[edge+2*unit]==cyan,
                    "active and inactive double file frames");
            }
            NcCell cells[3]={{0}};
            NcFrame sample={.cells=cells,.cols=1,.rows=3};
            /* The generic panel painter must not replace syntax colours. */
            static const struct { int role; unsigned rgb; } source[]={
                {10,0x55ffff},{12,0xffff55},{13,0xffffff},{15,0xff5555},{16,0xaaaaaa},
                {17,0x55ff55},{19,0xff55ff},{22,0xffaa00},{29,0xaa55ff}
            };
            for (int i=0;i<(int)SDL_arraysize(source);i++) {
                cells[1].role=source[i].role;
                NcInk ink=nc_window_ink(&sample,1);
                nc_test_assert(ink.fg==source[i].rgb && ink.bg==0x010180,"LMX source colours on dark blue");
            }
            cells[0].role=1;
            cells[1].role=3;
            cells[2].role=NC_VT; cells[2].fg=0x123456; cells[2].bg=0x654321;
            nc_test_assert(nc_window_ink(&sample,0).bg==0x00aaaa &&
                nc_window_ink(&sample,1).bg==0x010180 &&
                nc_window_ink(&sample,2).fg==0x123456 &&
                nc_window_ink(&sample,2).bg==0x654321,"Commander palette and independent child terminal colours");
        }
        nc_test_assert(nc_test_has("Left") && nc_test_has("Right") && nc_test_has("Applications"),"landscape");
        nc_test_assert(!ui.stacked && ui.divider==ui.cols/2,"equal horizontal panels");
        nc_test_assert(SDL_SaveBMP(ui.canvas,"landscape.bmp"),"landscape snapshot");
        nc_test_key(SDLK_F9,0); break;
    case 2:
        nc_test_assert(nc_test_has("Меню"),"F9");
        nc_test_key(SDLK_ESCAPE,0); break;
    case 3:
        e.type=SDL_EVENT_TEXT_EDITING; e.edit.text="漢e\xcc\x81字"; e.edit.start=3; e.edit.length=1;
        nc_test_assert(SDL_PushEvent(&e),"composition"); break;
    case 4:
        nc_test_assert(ui.editing && !nc_test_has("漢"),"preedit never committed");
        {
            const NcFrame *f=ui.frame;
            int x=(f->x+3)*ui.cw,y=(f->y+1)*ui.ch-1;
            unsigned *pix=ui.canvas->pixels;
            nc_test_assert(f->y>=0 && x<ui.px && y<ui.py &&
                pix[y*(ui.canvas->pitch/4)+x]==0xffffff55,"IME caret after wide and combined text");
        }
        nc_test_key(SDLK_RETURN,0);
        e.type=SDL_EVENT_TEXT_EDITING; e.edit.text="";
        nc_test_assert(SDL_PushEvent(&e),"IME cancel");
        break;
    case 5:
        nc_test_assert(!ui.editing && !nc_test_has("漢"),"cancelled composition");
        e.type=SDL_EVENT_TEXT_INPUT; e.text.text="Привет漢";
        nc_test_assert(SDL_PushEvent(&e),"commit"); break;
    case 6:
        nc_test_assert(nc_test_has("Привет漢") && !ui.editing,"UTF-8 text");
        nc_test_assert(SDL_SetClipboardText("clip\n"),"clipboard");
        nc_test_key(SDLK_INSERT,SDL_KMOD_SHIFT); break;
    case 7:
        nc_test_assert(nc_test_has("Привет漢clip"),"clipboard or unexpected Enter");
        nc_test_key(SDLK_EQUALS,SDL_KMOD_CTRL); break;
    case 8:
        nc_test_assert(ui.height==ui.initial+1,"zoom");
        { /* the same number of cells on a dense screen, within the area it has */
            float scale=SDL_GetDisplayContentScale(SDL_GetPrimaryDisplay());
            SDL_Rect usable;
            if (!(scale>=1)) scale=1;
            int tall=(int)(880*scale);
            if (SDL_GetDisplayUsableBounds(SDL_GetPrimaryDisplay(),&usable) && tall>usable.h) tall=usable.h;
            nc_test_assert(SDL_SetWindowSize(ui.window,(int)(600*scale),tall),"resize");
        }
        SDL_SyncWindow(ui.window);
        e.type=SDL_EVENT_WINDOW_RESIZED;
        nc_test_assert(SDL_PushEvent(&e),"resize event"); break;
    case 9:
        nc_test_assert(nc_test_has("Top") && nc_test_has("Bottom"),"portrait");
        nc_test_assert(SDL_SaveBMP(ui.canvas,"portrait.bmp"),"portrait snapshot");
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=2; e.button.y=3;
        nc_test_assert(SDL_PushEvent(&e),"press panel menu");
        e.type=SDL_EVENT_MOUSE_BUTTON_UP;
        nc_test_assert(SDL_PushEvent(&e),"release panel menu"); break;
    case 10:
        nc_test_assert(nc_test_has("Сортировка"),"panel menu");
        nc_test_key(SDLK_ESCAPE,0); break;
    case 11:
        nc_test_assert(ui.panels && ui.stacked,"two vertical panels");
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=80; e.button.y=(ui.divider+1.5f)*ui.ch*ui.logicalH/ui.py;
        nc_test_assert(SDL_PushEvent(&e),"start divider"); break;
    case 12:
        nc_test_assert(ui.divider==(ui.rows-4)/2,"equal vertical panels");
        e.type=SDL_EVENT_MOUSE_MOTION; e.motion.x=80; e.motion.y=ui.logicalH/3;
        e.motion.state=SDL_BUTTON_LMASK;
        nc_test_assert(SDL_PushEvent(&e),"move divider"); break;
    case 13:
        nc_test_assert(ui.stacked && ui.divider==(ui.rows-4)/2,"fixed divider while dragging");
        e.type=SDL_EVENT_MOUSE_BUTTON_UP; e.button.button=SDL_BUTTON_LEFT;
        nc_test_assert(SDL_PushEvent(&e),"release divider"); break;
    case 14:
        nc_test_assert(ui.stacked && ui.divider==(ui.rows-4)/2,"fixed divider after release");
        puts("PASS SDL panels, menu, IME, clipboard, zoom, portrait, mouse, fixed halves");
        nc_test_key(SDLK_F10,0); break;
    default: nc_test_assert(0,"F10");
    }
}
