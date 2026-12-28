/* LMX_SDL_MATH on a NC_SDL_CHECK window. The assertions inspect text and
   the actual plot area on the rendered canvas after ordinary SDL events. */
static unsigned nc_test_math_plot(void) {
    nc_test_assert(nc_plot && nc_plot_dst.w>0 && nc_plot_dst.h>0,"Math preview");
    unsigned sum=0;
    for (int y=0;y<nc_plot_dst.h;++y) {
        const Uint8 *base=(const Uint8 *)ui.canvas->pixels+(nc_plot_dst.y+y)*ui.canvas->pitch;
        const unsigned *row=(const unsigned *)base+nc_plot_dst.x;
        for (int x=0;x<nc_plot_dst.w;++x) sum=sum*31u+row[x];
    }
    return sum;
}
static void nc_test_math(void) {
    static int phase;
    static unsigned preview[6];
    SDL_Event e={0};
    switch (phase) {
    case 0:
        e.type=SDL_EVENT_KEY_DOWN; e.key.scancode=SDL_SCANCODE_Y; e.key.mod=SDL_KMOD_ALT;
        nc_test_assert(SDL_PushEvent(&e),"Math Alt+Y");
        nc_test_key(SDLK_RETURN,0);
        break;
    case 1:
        nc_test_assert(nc_test_has("LMX Math"),"Apps Math");
        for (int i=0;i<5;i++) nc_test_key(SDLK_DOWN,0);
        nc_test_key(SDLK_RETURN,0);
        break;
    case 2: case 3: case 4: case 5: case 6: case 7:
        nc_test_assert(nc_test_has("Демонстрации"),"Math menu");
        preview[phase-2]=nc_test_math_plot();
        for (int i=0;i<phase-2;i++)
            nc_test_assert(preview[i]!=preview[phase-2],"six distinct previews");
        nc_test_key(SDLK_DOWN,0);
        break;
    case 8:
        nc_test_key(SDLK_RETURN,0);
        nc_test_key(SDLK_RIGHT,0);
        nc_test_key(SDLK_F3,0);
        break;
    case 9:
        nc_test_assert(nc_test_has("y(2) = 1") && nc_test_has("Скрыть прежний") &&
                       nc_test_math_plot()!=preview[0],"Math parabola and previous curve");
        nc_test_key(SDLK_RIGHT,0);
        break;
    case 10:
        nc_test_assert(nc_test_has("y(2) = 0") && nc_test_has("h = 2"),"Math tangent");
        e.type=SDL_EVENT_KEY_DOWN; e.key.scancode=SDL_SCANCODE_Z; e.key.mod=SDL_KMOD_CTRL;
        nc_test_assert(SDL_PushEvent(&e),"Math undo");
        nc_test_key(SDLK_DOWN,0);
        nc_test_key(SDLK_LEFT,0);
        break;
    case 11:
        nc_test_assert(nc_test_has("y(2) = 0") && nc_test_has("k = -1") &&
                       nc_test_has("h = 1"),"Math second parabola");
        nc_test_key(SDLK_ESCAPE,0);
        nc_test_text("4");
        nc_test_key(SDLK_RETURN,0);
        nc_test_text("135,1");
        nc_test_key(SDLK_RETURN,0);
        break;
    case 12:
        nc_test_assert(nc_test_has("angle = 135.1") && nc_test_math_plot()!=preview[3],
                       "Math sunflower numeric input");
        nc_test_key(SDLK_F2,0);
        break;
    case 13:
        nc_test_assert(nc_test_has("angle = 137.50776") && nc_test_math_plot()==preview[3],
                       "Math restore sunflower");
        nc_test_key(SDLK_ESCAPE,0);
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 14:
        nc_test_assert(!nc_plot && !nc_test_has("Демонстрации"),"Math close");
        puts("PASS Math six previews, parameters, previous curve, undo, input, reset and close");
        nc_test_key(SDLK_F10,0);
        break;
    default: nc_test_assert(0,"Math did not quit");
    }
    ++phase;
}
