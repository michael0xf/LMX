/* LMX_SDL_GIF=1, NC_SDL_CHECK window. The only file in Left is an
 * animated GIF with three solid RGB frames at 100, 200 and 300 ms.
 * Drive the normal keyboard, mouse, playback clock and file dialogs.
 * The saved Left/out.gif remains available for an independent decoder. */
static void nc_test_gif_frame(int index,int count,int ms,unsigned colour) {
    char title[48],delay[32];
    snprintf(title,sizeof title,"GIF %d/%d",index,count);
    snprintf(delay,sizeof delay,"%d мс",ms);
    nc_test_assert(nc_paint_active() && nc_test_has(title),title);
    nc_test_assert(nc_test_has(delay),delay);
    /* Allow palette quantisation on reopening. Check both the selected
       pixel and the actual surface, away from the cursor outline. */
    int x=brush.view[0].left,y=brush.view[0].top;
    nc_test_assert(x>=0 && x<ui.px && y>=0 && y<ui.py,"GIF visible at 1:1");
    unsigned pixel=((unsigned *)ui.canvas->pixels)[y*(ui.canvas->pitch/4)+x];
    unsigned mask=0xffe0e0e0u;
    nc_test_assert(!((pixel^colour)&mask) && !((nc_paint_pixel()^colour)&mask),
                   "GIF frame colour on canvas and in editor");
}

static void nc_test_gif(void) {
    static int phase;
    static Uint64 until,paused;
    const unsigned red=0xffff0000u,green=0xff00ff00u,blue=0xff0000ffu;
    Uint64 now=SDL_GetTicks();
    if (!until) until=now+5000;
    if (now>=until) {
        fprintf(stderr,"GIF stage %d\n",phase);
        nc_test_assert(0,"GIF frame timeout");
    }
    switch (phase) {
    case 0:
        nc_test_key(SDLK_DOWN,0);
        nc_test_key(SDLK_F4,0);
        break;
    case 1:
        if (photo.worker) return;
        nc_test_gif_frame(1,3,100,red);
        nc_test_key(SDLK_F3,0);
        break;
    case 2:
        nc_test_assert(!nc_test_has("F8 Взять цвет"),"GIF frame controls");
        nc_test_key(SDLK_RIGHT,0);
        break;
    case 3:
        nc_test_gif_frame(2,3,200,green);
        nc_test_key(SDLK_INSERT,0);
        break;
    case 4:
        nc_test_gif_frame(3,4,200,green);
        nc_test_key(SDLK_F4,0);
        nc_test_paint_text("17");
        break;
    case 5:
        nc_test_gif_frame(3,4,170,green);
        nc_test_key(SDLK_DOWN,0);
        break;
    case 6:
        nc_test_gif_frame(4,4,170,green);
        nc_test_key(SDLK_LEFT,0);
        break;
    case 7:
        nc_test_gif_frame(3,4,300,blue);
        nc_test_key(SDLK_UP,0);
        break;
    case 8:
        nc_test_gif_frame(2,4,300,blue);
        nc_test_key(SDLK_F2,0);
        nc_test_key(SDLK_TAB,0);
        break;
    case 9:
        nc_test_assert(nc_test_has("текущий кадр в RGBA8") && nc_test_has("a-paint.png"),
                       "GIF tab offers PNG frame export");
        nc_test_key(SDLK_RETURN,0);
        break;
    case 10:
        nc_test_gif_frame(2,4,300,blue);
        nc_test_assert(nc_test_has("Кадр сохранён отдельно") && nc_paint_dirty(),
                       "PNG frame export leaves GIF edits pending");
        nc_test_key(SDLK_RIGHT,0);
        break;
    case 11:
        /* The original green frame has retained its own delay. */
        nc_test_gif_frame(3,4,200,green);
        nc_test_key(SDLK_DELETE,0);
        break;
    case 12:
        nc_test_gif_frame(3,3,170,green);
        nc_test_text(" ");
        break;
    case 13:
        /* Let playback wrap to the first frame without injecting a seek. */
        if (!nc_test_has("GIF 1/3")) return;
        nc_test_gif_frame(1,3,100,red);
        nc_test_text(" ");
        break;
    case 14:
        if (!paused) paused=now;
        nc_test_gif_frame(1,3,100,red);
        if (now-paused<250) return;
        nc_test_key(SDLK_F3,0);
        break;
    case 15:
        nc_test_assert(nc_test_has("F8 Взять цвет"),"GIF back to drawing");
        nc_test_paint_click(0,0,0,SDL_BUTTON_LEFT);
        break;
    case 16:
        nc_test_assert(brush.image.data[0]==brush.ink && photo.shown.pixels[0]==red,
                       "GIF stroke leaves source untouched");
        nc_test_paint_chord(SDL_SCANCODE_Z,SDL_KMOD_CTRL);
        break;
    case 17:
        nc_test_gif_frame(1,3,100,red);
        nc_test_assert(nc_paint_dirty(),"GIF stroke undo kept frame edits");
        nc_test_key(SDLK_F2,0);
        nc_test_paint_text("out.gif");
        break;
    case 18:
        nc_test_assert(nc_test_has("Копия сохранена") && !nc_paint_dirty(),"GIF save");
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 19:
        nc_test_assert(!nc_paint_active() && !nc_picture_active() && nc_test_has("out.gif"),
                       "GIF direct F4 returns to files");
        nc_test_key(SDLK_END,0);
        nc_test_key(SDLK_F4,0);
        break;
    case 20:
        if (photo.worker) return;
        nc_test_gif_frame(1,3,100,red);
        nc_test_key(SDLK_F3,0);
        nc_test_key(SDLK_RIGHT,0);
        break;
    case 21:
        nc_test_gif_frame(2,3,300,blue);
        nc_test_key(SDLK_RIGHT,0);
        break;
    case 22:
        nc_test_gif_frame(3,3,170,green);
        nc_test_key(SDLK_DELETE,0);
        break;
    case 23:
        nc_test_gif_frame(2,2,300,blue);
        nc_test_key(SDLK_DELETE,0);
        break;
    case 24:
        nc_test_gif_frame(1,1,100,red);
        nc_test_key(SDLK_DELETE,0);
        break;
    case 25:
        nc_test_gif_frame(1,1,100,red);
        nc_test_key(SDLK_F3,0);
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 26:
        nc_test_assert(nc_test_has("Сбросить изменения"),"GIF discard prompt");
        nc_test_text("y");
        break;
    case 27:
        nc_test_assert(!nc_paint_active() && !nc_picture_active(),"GIF closed");
        puts("PASS SDL GIF frames, timing, playback, reorder, duplicate, delete, draw, undo and reopen");
        nc_test_key(SDLK_F10,0);
        break;
    default:
        nc_test_assert(0,"GIF did not quit");
    }
    ++phase;
    until=0;
}
