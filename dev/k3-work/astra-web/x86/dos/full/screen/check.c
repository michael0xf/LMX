/* Exercise the original NcFrame, navigation and keyboard code. */
#include "port_console.h"
#include <port_keyboard.h>
#include <dpmi.h>
#include <pc.h>
#define TEST(pred) do { if (!(pred)) { nc_restore(); printf("screen check failed at %d\n",__LINE__); return 1; } } while (0)

static void label(int y,int x,int w,int ink,const char *s) {
    if (!nc_frame_line(y,x,w,ink)) return;
    while (*s && w>0) {
        NcRune u;
        size_t n=nc_decode(&u,s,4,NULL);
        if (n>4) break;
        int cells=nc_width(u);
        if (cells<0 || cells>w) break;
        nc_frame_glyph(s,n,cells);
        w-=cells;
        s+=n;
    }
}
static int key(unsigned scan) {
    __dpmi_regs r={0};
    r.h.ah=5;
    r.x.cx=scan;
    if (__dpmi_int(0x16,&r) || r.h.al) return -1;
    char input[8]={0}; int x=0,y=0;
    return nc_event(250,input,&x,&y);
}
int main(int argc,char **argv) {
    (void)argv;
    const NcRune points[]={0x41,0xe7,0x410,0x451,0x10348,0x10ffff};
    for (unsigned i=0;i<sizeof points/sizeof *points;i++) {
        char text[4]; NcRune got;
        size_t len=nc_encode(text,points[i],NULL);
        TEST(len<=4 && nc_decode(&got,text,len,NULL)==len && got==points[i]);
        if (len>1) TEST(nc_decode(&got,text,len-1,NULL)>4);
    }
    NcRune got;
    TEST(nc_decode(&got,"\300\200",2,NULL)>4);
    TEST(nc_decode(&got,"\355\240\200",3,NULL)>4);
    TEST(nc_encode(NULL,0x110000,NULL)>4);
    TEST(nc_lower(0x401)==0x451 && nc_upper(0x451)==0x401);
    TEST(nc_width(0x301)==0 && nc_width(0x410)==1);
    TEST(nc_width(0x4f60)==2 && nc_width(0x0d)<0);
    nc_table_publish("Таблица\n1\t2");
    TEST(nc_dos_clip && nc_table_clipboard(nc_dos_clip)==1815);
    TEST(!strcmp(nc_table_paste,"Таблица\n1\t2"));
    nc_table_drop();
    TEST(!nc_table_paste && !strcmp(nc_dos_clip,"Таблица\n1\t2"));
    int w,h,oldW=ScreenCols(),oldH=ScreenRows();
    unsigned char before[80*25*2],after[80*25*2];
    TEST(oldW==80 && oldH==25);
    ScreenRetrieve(before);
    TEST(nc_capture());
    TEST(nc_geometry(&w,&h) && w>=80 && h>=25);
    nc_frame_begin(w,h,0);
    label(0,0,w,1," LMX Commander      Applications        Processes                  Options");
    label(1,0,w,0," > ");
    label(3,2,26,0,"╔════════════════════════╗");
    label(4,2,26,3,"║   Тест клавиатуры      ║");
    label(5,2,26,0,"╚════════════════════════╝");
    label(6,2,26,41,"Кириллица  Ёжик ёлка");
    label(7,2,26,44,"Fα  Fβ  Fγ  αΩ ƒx ↵  ρσφωπ");
    label(8,2,26,NC_NAV+1,"⇞  ↑⌕  Поиск  ⌕↓  ⇟");
    label(9,2,26,3,"Один  Два  Три");
    label(10,2,26,0,"Съешь ещё этих мягких");
    label(11,2,26,0,"французских булок, да");
    label(12,2,26,0,"выпей чаю.");
    label(h-1,0,w,1," F1 Help    F2 Drives     F3 View     F4 Edit     F5 Copy     F6 Move");
    TEST(nc_nav_hit(2,8)==1541);
    TEST(nc_terminal_key_hit(2,8)==1202);
    TEST(nc_math_region(31,3,w-32,h-6,1)==1);
    for (int i=-90;i<90;i++) {
        double x=i/100.0,u=(i+1)/100.0;
        nc_math_line(x,2*x*x-0.8,u,2*u*u-0.8,0x55ffff);
        if (!(i%15)) nc_math_dot(x,2*x*x-0.8,10,0xffff55);
    }
    nc_math_line(-1,0,1,0,0xaaaaaa);
    nc_math_line(0,-1,0,1,0xaaaaaa);
    TEST(nc_picture_name("CAT.JPG") && nc_picture_name("cat.gif"));
    TEST(!nc_picture_name("README.TXT"));
    TEST(nc_paint_begin(1) && nc_paint_ready());
    TEST(nc_paint_resize(16,16,1,0,4));
    nc_paint_ink(255,0,0,255);
    TEST(nc_paint_put() && nc_paint_dirty() && nc_paint_undo());
    for (int i=0;i<7;i++) {
        nc_paint_move(-1,-1);
        TEST(nc_paint_put());
    }
    nc_paint_strip(1);
    TEST(nc_paint_duplicate() && nc_paint_frames()==2);
    TEST(nc_paint_delay(25));
    int bytes=nc_paint_encode("t.gif");
    TEST(bytes>6 && !memcmp(nc_paint_data(),"GIF",3));
    void *image=malloc(bytes);
    TEST(image);
    memcpy(image,nc_paint_data(),bytes);
    nc_paint_end();
    nc_picture_memory(image,bytes);
    TEST(nc_picture_ready() && nc_paint_begin(0) && nc_paint_ready());
    TEST(nc_paint_frames()==2 && nc_paint_seek(1,0) && nc_paint_delay(-1)==25);
    TEST(nc_paint_remove());
    nc_picture_rect(3,14,24,h-16);
    nc_frame_finish(1,3);
    bytes=nc_paint_encode("t.png");
    TEST(bytes>8);
    image=malloc(bytes);
    TEST(image);
    memcpy(image,nc_paint_data(),bytes);
    nc_paint_end();
    nc_picture_memory(image,bytes);
    TEST(nc_picture_ready() && strstr(nc_picture_status(),"16 x 16"));
    TEST(nc_math_region(31,3,w-32,h-6,0)==0);
    nc_picture_rect(3,14,24,h-16);
    nc_frame_finish(1,3);
    TEST(!nc_frame.failed);
    TEST(nc_wheel_key(120)==1203 && nc_wheel_key(-1)==1204 && !nc_wheel_key(0));
    NcBusyCell dots[8];
    TEST(nc_busy_cells(2,w,h,dots)==8 && dots[2].ink==0xffffff);
    TEST(dots[2].x==w/2+2 && dots[2].y==h/2);
    TEST(!nc_busy_cells(-1,w,h,dots) && !nc_busy_cells(1,5,3,dots));
    NcCell middle=nc_frame.cells[(h/2)*w+w/2+2];
    nc_busy_phase(2);
    nc_busy_phase(3);
    nc_busy_phase(-1);
    TEST(!memcmp(&middle,&nc_frame.cells[(h/2)*w+w/2+2],sizeof middle));
    if (argc>1) {
        char text[8]; int x,y,k;
        do { k=nc_event(50,text,&x,&y); } while (k!=27 && k!=-1);
    } else {
        TEST(key(0x0f09)==9);
        TEST(key(0x3b00)==1001);
        TEST(key(0x8500)==1011);
        TEST(key(0x8600)==1012);
        TEST(key(0x9400)==1511);
        TEST(key(0x1c0a)==1533);
        TEST(key(0x2e03)==3);
        TEST(key(0x2f16)==1815);
    }
    TEST(nc_paint_begin(0) && nc_paint_ready());
    TEST(nc_paint_put() && nc_paint_dirty());
    nc_restore();
    TEST(ScreenCols()==oldW && ScreenRows()==oldH);
    ScreenRetrieve(after);
    TEST(!memcmp(before,after,sizeof after));
    TEST(nc_capture());
    TEST(nc_picture_ready() && nc_paint_ready() && nc_paint_dirty());
    TEST(nc_paint_undo());
    TEST(nc_math_region(31,3,w-32,h-6,0)==0);
    nc_picture_rect(3,14,24,h-16);
    nc_frame_finish(-1,-1);
    nc_paint_end();
    nc_picture_close();
    nc_math_close();
    nc_restore();
    nc_frame_close();
    free(nc_dos_clip);
    nc_table_drop();
    printf("LMX DOS screen %dx%d frame, UTF-8, clipboard, input, Math, Paint, GIF, PNG, restore PASS\n",w,h);
    return 0;
}
