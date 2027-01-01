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

/* The presentation surface contains the overlay. The cached scene used
   for ordinary snapshots must stay unchanged throughout the animation. */
static unsigned nc_test_busy_pixel(SDL_Surface *surface,int i) {
    int r=nc_busy_radius(),d=(i&1)?(707*r+500)/1000:r;
    int x=ui.view.width/2+nc_busy_x(i)*d,y=ui.py/2+nc_busy_y(i)*d;
    if (surface==ui.canvas) x-=nc_view_origin();
    Uint8 red,green,blue;
    nc_test_assert(surface && SDL_ReadSurfacePixel(surface,x,y,&red,&green,&blue,NULL),
                   "read busy ring pixel");
    return ((unsigned)red<<16)|((unsigned)green<<8)|blue;
}
static int nc_test_busy_phase(void) {
    SDL_Surface *dest=SDL_GetWindowSurface(ui.window);
    unsigned pixels[8];
    for (int i=0;i<8;++i) pixels[i]=nc_test_busy_pixel(dest,i);
    for (int phase=0;phase<8;++phase) {
        int i=0;
        while (i<8 && pixels[i]==nc_busy_rgb(phase,i)) ++i;
        if (i==8) return phase;
    }
    return -1;
}
static void nc_test_busy(void) {
    unsigned before[8];
    SDL_Surface *dest=SDL_GetWindowSurface(ui.window);
    nc_test_assert(ui.busy==0 && dest && ui.canvas,"idle before busy ring");
    for (int i=0;i<8;++i) before[i]=nc_test_busy_pixel(dest,i);
    for (int phase=0;phase<8;++phase) {
        nc_gui_busy(phase);
        if (phase==4) nc_blit_window(dest,NULL,0);
        for (int i=0;i<8;++i) {
            nc_test_assert(nc_test_busy_pixel(dest,i)==nc_busy_rgb(phase,i),"busy ring phase");
            nc_test_assert(nc_test_busy_pixel(ui.canvas,i)==before[i],"busy ring changed scene");
        }
    }
    nc_gui_busy(-1);
    for (int i=0;i<8;++i)
        nc_test_assert(nc_test_busy_pixel(dest,i)==before[i],"busy ring left pixels behind");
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
    else if (!strncmp(command,"fling-clock ",12)) {
        unsigned long long ms;
        nc_test_assert(sscanf(command+12,"%llu",&ms)==1 && ms>=nc_fling_clock,
                       "monotonic test time for finger input");
        nc_fling_clock=ms;
    }
    else if (!strcmp(command,"busy")) nc_test_busy();
    else if (!strcmp(command,"busy-phase")) {
        FILE *out=fopen("sdl.busy","wb");
        nc_test_assert(out && fprintf(out,"%d\n",nc_test_busy_phase())>0 && fclose(out)==0,
                       "read busy ring phase");
    }
    else if (!strcmp(command,"portrait") || !strncmp(command,"resize ",7)) {
        int scale=nc_test_density(),w=540,h=860;
        if (command[0]=='r') nc_test_assert(
            sscanf(command+7,"%d %d",&w,&h)==2 && w>=300 && w<=2400 && h>=160 && h<=1800,
            "logical window bounds");
        nc_test_assert(SDL_SetWindowSize(ui.window,w*scale,h*scale),"test resize");
        SDL_SyncWindow(ui.window);
        SDL_Event e={0};
        e.type=SDL_EVENT_WINDOW_RESIZED;
        nc_test_assert(SDL_PushEvent(&e),"resize event");
    }
    else if (!strncmp(command,"columns ",8)) {
        ui.view.columns=SDL_clamp(atoi(command+8),32,512);
        SDL_Event e={0};
        e.type=SDL_EVENT_WINDOW_RESIZED;
        nc_test_assert(SDL_PushEvent(&e),"resize canvas");
    }
    else if (!strcmp(command,"viewport")) {
        SDL_Surface *dest=SDL_GetWindowSurface(ui.window);
        nc_test_assert(dest && SDL_SaveBMP(dest,"view.bmp"),"save window");
        FILE *out=fopen("view.txt","wb");
        nc_test_assert(out!=NULL,"view geometry");
        fprintf(out,"%d %d %d %d %d %d %d %d\n",ui.view.width,ui.view.height,
                ui.view.scroll,ui.view.bar,ui.px,ui.py,ui.cw,ui.ch);
        nc_test_assert(fclose(out)==0,"close view geometry");
    }
    else if (!strncmp(command,"mouse ",6)) {
        int x,y; char op[12]; SDL_Event e={0};
        nc_test_assert(sscanf(command+6,"%11s %d %d",op,&x,&y)==3,"physical mouse position");
        float fx=(x+0.5f)*ui.logicalW/ui.view.width,fy=(y+0.5f)*ui.logicalH/ui.view.height;
        if (!strcmp(op,"move")) {
            e.type=SDL_EVENT_MOUSE_MOTION;
            e.motion.x=fx; e.motion.y=fy; e.motion.state=SDL_BUTTON_LMASK;
        } else if (!strcmp(op,"left") || !strcmp(op,"right") || !strcmp(op,"wheel")) {
            e.type=SDL_EVENT_MOUSE_WHEEL;
            e.wheel.x=!strcmp(op,"left")?-1:!strcmp(op,"right")?1:0;
            e.wheel.y=e.wheel.x?0:-1;
            e.wheel.mouse_x=fx; e.wheel.mouse_y=fy;
        } else {
            e.type=!strcmp(op,"down")?SDL_EVENT_MOUSE_BUTTON_DOWN:SDL_EVENT_MOUSE_BUTTON_UP;
            e.button.button=SDL_BUTTON_LEFT; e.button.down=e.type==SDL_EVENT_MOUSE_BUTTON_DOWN;
            e.button.x=fx; e.button.y=fy;
        }
        nc_test_assert(SDL_PushEvent(&e),"physical mouse event");
    }
    else if (!strcmp(command,"snapshot")) {
        nc_test_assert(ui.canvas && SDL_SaveBMP(ui.canvas,"sdl.bmp"),"save keyboard frame");
    }
    else if (!strcmp(command,"layouts") || !strncmp(command,"layouts ",8)) {
        const char *list=command[7]?command+8:"ru pt gb fr";
        nc_test_assert(strlen(list)<sizeof nc_test_layouts,"layout fixtures");
        strcpy(nc_test_layouts,list);
        nc_key_invalidate();
        SDL_Event e={0};
        e.type=SDL_EVENT_KEYMAP_CHANGED;
        nc_test_assert(SDL_PushEvent(&e),"layout change");
    }
    else if (!strncmp(command,"setclip ",8)) {
        nc_test_assert(SDL_SetClipboardText(command+8),"set test clipboard");
    }
    else if (!strcmp(command,"clipboard")) {
        char *text=SDL_GetClipboardText();
        FILE *out=fopen("sdl.clipboard","wb");
        nc_test_assert(text && out && fputs(text,out)>=0 && fclose(out)==0,"read test clipboard");
        SDL_free(text);
    }
    else if (!strcmp(command,"keybounds")) {
        FILE *out=fopen("sdl.bounds","wb");
        nc_test_assert(out && ui.frame->keypad,"keyboard rectangle");
        fprintf(out,"%d %d %d %d %d %d %d %d\n",pad.x,pad.y,pad.w,pad.h,
                ui.cols,ui.rows,ui.cw,ui.ch);
        nc_test_assert(fclose(out)==0,"close keyboard rectangle");
    }
    else if (!strncmp(command,"select ",7)) {
        int x,y,u,v;
        nc_test_assert(sscanf(command+7,"%d %d %d %d",&x,&y,&u,&v)==4,"selection coordinates");
        SDL_Event e={0};
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN; e.button.button=SDL_BUTTON_LEFT;
        e.button.x=nc_window_x((x+0.5f)*ui.cw);
        e.button.y=nc_window_y((y+0.5f)*ui.ch);
        nc_test_assert(SDL_PushEvent(&e),"selection start");
        e.type=SDL_EVENT_MOUSE_MOTION; e.motion.state=SDL_BUTTON_LMASK;
        e.motion.x=nc_window_x((u+0.5f)*ui.cw);
        e.motion.y=nc_window_y((v+0.5f)*ui.ch);
        nc_test_assert(SDL_PushEvent(&e),"selection drag");
        e.type=SDL_EVENT_MOUSE_BUTTON_UP; e.button.button=SDL_BUTTON_LEFT;
        nc_test_assert(SDL_PushEvent(&e),"selection release");
    }
    else if (!strcmp(command,"innerbounds")) {
        FILE *out=fopen("sdl.inner","wb");
        nc_test_assert(out!=NULL,"divider rectangles");
        for (int i=NC_OUTER+1;i<NC_TRACKS;i++) {
            const NcGrip *g=&ui.tracks[i];
            if (g->visible)
                fprintf(out,"%d %d %d %d %d %d %d %d\n",(i-NC_OUTER-1)%NC_SPLITS+1,g->stacked,
                    g->first,g->span,g->box.x/ui.cw,g->box.y/ui.ch,g->box.w/ui.cw,g->box.h/ui.ch);
        }
        nc_test_assert(fclose(out)==0,"close divider rectangles");
    }
    else if (!strncmp(command,"divider ",8) || !strncmp(command,"inner ",6)) {
        const char *arg=command+8;
        int to=0,mode=NC_GRIP_DRAG,kind=0;
        if (*command=='i') {
            kind=command[6]-'0';
            nc_test_assert(kind>0 && kind<=NC_SPLITS && command[7]==' ',"divider kind");
        }
        if (!strcmp(arg,"reset")) mode=NC_GRIP_RESET;
        else if (!strncmp(arg,"hold ",5)) { mode=NC_GRIP_HOLD; arg+=5; }
        else if (!strncmp(arg,"release ",8)) { mode=NC_GRIP_RELEASE; arg+=8; }
        nc_test_assert(mode==NC_GRIP_RESET || (sscanf(arg,"%d",&to)==1 && to>0 &&
                       (kind || to<(ui.stacked ? ui.rows-5 : ui.cols))),"divider target");
        if (kind) nc_test_inner(kind,to,mode);
        else nc_test_divider(to,mode);
    }
    else if (!strcmp(command,"keylabels")) {
        FILE *keys=fopen("sdl.keys","wb");
        nc_test_assert(keys!=NULL,"key list");
        if (ui.frame->keypad) for (int i=0;i<pad.n;i++) {
            NcFace *b=&pad.face[i];
            fprintf(keys,"%d %d %d %d %d %s\n",b->row,b->col,b->x,b->y,pad.r,b->label);
        }
        nc_test_assert(fclose(keys)==0,"close key list");
    }
    else if (!strncmp(command,"finger ",7)) {
        int x,y;
        char op[12];
        nc_test_assert(sscanf(command+7,"%11s %d %d",op,&x,&y)==3 &&
                       x>=0 && x<ui.view.width && y>=0 && y<ui.view.height,"finger position");
        SDL_Event e={0};
        if (!strcmp(op,"down")) e.type=SDL_EVENT_FINGER_DOWN;
        if (!strcmp(op,"move")) e.type=SDL_EVENT_FINGER_MOTION;
        if (!strcmp(op,"up")) e.type=SDL_EVENT_FINGER_UP;
        if (!strcmp(op,"cancel")) e.type=SDL_EVENT_FINGER_CANCELED;
        e.tfinger.touchID=1; e.tfinger.fingerID=1;
        e.tfinger.x=(float)x/(ui.view.width-1); e.tfinger.y=(float)y/(ui.view.height-1);
        nc_test_assert(e.type && SDL_PushEvent(&e),"send finger event");
    }
    else if (!strncmp(command,"tap ",4) || !strncmp(command,"righttap ",9) || !strncmp(command,"tapkey ",7) ||
             !strncmp(command,"pixel ",6)) {
        int x=-1,y=-1;
        int right=!strncmp(command,"righttap ",9);
        if (right || !strncmp(command,"tap ",4)) {
            int col,row;
            nc_test_assert(sscanf(command+(right?9:4),"%d %d",&col,&row)==2 && col>=0 && col<ui.cols &&
                           row>=0 && row<ui.rows,"tap inside a visible cell");
            x=col*ui.cw+ui.cw/2; y=row*ui.ch+ui.ch/2;
        } else if (!strncmp(command,"tapkey ",7)) {
            int row,col;
            nc_test_assert(ui.frame->keypad && sscanf(command+7,"%d %d",&row,&col)==2,"key address");
            for (int i=0;i<pad.n;i++) if (pad.face[i].row==row && pad.face[i].col==col) {
                x=pad.face[i].x; y=pad.face[i].y;
            }
        } else nc_test_assert(sscanf(command+6,"%d %d",&x,&y)==2,"pixel position");
        nc_test_assert(x>=0 && x<ui.px && y>=0 && y<ui.py,"tap inside window");
        SDL_Event e={0};
        e.type=SDL_EVENT_MOUSE_BUTTON_DOWN;
        e.button.button=right?SDL_BUTTON_RIGHT:SDL_BUTTON_LEFT;
        e.button.x=nc_window_x((x+0.5f));
        e.button.y=nc_window_y((y+0.5f));
        nc_test_assert(SDL_PushEvent(&e),"tap key");
        e.type=SDL_EVENT_MOUSE_BUTTON_UP;
        nc_test_assert(SDL_PushEvent(&e),"release key");
    }
    else if (!strcmp(command,"image")) {
        const NcFrame *f=ui.frame;
        SDL_Surface *s=SDL_GetWindowSurface(ui.window);
        nc_test_assert(s && f->imageY==2 && f->imageWidth>0 && f->imageHeight>0,
                       "image between two document lines");
        int x=(f->imageX+f->imageWidth/2)*ui.cw+nc_view_origin(),y=(f->imageY+f->imageHeight/2)*ui.ch;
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
        if (!strncmp(name,"Shift+",6)) { e.key.mod|=SDL_KMOD_LSHIFT; name+=6; }
        if (!strncmp(name,"Ctrl+",5)) { e.key.mod|=SDL_KMOD_LCTRL; name+=5; }
        if (!strncmp(name,"Shift+",6)) { e.key.mod|=SDL_KMOD_LSHIFT; name+=6; }
        if (!strncmp(name,"Alt+",4)) { e.key.mod=SDL_KMOD_LALT; name+=4; }
        if (!strcmp(name,"Fα")) e.key.scancode=SDL_SCANCODE_F10;
        else if (!strcmp(name,"Fβ")) e.key.scancode=SDL_SCANCODE_F11;
        else if (!strcmp(name,"Fγ")) e.key.scancode=SDL_SCANCODE_F12;
        else e.key.scancode=SDL_GetScancodeFromName(name);
        e.key.key=SDL_GetKeyFromScancode(e.key.scancode,SDL_KMOD_NONE,false);
        nc_test_assert(e.key.scancode && e.key.key && SDL_PushEvent(&e),"Mix key");
    }
    nc_test_assert(remove("sdl.event")==0,"acknowledge SDL event");
}
