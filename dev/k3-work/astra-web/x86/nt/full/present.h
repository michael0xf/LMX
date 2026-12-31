#include "display.h"
static void nc_present(const NcFrame *frame) {
    size_t count=(size_t)frame->cols*frame->rows;
    NtCell *cells=malloc(count*sizeof(*cells));
    if(!cells) return;
    for(size_t i=0;i<count;i++){
        const NcCell *src=frame->cells+i;
        NcInk ink=nc_ink(nc_nav_ink(src),frame->light);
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
    nt_show(cells,frame->cols,frame->rows,frame->x,frame->y);
    free(cells);
}
