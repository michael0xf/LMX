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
static void nc_test_drive(void) {
    static int step,turns;
    if (++turns>500) nc_test_assert(0,"event loop did not make progress");
    if (SDL_HasEvents(SDL_EVENT_FIRST,SDL_EVENT_LAST)) return;
    SDL_Event e={0};
    switch (++step) {
    case 1:
        nc_test_assert(nc_pixel(nc_ink(1,0).bg)==0xff00aaaa && nc_pixel(nc_ink(2,0).bg)==0xff0000aa,"ANSI colours");
        nc_test_assert(((unsigned *)ui.canvas->pixels)[ui.px-1]==0xff00aaaa,"top bar pixels");
        nc_test_assert(nc_test_has("Left") && nc_test_has("Right") && nc_test_has("Tools"),"landscape");
        nc_test_assert(SDL_SaveBMP(ui.canvas,"landscape.bmp"),"landscape snapshot");
        nc_test_key(SDLK_F9,0); break;
    case 2:
        nc_test_assert(nc_test_has("Меню"),"F9");
        nc_test_key(SDLK_ESCAPE,0); break;
    case 3:
        e.type=SDL_EVENT_TEXT_EDITING; e.edit.text="preedit";
        nc_test_assert(SDL_PushEvent(&e),"composition"); break;
    case 4:
        nc_test_assert(ui.editing && !nc_test_has("preedit"),"preedit never committed");
        e.type=SDL_EVENT_TEXT_INPUT; e.text.text="Привет漢";
        nc_test_assert(SDL_PushEvent(&e),"commit"); break;
    case 5:
        nc_test_assert(nc_test_has("Привет漢") && !ui.editing,"UTF-8 text");
        nc_test_assert(SDL_SetClipboardText("clip\n"),"clipboard");
        nc_test_key(SDLK_INSERT,SDL_KMOD_SHIFT); break;
    case 6:
        nc_test_assert(nc_test_has("Привет漢clip"),"clipboard or unexpected Enter");
        nc_test_key(SDLK_EQUALS,SDL_KMOD_CTRL); break;
    case 7:
        nc_test_assert(ui.height==ui.initial+1,"zoom");
        nc_test_assert(SDL_SetWindowSize(ui.window,600,880),"resize");
        SDL_SyncWindow(ui.window);
        e.type=SDL_EVENT_WINDOW_RESIZED;
        nc_test_assert(SDL_PushEvent(&e),"resize event"); break;
    case 8:
        nc_test_assert(nc_test_has("Top") && nc_test_has("Bottom"),"portrait");
        nc_test_assert(SDL_SaveBMP(ui.canvas,"portrait.bmp"),"portrait snapshot");
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=2; e.button.y=3;
        nc_test_assert(SDL_PushEvent(&e),"click"); break;
    case 9:
        nc_test_assert(nc_test_has("Сортировка"),"panel menu");
        nc_test_key(SDLK_ESCAPE,0); break;
    case 10:
        nc_test_assert(ui.panels && ui.stacked,"two vertical panels");
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=80; e.button.y=(ui.divider+1.5f)*ui.ch*ui.logicalH/ui.py;
        nc_test_assert(SDL_PushEvent(&e),"start divider"); break;
    case 11:
        nc_test_assert(ui.drag,"capture divider");
        e.type=SDL_EVENT_MOUSE_MOTION; e.motion.x=80; e.motion.y=ui.logicalH/3;
        nc_test_assert(SDL_PushEvent(&e),"move divider"); break;
    case 12:
        nc_test_assert(ui.split<450 && ui.divider<ui.total/2,"adjust divider");
        e.type=SDL_EVENT_MOUSE_BUTTON_UP; e.button.button=SDL_BUTTON_LEFT;
        nc_test_assert(SDL_PushEvent(&e),"release divider"); break;
    case 13:
        nc_test_assert(!ui.drag,"release");
        puts("PASS SDL panels, menu, IME, clipboard, zoom, portrait, mouse, divider");
        nc_test_key(SDLK_F10,0); break;
    default: nc_test_assert(0,"F10");
    }
}
