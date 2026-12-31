#include "gui/port_vterm.h"
#include "display.h"
static int nt_phase=-1;
static void nc_present(const NcFrame *frame) {
    size_t count=(size_t)frame->cols*frame->rows;
    NtCell *cells=malloc(count*sizeof(*cells));
    if(!cells) return;
    for(size_t i=0;i<count;i++){
        const NcCell *src=frame->cells+i;
        int role=nc_nav_ink(src);
        NcInk ink=role==NC_VT ? nc_cell_ink(src,frame->light) : nc_ink(role,frame->light);
        WCHAR text[16];
        WCHAR ch=L' ';
        if(src->len && src->width){
            const char *s=frame->text+src->off;
            if((unsigned char)*s<128) ch=(unsigned char)*s;
            else if(MultiByteToWideChar(CP_UTF8,0,s,src->len,text,16)>0 &&
                    (text[0]<0xd800 || text[0]>0xdfff)) ch=text[0];
            else ch=0xfffd;
        }
        cells[i]=(NtCell){ch<32 ? L' ':ch, ink.fg, ink.bg};
    }
    NcBusyCell dots[8];
    int count_busy=nc_busy_cells(nt_phase,frame->cols,frame->rows,dots);
    for (int i=0;i<count_busy;i++)
        cells[dots[i].y*frame->cols+dots[i].x]=(NtCell){0x25cf,dots[i].ink,NC_BLUE};
    nt_show(cells,frame->cols,frame->rows,frame->x,frame->y);
    free(cells);
}
static void nc_device_busy(int phase) {
    nt_phase=phase;
    nc_present(&nc_frame);
}
