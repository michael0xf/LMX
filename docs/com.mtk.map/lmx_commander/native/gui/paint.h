#ifndef NC_GUI_PAINT_H
#define NC_GUI_PAINT_H
static void nc_paint_reset_input(void) { ui.press=ui.select=0; }
#define NC_PAINT_SOURCE photo.shown
#define NC_PAINT_START 0
#define NC_PAINT_PLAY "   ▶"
#define NC_PAINT_TICKS() SDL_GetTicks()
#define NC_PAINT_GIF nc_gif_write
#include "paint_core.h"

static void nc_blit_paint(const NcFrame *f) {
    if (!brush.image.data || !f->imageHeight || f->rows!=ui.rows || f->cols!=ui.cols) return;
    NcViewport r={f->imageX*ui.cw,f->imageY*ui.ch,f->imageWidth*ui.cw,f->imageHeight*ui.ch};
    if (r.w<8 || r.y<0 || r.y+r.h>ui.py) return;
    nc_draw_paint(nc_sdl_pixels(),r);
}
/* Return a redraw event to the regular Commander loop. Only pixels inside
   one valid viewport can be sampled. Crossing the gutter ends a stroke. */
static int nc_paint_mouse(const SDL_Event *e,int *col,int *row) {
    int down=e->type==SDL_EVENT_MOUSE_BUTTON_DOWN;
    int motion=e->type==SDL_EVENT_MOUSE_MOTION;
    int wheel=e->type==SDL_EVENT_MOUSE_WHEEL;
    if (e->type==SDL_EVENT_MOUSE_BUTTON_UP) return nc_paint_pointer(0,0,NC_POINT_RELEASE,0,0);
    float fx=motion?e->motion.x:wheel?e->wheel.mouse_x:e->button.x;
    float fy=motion?e->motion.y:wheel?e->wheel.mouse_y:e->button.y;
    int x=(int)(fx*ui.px/ui.logicalW),y=(int)(fy*ui.py/ui.logicalH);
    *col=x/ui.cw; *row=y/ui.ch;
    if (down && e->button.button==SDL_BUTTON_LEFT && (!ui.frame || !ui.frame->imageHeight ||
            *col<ui.frame->imageX || *col>=ui.frame->imageX+ui.frame->imageWidth ||
            *row>=ui.frame->imageY+ui.frame->imageHeight)) return 1202;
    if (!brush.image.data || !ui.frame || !ui.frame->imageHeight) return 0;
    if (down && e->button.button==SDL_BUTTON_LEFT && *row<ui.frame->imageY) return 1202;
    int action=NC_POINT_MOVE,dy=0;
    if (wheel) {
        float delta=e->wheel.direction==SDL_MOUSEWHEEL_FLIPPED?-e->wheel.y:e->wheel.y;
        action=NC_POINT_WHEEL;
        dy=(delta>0)-(delta<0);
    } else if (down) {
        if (e->button.button==SDL_BUTTON_LEFT) action=NC_POINT_DRAW;
        else if (e->button.button==SDL_BUTTON_RIGHT) action=NC_POINT_PICK;
        else if (e->button.button==SDL_BUTTON_MIDDLE) action=NC_POINT_PAN;
        else return 0;
    }
    int result=nc_paint_pointer(x,y,action,motion && (e->motion.state&SDL_BUTTON_LMASK),dy);
    return result<0?0:result;
}
#endif
