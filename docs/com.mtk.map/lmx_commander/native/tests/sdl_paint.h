/* LMX_SDL_PAINT only. All edits and file actions travel through the normal
   event queue. Each assertion reads a frame after the previous action. */
static void nc_test_paint_text(const char *value) {
    SDL_Event e={0};
    e.type=SDL_EVENT_TEXT_INPUT; e.text.text=value;
    nc_test_assert(SDL_PushEvent(&e),"Paint input");
    nc_test_key(SDLK_RETURN,0);
}
static void nc_test_paint_chord(SDL_Scancode code,SDL_Keymod mod) {
    SDL_Event e={0};
    e.type=SDL_EVENT_KEY_DOWN; e.key.scancode=code; e.key.mod=mod;
    nc_test_assert(SDL_PushEvent(&e),"Paint shortcut");
}
static void nc_test_paint_click(int lens,int x,int y,int button) {
    NcPaintView v=brush.view[lens];
    SDL_Event e={0};
    e.type=SDL_EVENT_MOUSE_BUTTON_DOWN;
    e.button.button=button;
    e.button.x=(v.left+x*v.zoom+v.zoom*.5f)*ui.logicalW/ui.px;
    e.button.y=(v.top+y*v.zoom+v.zoom*.5f)*ui.logicalH/ui.py;
    nc_test_assert(SDL_PushEvent(&e),"Paint click");
    e.type=SDL_EVENT_MOUSE_BUTTON_UP;
    nc_test_assert(SDL_PushEvent(&e),"Paint release");
}
static void nc_test_paint(void) {
    static int phase;
    static unsigned sample,other;
    switch (phase) {
    case 0: nc_test_key(SDLK_DOWN,0); break;
    case 1: nc_test_key(SDLK_F3,0); break;
    case 2:
        if (photo.worker) return;
        nc_test_assert(nc_picture_ready() && nc_test_has("a.bmp"),"Paint fixture");
        sample=photo.shown.pixels[0]; other=photo.shown.pixels[1];
        nc_test_assert(sample!=other,"Paint two distinct pixels");
        nc_test_key(SDLK_F4,0);
        break;
    case 3:
        nc_test_assert(nc_test_has("LMX Paint") && brush.image.w==2,"Paint from F3");
        nc_test_paint_click(0,0,0,SDL_BUTTON_RIGHT);
        break;
    case 4:
        nc_test_assert(brush.ink==sample,"Paint pick at 1:1");
        nc_test_paint_click(1,1,0,SDL_BUTTON_LEFT);
        break;
    case 5:
        nc_test_assert(brush.image.data[1]==sample && photo.shown.pixels[1]==other &&
                       brush.cx==0 && brush.x==1,"Paint frozen lens and immutable input");
        nc_test_paint_chord(SDL_SCANCODE_Z,SDL_KMOD_CTRL);
        break;
    case 6:
        nc_test_assert(brush.image.data[1]==other && !nc_paint_dirty(),"Paint undo pixel");
        nc_test_key(SDLK_F5,0);
        nc_test_paint_text("4");
        break;
    case 7:
        nc_test_assert(brush.image.w==4 && brush.image.h==2 && brush.image.data[5]==sample &&
                       brush.image.data[6]==other,"Paint proportional nearest neighbours");
        nc_test_paint_chord(SDL_SCANCODE_Z,SDL_KMOD_CTRL);
        nc_test_key(SDLK_F6,0);
        nc_test_key(SDLK_DOWN,0); nc_test_key(SDLK_RIGHT,0);
        nc_test_paint_text("4 2");
        break;
    case 8:
        nc_test_assert(brush.image.w==4 && brush.image.h==2 && !brush.image.data[5] &&
                       brush.image.data[6]==sample && brush.image.data[7]==other,"Paint anchored canvas");
        nc_test_key(SDLK_F7,0);
        nc_test_paint_text("7 11 23 0");
        nc_test_key(SDLK_F9,0); nc_test_key(SDLK_F9,0);
        break;
    case 9:
        nc_test_assert(nc_paint_pixel()==0x00070b17,"Paint transparent RGB");
        nc_test_key(SDLK_F2,0);
        nc_test_paint_text("paint-copy.png");
        break;
    case 10: {
        nc_test_assert(nc_test_has("Копия сохранена") && !nc_paint_dirty(),"Paint saved");
        size_t n=0;
        void *data=SDL_LoadFile("Left/paint-copy.png",&n);
        unsigned *pixels=NULL;
        int w=0,h=0;
        nc_test_assert(data && n<NC_IMAGE_BYTES && nc_image_decode(data,(int)n,&pixels,&w,&h) &&
            w==4 && h==2 && !memcmp(pixels,brush.image.data,32),"Paint lossless PNG round trip");
        SDL_free(data); nc_image_free(pixels);
        nc_test_key(SDLK_F2,0);
        nc_test_paint_text("paint-copy.PDF");
        break;
    }
    case 11: {
        size_t n=0;
        void *data=SDL_LoadFile("Left/paint-copy.PDF",&n);
        unsigned *pixels=NULL;
        int w=0,h=0;
        nc_test_assert(data && n>5 && !memcmp(data,"%PDF-",5) &&
            nc_image_decode(data,(int)n,&pixels,&w,&h) && w==4 && h==2 &&
            pixels[0]==0xffffffffu,"Paint raster PDF on white");
        SDL_free(data); nc_image_free(pixels);
        nc_test_key(SDLK_F2,0);
        nc_test_key(SDLK_TAB,0);
        break;
    }
    case 12:
        nc_test_assert(nc_test_has("a-paint.jpg"),"Paint Tab selects JPEG");
        nc_test_key(SDLK_RETURN,0);
        break;
    case 13: {
        size_t n=0;
        unsigned char *data=SDL_LoadFile("Left/a-paint.jpg",&n);
        unsigned *pixels=NULL;
        int w=0,h=0;
        nc_test_assert(data && n>2 && data[0]==255 && data[1]==216 &&
            nc_image_decode(data,(int)n,&pixels,&w,&h) && w==4 && h==2,"Paint JPEG");
        SDL_free(data); nc_image_free(pixels);
        nc_test_assert(SDL_RemovePath("Left/a-paint.jpg"),"Remove test JPEG");
        nc_test_assert(SDL_RemovePath("Left/paint-copy.PDF"),"Remove test PDF");
        nc_test_paint_click(0,0,0,SDL_BUTTON_LEFT);
        nc_test_key(SDLK_F2,0);
        nc_test_paint_text("paint-copy.png");
        break;
    }
    case 14:
        nc_test_assert(nc_test_has("уже существует") && nc_paint_dirty(),"Paint name conflict");
        nc_test_key(SDLK_ESCAPE,0); nc_test_key(SDLK_ESCAPE,0);
        break;
    case 15: {
        nc_test_assert(nc_test_has("Сбросить изменения"),"Paint discard prompt");
        SDL_Event e={0};
        e.type=SDL_EVENT_TEXT_INPUT; e.text.text="y";
        nc_test_assert(SDL_PushEvent(&e),"Paint discard");
        break;
    }
    case 16:
        nc_test_assert(!nc_paint_active() && nc_picture_ready() && nc_test_has("a.bmp"),"Paint return to F3");
        nc_test_key(SDLK_ESCAPE,0); nc_test_key(SDLK_HOME,0);
        nc_test_key(SDLK_DOWN,0); nc_test_key(SDLK_F4,0);
        break;
    case 17:
        if (photo.worker) return;
        nc_test_assert(nc_paint_active() && brush.image.w==2 && brush.image.data[1]==other,"Paint direct F4");
        nc_test_key(SDLK_ESCAPE,0);
        break;
    case 18:
        nc_test_assert(!nc_picture_active() && !nc_paint_active() && nc_test_has("paint-copy.png"),"Paint list");
        nc_test_key(SDLK_HOME,0);
        nc_test_paint_chord(SDL_SCANCODE_Y,SDL_KMOD_ALT);
        nc_test_key(SDLK_RETURN,0);
        break;
    case 19:
        nc_test_assert(nc_test_has("LMX Paint"),"Apps Paint");
        nc_test_key(SDLK_DOWN,0); nc_test_key(SDLK_DOWN,0); nc_test_key(SDLK_DOWN,0);
        nc_test_key(SDLK_RETURN,0);
        break;
    case 20:
        nc_test_assert(nc_paint_active() && brush.image.w==256 && !brush.image.data[0],"Paint blank canvas");
        nc_test_key(SDLK_ESCAPE,0); nc_test_key(SDLK_F10,0);
        puts("PASS Paint F4, F3/F4, Apps, lens, RGBA, resize, canvas, undo, PNG, PDF, JPEG, Tab and conflict");
        break;
    default: nc_test_assert(0,"Paint did not quit");
    }
    ++phase;
}
