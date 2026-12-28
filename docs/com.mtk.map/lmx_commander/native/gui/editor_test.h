/* SDL processes coordinate with the editor test driver. Read one
   request only after the preceding event and its text have been consumed.
   Removing the request acknowledges that the output file has been closed.
   No Commander state is touched or exported apart from the rendered frame. */
static void nc_test_editor_frame(void) {
    const NcFrame *f=ui.frame;
    nc_test_assert(f && !f->failed && ui.canvas && SDL_GetWindowSurface(ui.window),"Mix surface");
    FILE *out=fopen("sdl.frame","wb");
    nc_test_assert(out!=NULL,"write Mix frame");
    for (int y=0;y<f->rows;++y) {
        for (int x=0;x<f->cols;++x) {
            const NcCell *cell=f->cells+y*f->cols+x;
            if (cell->len) fwrite(f->text+cell->off,1,cell->len,out);
            else if (cell->width) fputc(' ',out);
        }
        fputc('\n',out);
    }
    nc_test_assert(!ferror(out) && fclose(out)==0,"close Mix frame");
}

static void nc_test_shared(void) {
    if (!ui.frame || SDL_HasEvents(SDL_EVENT_FIRST,SDL_EVENT_LAST)) return;
    FILE *in=fopen("sdl.event","rb");
    if (!in) return;
    static char command[1024];
    size_t n=fread(command,1,sizeof command,in);
    nc_test_assert(n && n<sizeof command && !ferror(in) && fclose(in)==0,"read SDL event");
    command[n]=0;
    if (!strcmp(command,"frame")) nc_test_editor_frame();
    else if (!strcmp(command,"portrait")) {
        nc_test_assert(SDL_SetWindowSize(ui.window,540,860),"portrait resize");
        SDL_SyncWindow(ui.window);
        SDL_Event e={0};
        e.type=SDL_EVENT_WINDOW_RESIZED;
        nc_test_assert(SDL_PushEvent(&e),"portrait event");
    }
    else if (!strcmp(command,"snapshot")) {
        nc_test_assert(ui.canvas && SDL_SaveBMP(ui.canvas,"sdl.bmp"),"save keyboard frame");
    }
    else if (!strncmp(command,"tap ",4)) {
        int x,y;
        nc_test_assert(sscanf(command+4,"%d %d",&x,&y)==2 && x>=0 && x<ui.cols &&
                       y>=0 && y<ui.rows,"tap inside a visible cell");
        SDL_Event e={0};
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN;
        e.button.button=SDL_BUTTON_LEFT;
        e.button.x=(x+0.5f)*ui.cw*ui.logicalW/ui.px;
        e.button.y=(y+0.5f)*ui.ch*ui.logicalH/ui.py;
        nc_test_assert(SDL_PushEvent(&e),"tap key");
        e.type=SDL_EVENT_MOUSE_BUTTON_UP;
        nc_test_assert(SDL_PushEvent(&e),"release key");
    }
    else if (!strcmp(command,"image")) {
        const NcFrame *f=ui.frame;
        SDL_Surface *s=SDL_GetWindowSurface(ui.window);
        nc_test_assert(s && f->imageY==2 && f->imageWidth>0 && f->imageHeight>0,
                       "image between two document lines");
        int x=(f->imageX+f->imageWidth/2)*ui.cw,y=(f->imageY+f->imageHeight/2)*ui.ch;
        Uint8 r,g,b;
        nc_test_assert(SDL_ReadSurfacePixel(s,x-ui.cw,y,&r,&g,&b,NULL)
                       && r==255 && g==0 && b==5,"Mix BMP red half");
        nc_test_assert(SDL_ReadSurfacePixel(s,x+ui.cw,y,&r,&g,&b,NULL)
                       && r==12 && g==230 && b==50,"Mix BMP green half");
    }
    else if (!strncmp(command,"mark ",5)) {
        /* Header occupies row zero. The fixture uses unscrolled, single-cell
           text, with the other caret in the blank just after the line. */
        int y,x;
        const NcFrame *f=ui.frame;
        nc_test_assert(sscanf(command+5,"%d %d",&y,&x)==2 &&
                       y>0 && y<f->rows && x>0 && x<=f->cols,"Mix marker coordinates");
        SDL_Surface *surface=SDL_GetWindowSurface(ui.window);
        Uint8 r,g,b;
        nc_test_assert(surface && SDL_ReadSurfacePixel(surface,(x-1)*ui.cw,y*ui.ch,&r,&g,&b,NULL),
                       "read Mix window pixel");
        unsigned color=0xff000000u|((unsigned)r<<16)|((unsigned)g<<8)|b;
        nc_test_assert(color==nc_pixel(nc_ink(4,f->light).bg),"peer caret on SDL surface");
    }
    else if (!strncmp(command,"text ",5)) nc_test_text(command+5);
    else {
        const char *name=command;
        SDL_Event e={0};
        e.type=SDL_EVENT_KEY_DOWN;
        if (!strncmp(name,"Ctrl+",5)) { e.key.mod=SDL_KMOD_LCTRL; name+=5; }
        if (!strncmp(name,"Alt+",4)) { e.key.mod=SDL_KMOD_LALT; name+=4; }
        e.key.scancode=SDL_GetScancodeFromName(name);
        e.key.key=SDL_GetKeyFromScancode(e.key.scancode,SDL_KMOD_NONE,false);
        nc_test_assert(e.key.scancode && e.key.key && SDL_PushEvent(&e),"Mix key");
    }
    nc_test_assert(remove("sdl.event")==0,"acknowledge SDL event");
}
