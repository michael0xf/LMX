#include "sb.h"
#include "player.h"
#define TEST(x) do { if (!(x)) {printf("failed %d [%d %u %u %u %d %d]\n",__LINE__,nc_sb_configured(),sb_irq.sent,sb_irq.queued,sb_irq.flight,sb_irq.failed,sb.vector); return 1;} }while(0)
int main(int argc,char **argv) {
    putenv("BLASTER=A220 I5 D2 T6");
    TEST(!nc_sb_configured() && !nc_sb_device(44100,2));
    putenv("BLASTER=A220 I5 D1 T6");
    if (argc>1 && *argv[1]=='7') putenv("BLASTER=A220 I7 D1 T6");
    TEST(nc_sb_configured());
    void *s=nc_sb_device(44100,2);
    TEST(s && nc_sb_alive(s));
    static float pcm[2*4096];
    int count=0;
    while (count<16*4096) {
        TEST(nc_sb_alive(s));
        int n=nc_sb_room(s);
        if (n<4096) continue;
        for (int i=0;i<n;i++,count++) pcm[i*2]=pcm[i*2+1]=(count%100-50)/90.0f;
        TEST(nc_sb_push(s,pcm,n,0.6));
    }
    while (nc_sb_pending(s)) TEST(nc_sb_alive(s));
    TEST(sb_irq.sent==32768);
    nc_sb_stop(s);
    int fd=open("test.mp3",O_RDONLY|O_BINARY);
    if (fd>=0) {
        void *p=nc_sb_open(fd);
        close(fd);
        TEST(p && nc_sb_milliseconds(p,1)>1800);
        TEST(!nc_sb_pause(p));
        TEST(!nc_sb_seek(p,1200));
        TEST(nc_sb_milliseconds(p,0)==1200);
        TEST(!nc_sb_start(p));
        while (!nc_sb_at_end(p)) {}
        TEST(nc_sb_milliseconds(p,0)>1800);
        nc_sb_close(p);
        puts("MP3 pause, seek, resume PASS");
    }
    puts("Sound Blaster PCM, IRQ, DMA PASS");
    return 0;
}
