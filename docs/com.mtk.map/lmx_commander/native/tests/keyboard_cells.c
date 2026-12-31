/* Terminal geometry test. Run as part of terminal-linux.sh or compile with
   cc -std=c99 -I. tests/keyboard_cells.c -o /tmp/keyboard-cells in native/. */
#define _GNU_SOURCE
#define NC_TERM_KEYBOARD 1
#include <assert.h>
#include <locale.h>
#include "port_keyboard.h"

static void exercise(int width,int height,int slot) {
    static const int count[]={11,13,12,13,12,13,9};
    static const char *const top[]={"Esc","⇄","AI+","US","αΩ","RU","ƒx","#+=","2nd","⌫","Del"};
    static const char *const fn[]={"F1","F2","F3","F4","F5","F6","F7","F8","F9","Fα","Fβ","Fγ","⇪"};
    static const char *const bottom[]={"Ctrl","Alt","←","→","␣","Fn","↑","↓","↵"};
    int x=1,y=2,w=width,h=height;
    nc_frame_begin(w+4,h+5,0);
    nc_keyboard_active(1);
    int rows=height/2;
    if (rows<7) rows=height==9?6:7;
    if (!nc_keyboard_begin(0,&x,&y,&w,&h,slot?y+height-rows:0)) {
        assert(height==9 && width<32);
        return;
    }
    assert(nc_pad.h==rows && nc_pad.y==2+height-rows);
    assert(slot ? h==height : h>=2 && h+rows+1==height);
    for (int r=0;r<7;r++) for (int c=0;c<count[r];c++) {
        const char *label=nc_eng_label(r,c,1,1);
        char digit[2]={0};
        if (r==2 && c<10) {
            assert(!*label);
            digit[0]="1234567890"[c];
            label=digit;
        }
        if (r==0) label=top[c];
        else if (r==1) label=fn[c];
        else if (r==6) label=bottom[c];
        else if (!*label) label=r==3?"Tab":r==4?"Ins":c?"`":"⇧";
        nc_keycap(r,c,c%3?4:48,label);
    }
    nc_key_commit(0,0);
    assert(!nc_frame.failed);
    for (int r=0;r<7;r++) for (int c=0;c<count[r];c++) {
        NcTermKey *k=&nc_pad.keys[r][c];
        assert(k->w>=1 && k->x>=1 && k->x+k->w<=width+1);
        assert(k->y>=2 && k->y<height+2);
        char text[32]={0};
        size_t len=0;
        for (int j=0;j<k->w;j++) {
            assert(nc_terminal_key_hit(k->x+j,k->y)==1600+r*16+c);
            NcCell *cell=&nc_frame.cells[k->y*nc_frame.cols+k->x+j];
            if (!cell->len) continue;
            assert(len+cell->len<sizeof text);
            memcpy(text+len,nc_frame.text+cell->off,cell->len);
            len+=cell->len;
        }
        assert(len && text[strspn(text," ")]!=0);
        if (r==1 && c>=9 && c<12 && width>=16) assert(strstr(text,fn[c]));
        if (r==2 && c<10) assert(strchr(text,"1234567890"[c]));
        const char *p=text;
        while (*p) assert(nc_map_step(&p)!=0xfffd);
    }
    if (height>=100 && width>=64) {
        NcTermKey *row=nc_pad.keys[3];
        int shift=row[1].y-row[0].y;
        assert(shift==2);
        for (int c=0;c<count[3];c++)
            assert(row[c].y==row[0].y+(c%2)*shift);
    }
    /* Substitute single-letter captions everywhere and leave some of
       the sheet commands vacant. Neither may move any other slot. */
    NcTermKey previous[7][13];
    memcpy(previous,nc_pad.keys,sizeof previous);
    x=1; y=2; w=width; h=height;
    nc_frame_begin(w+4,h+5,0);
    assert(nc_keyboard_begin(0,&x,&y,&w,&h,slot?y+height-rows:0));
    for (int r=0;r<7;r++) for (int c=0;c<count[r];c++) {
        if (nc_eng_command(r,c)>=0) continue;
        nc_keycap(r,c,48,r==1?fn[c]:"x");
    }
    nc_key_commit(0,0);
    for (int r=0;r<7;r++) for (int c=0;c<count[r];c++) {
        NcTermKey *saved=&previous[r][c],*current=&nc_pad.keys[r][c];
        assert(current->x==saved->x && current->y==saved->y && current->w==saved->w);
        int hit=nc_terminal_key_hit(current->x,current->y);
        assert(hit==(current->role?1600+r*16+c:0));
    }
    nc_keyboard_active(0);
    assert(nc_terminal_key_hit(1,2)==1202);
}

int main(void) {
    setlocale(LC_CTYPE,"C.UTF-8");
    nc_plain=1;
    assert(!nc_key_available());
    nc_plain=0;
    assert(nc_key_available());
    for (int width=13;width<=92;width++)
        for (int height=9;height<=24;height++)
            for (int slot=0;slot<2;slot++)
                exercise(width,height,slot);
    for (int slot=0;slot<2;slot++) {
        exercise(64,100,slot);
        exercise(16,100,slot); /* Tall and narrow, with compact captions. */
    }
    nc_frame_close();
    puts("PASS 2564 terminal keyboard geometries, UTF-8 labels and matching hit regions.");
    return 0;
}
