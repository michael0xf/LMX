/* Headless PTY cell test. Link this client with the sources of libvterm. */
#define NC_GUI 1
#include "../port_frame.h"
#include <assert.h>
void nc_present(const NcFrame *f) { (void)f; }

int main(void) {
    VTerm *vt=vterm_new(3,12);
    assert(vt);
    vterm_set_utf8(vt,1);
    VTermScreen *screen=vterm_obtain_screen(vt);
    vterm_screen_reset(screen,1);
    VTermColor custom;
    vterm_color_rgb(&custom,42,71,198);
    vterm_state_set_palette_color(vterm_obtain_state(vt),1,&custom);
    const char *s="\033[31;48;2;20;21;22;4;9mA\033[7mB"
                  "\033[0;38;2;1;2;3me\xcc\x81\xe6\xbc\xa2\033[8mX";
    size_t sent=vterm_input_write(vt,s,strlen(s));
    assert(sent==strlen(s));
    vterm_screen_flush_damage(screen);
    nc_frame_begin(14,4,0);
    nc_vt_row(vt,0,2,3,6);
    NcCell *p=nc_frame.cells+2*14+3;
    assert(p[-1].role==40 && p[6].role==40);
    assert(p[0].fg==0x2a47c6 && p[0].bg==0x141516);
    assert(p[0].attrs==(NC_UNDERLINE|NC_STRIKE));
    assert(p[1].fg==p[0].bg && p[1].bg==p[0].fg);
    assert(p[2].fg==0x010203 && p[2].width==1 && p[2].len==3);
    assert(!memcmp(nc_frame.text+p[2].off,"e\xcc\x81",3));
    assert(p[3].width==2 && p[4].width==0 && !p[5].len);
    nc_vt_row(vt,0,1,10,12);
    p=nc_frame.cells+14+10;
    assert(p[2].len && p[3].width==1 && !p[3].len && p[4].role==40);
    nc_vt_row(vt,2,0,0,14);
    assert(p[2].bg==0x010180);
    assert(nc_frame.cells[0].fg==0x55ffff && nc_frame.cells[0].bg==0x010180);
    assert(nc_frame.cells[0].role==NC_VT && nc_frame.cells[11].role==NC_VT);
    assert(nc_frame.cells[12].role==3 && nc_frame.cells[13].role==3);
    vterm_free(vt);
    assert(nc_cell_ink(p,1).fg==0x2a47c6);
    nc_frame_line(1,10,1,46);
    assert(nc_cell_ink(p,1).fg==nc_ink(46,1).fg && p->attrs==0);
    nc_frame_finish(-1,-1);
    nc_frame_close();
    puts("PASS PTY colors, reverse, attributes, UTF-8 clusters, clipping and redraw");
    return 0;
}
