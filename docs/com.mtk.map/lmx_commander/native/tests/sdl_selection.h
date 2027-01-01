/* Drag backwards from the second cell of 字 to the start of the first
   line. The intervening directory on the right must never be copied. */
static int nc_test_selection(void) {
    static int step;
    const NcFrame *f=ui.frame;
    SDL_Event e={0};
    /* Menu, prompt, title, navigation strip (2) and first line of Vim. */
    const int second=2+1+2+1;
    float x=nc_window_x(3.5f*ui.cw),y=nc_window_y((second+0.5f)*ui.ch);
    switch (step) {
    case 0:
        if (!nc_test_has("漢字")) return 1;
        nc_test_key(SDLK_INSERT,SDL_KMOD_CTRL);
        break;
    case 1: {
        char *s=SDL_GetClipboardText();
        nc_test_assert(s && !strcmp(s,"mix-probe"),"copy child cursor line");
        SDL_free(s);
        SDL_SetModState(SDL_KMOD_SHIFT);
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=x; e.button.y=y;
        nc_test_assert(SDL_PushEvent(&e),"start terminal selection");
        break;
    }
    case 2:
        nc_test_assert(ui.select==1 && ui.anchor==second*f->cols+2,"wide cell");
        e.type=SDL_EVENT_MOUSE_MOTION;
        e.motion.x=nc_window_x(1); e.motion.y=y-nc_window_y(ui.ch);
        nc_test_assert(SDL_PushEvent(&e),"extend selection");
        break;
    case 3:
        e.type=SDL_EVENT_MOUSE_BUTTON_UP; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=nc_window_x(1); e.button.y=y-nc_window_y(ui.ch);
        nc_test_assert(SDL_PushEvent(&e),"copy selection");
        break;
    case 4: {
        SDL_SetModState(SDL_KMOD_NONE);
        char *s=SDL_GetClipboardText();
        nc_test_assert(ui.select==2 && s && !strcmp(s,"mix-probe\n漢字"),"two lines from PTY only");
        SDL_free(s);
        puts("PASS Shift+drag two PTY lines, wide glyph and Ctrl+Insert");
        break;
    }
    default: return 0;
    }
    ++step;
    return 1;
}
