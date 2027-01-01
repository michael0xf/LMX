void nc_present(const NcFrame *f);
/* Keep the command and caret together on the same physical screen as
   the active panel or keyboard. Do not chase intermediate glide frames. */
int nc_gui_prompt_span(int pane,int *width,int keypad) {
    if (ui.cw<=0 || !nc_view_limit()) return 0;
    int x=ui.keyboard && keypad && pad.n ? pad.x-ui.cw : pane*ui.cw;
    int start=SDL_clamp(x,0,nc_view_limit());
    int left=(start+ui.cw-1)/ui.cw;
    int cells=(start+ui.view.width)/ui.cw-left;
    if (cells<4 || left+cells>*width) return 0;
    *width=cells;
    return left;
}
/* Follow changes of focus once, leaving manual scrolling alone afterwards. */
static void nc_follow(const NcFrame *f,Uint64 now) {
    if (f->failed) return;
    int keys=ui.keyboard && f->keypad && pad.n;
    int x=-1;
    for (int i=0;i<f->paneCount;i++)
        if (f->panes[i].active) x=f->panes[i].x*ui.cw;
    if (keys) x=SDL_max(0,pad.x-ui.cw);
    else if (f->dialog.w) x=SDL_max(0,f->dialog.x*ui.cw-(ui.view.width-f->dialog.w*ui.cw)/2);
    if (x<0 || (glide.last==x && glide.keyboard==keys)) return;
    glide.last=x; glide.keyboard=keys;
    glide.from=ui.view.scroll;
    glide.to=SDL_min(x,nc_view_limit());
    glide.start=now;
    glide.active=glide.from!=glide.to && !ui.view.drag;
}
typedef struct { Uint64 start; unsigned hash; int x,y,w,travel,offset; } NcCaptionMotion;
static NcCaptionMotion captions[2];
static Uint64 captionDue;
static int nc_caption_offset(int distance,Uint64 elapsed,int cw) {
    if (!distance) return 0;
    Uint64 duration=(Uint64)SDL_abs(distance)*1000/(4*cw)+1;
    Uint64 half=duration+800,phase=elapsed%(2*half);
    Uint64 t=phase%half;
    int dx=t<800?0:(int)((int64_t)distance*(int64_t)(t-800)/(int64_t)duration);
    return phase<half?distance-dx:dx;
}
static void nc_caption_update(const NcFrame *f,Uint64 now) {
    captionDue=0;
    for (int i=0;i<2;i++) {
        NcCaptionMotion *m=&captions[i];
        int x=0,y=0,w=0,span=0;
        unsigned hash=0;
        if (!f->failed && i<f->captionCount && !f->dialog.w && !ui.select) {
            x=f->captions[i].x*ui.cw; y=f->captions[i].y*ui.ch;
            w=f->captions[i].w*ui.cw;
            const char *s=f->captions[i].name;
            while (*s) {
                Uint32 cp=SDL_StepUTF8(&s,NULL);
                hash=hash*33u+cp;
                int width=vterm_unicode_width(cp);
                span+=(width<0?1:width)*ui.cw;
            }
        }
        int changed=m->hash!=hash || x!=m->x || y!=m->y || w!=m->w || m->travel!=w-span;
        if (changed) {
            if (m->w && m->x+m->w<=ui.px && m->y+ui.ch<=ui.py)
                nc_damage_add(m->x,m->y,m->w,ui.ch);
            *m=(NcCaptionMotion){now,hash,x,y,w,w-span,0};
        }
        if (!w) continue;
        int offset=nc_caption_offset(m->travel,now-m->start,ui.cw);
        if (changed || offset!=m->offset) nc_damage_add(x,y,w,ui.ch);
        m->offset=offset;
        if (m->travel) captionDue=now+32;
    }
}
static void nc_caption_draw(const NcFrame *f) {
    for (int i=0;i<2;i++) {
        NcCaptionMotion m=captions[i];
        if (!m.w || !nc_visible(m.x,m.y,m.w,ui.ch)) continue;
        int x=m.x+m.offset,right=m.x+m.w;
        const char *s=f->captions[i].name;
        unsigned fg=nc_pixel(nc_ink(40,f->light).fg);
        while (*s && x<right) {
            const char *first=s;
            int width=vterm_unicode_width(SDL_StepUTF8(&s,NULL));
            int w=(width<1?1:width)*ui.cw;
            while (*s) {
                const char *next=s;
                if (vterm_unicode_width(SDL_StepUTF8(&next,NULL))) break;
                s=next;
            }
            if (x>=m.x && x+w<=right) nc_draw(x,m.y,w,first,(int)(s-first),fg);
            else if (x+w>m.x) {
                /* Clip a partial glyph without touching the icon or size. */
                unsigned *buf=calloc((size_t)w*ui.ch,sizeof *buf);
                if (buf) {
                    nc_font_draw(ui.font,first,(int)(s-first),buf,w,w,ui.ch,fg);
                    for (int r=0;r<ui.ch;r++) {
                        unsigned *row=(unsigned *)ui.canvas->pixels+(m.y+r)*(ui.canvas->pitch/4);
                        for (int j=SDL_max(x,m.x);j<SDL_min(x+w,right);j++)
                            if (buf[r*w+j-x]) row[j]=buf[r*w+j-x];
                    }
                    free(buf);
                }
            }
            x+=w;
        }
    }
}
static void nc_motion_tick(int *wait) {
    Uint64 now=SDL_GetTicks();
    if (glide.active) {
        double t=SDL_min(1.0,(now-glide.start)/250.0);
        nc_view_move((int)(glide.from+(glide.to-glide.from)*t*(2-t)+0.5),0);
        if (t>=1) glide.active=0;
    }
    if (captionDue && now>=captionDue && ui.frame && ui.frame->cols==ui.cols && ui.frame->rows==ui.rows)
        nc_present(ui.frame);
    int limit=glide.active?16:captionDue?32:0;
    if (limit && (*wait<0 || *wait>limit)) *wait=limit;
}
