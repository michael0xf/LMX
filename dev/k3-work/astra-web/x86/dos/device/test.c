/* Run only in the private DOS drive set up by check.sh. */
#include <assert.h>
#include "panel_device.c"

static void file_tests(void) {
    char root[PATH_MAX]="D:/LMX/PANELS";
    parent(root);
    assert(!strcmp(root,"D:/LMX"));
    parent(root);
    assert(!strcmp(root,"D:/"));
    parent(root);
    assert(!*root);

    int fd=open("SOURCE.TXT",O_WRONLY|O_EXCL|O_CREAT|O_BINARY,0666);
    assert(fd>=0);
    unsigned char data[9000]={0,'a',0x1a,13,10};
    data[8999]=255;
    assert(write(fd,data,sizeof data)==sizeof data && !close(fd));
    assert(!transfer("SOURCE.TXT","SOURCE.TXT",1));
    assert(transfer("SOURCE.TXT","COPY.TXT",0));
    assert(!transfer("SOURCE.TXT","COPY.TXT",1));
    assert(transfer("SOURCE.TXT","MOVED.TXT",1));
    assert(access("SOURCE.TXT",F_OK)!=0);
    const char *files[]={"COPY.TXT","MOVED.TXT"};
    for (int i=0;i<2;++i) {
        unsigned char buf[sizeof data];
        fd=open(files[i],O_RDONLY|O_BINARY);
        assert(fd>=0 && read(fd,buf,sizeof buf)==sizeof buf);
        assert(!memcmp(buf,data,sizeof buf) && read(fd,buf,1)==0);
        assert(!close(fd) && !unlink(files[i]));
    }
    ui.note[0]=0;
    FILE *f=fopen("INPUT.TXT","wb+");
    assert(f);
    const unsigned char sample[]={0xef,0xbb,0xbf,0xd0,0x90,0xd1,0x8f,0xe2,0x95,0x90,
                                  0xed,0xa0,0x80,0xf4,0x90,0x80,0x80};
    assert(fwrite(sample,1,sizeof sample,f)==sizeof sample);
    rewind(f);
    long start;
    assert(encoding(f,&start)>0 && start==3 && !fseek(f,start,SEEK_SET));
    assert(oem(scalar(f),866)==128 && oem(scalar(f),866)==239);
    assert(oem(scalar(f),437)==205);
    assert(scalar(f)==-2 && scalar(f)==-2);
    assert(!fclose(f) && !unlink("INPUT.TXT"));
}

static void mouse_tests(void) {
    int side=-1,index=-1;
    assert(mouse.available);
    __dpmi_regs r={0};
    r.x.ax=4;
    r.x.cx=8;
    r.x.dx=24;
    assert(!__dpmi_int(0x33,&r));
    mouse_poll(&side,&index);
    assert(mouse.x==1 && mouse.y==3);
    assert(hit(1,3,1,1,&side,&index)==15 && side==0 && index==0);
    assert(hit(1,3,1,2,&side,&index)==-1); /* held */
    assert(hit(1,3,0,3,&side,&index)==-1);
    assert(hit(1,3,1,4,&side,&index)==16);
    hit(1,3,0,5,&side,&index);
    assert(hit(ui.cols/2+1,3,1,6,&side,&index)==15 && side==1 && index==0);
    hit(1,3,0,7,&side,&index);
    int count=ui.folder[0].n;
    ui.folder[0].n=panel_rows()+6;
    ui.folder[0].top=3;
    assert(hit(ui.cols/4+1,4,1,8,&side,&index)==15 && side==0 && index==panel_rows()+4);
    ui.folder[0].top=0;
    ui.folder[0].n=count;
    mouse.shown=mouse.down=0;
}

int main(int argc,char **argv) {
    file_tests();
    assert(panel_open());
    assert(panel_list(0,-1)>0 && panel_list(1,-3)>0);
    assert(!ui.folder[1].path[0]);
    if (mouse.available || argc!=2 || strcmp(argv[1],"no-mouse")) mouse_tests();
    int side=0;
    for (int frame=0;frame<5;++frame) {
        panel_begin(side);
        panel_draw(0,0,0);
        panel_draw(1,0,0);
        panel_end();
        int selected,index,action=panel_event(&selected,&index);
        if (action==9) side=1-side;
        else if (action==10) assert(panel_list(side,0)>0 && ui.folder[side].path[0]);
        else if (action==11) assert(panel_list(side,-2)>0 && !ui.folder[side].path[0]);
        else assert(action==18 && frame==4);
    }
    panel_close();
    assert(!access("PANEL.OK",F_OK));
    puts("DOS device OK");
    return 0;
}
