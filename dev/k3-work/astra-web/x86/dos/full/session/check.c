/* Run only through check.sh on an isolated FAT disk. */
#include <wchar.h>
#include <wctype.h>
typedef uint32_t NcRune;
#include "../screen/unicode.h"
#include <port_sessions.h>
#include <port_tasks.h>
int nc_raw;
void nc_restore(void) {}
int nc_capture(void) { return 0; }
#define CHECK(x) do { if (!(x)) { printf("line %d: %s, errno=%d\n",__LINE__,#x,errno); return 1; } } while (0)
#ifdef NC_DOS_PLOT_TEST
#include <gui/plot_view.h>
/* Same UTF-8, CRLF and observable exit status as native/tests/ide-input.sh.
   Force a second pump to supply the remainder of a long first line. */
static int ide(void) {
    const char *code="# ж\r\nc.puts(\"draft-only\")\r\nc.exit(17)\r\n";
    static char prefix[70002];
    prefix[0]='#';
    memset(prefix+1,' ',70000);
    prefix[70001]='\n';
    char token[32],output[1024]={0};
    snprintf(token,sizeof token,"-%zu",sizeof prefix+strlen(code));
    __dos_argv0="C:\\LMX.EXE";
    int slot=nc_dos_script("/dev/c/",token);
    CHECK(slot>0 && nc_dos_write(slot,prefix,65536)==65536);
    CHECK(!nc_dos_read(slot,output,sizeof output-1));
    CHECK(nc_dos_write(slot,prefix+65536,sizeof prefix-65536)==(int)sizeof prefix-65536);
    CHECK(nc_dos_write(slot,code,strlen(code))==(int)strlen(code));
    nc_dos_eof(slot);
    int n=nc_dos_read(slot,output,sizeof output-1);
    int status=nc_dos_wait(slot,0);
    if (status!=17) printf("Worker %d, %s\n",status,output);
    CHECK(status==17 && n>0 && strstr(output,"draft-only"));
    puts("LMX.EXE --run, IDE, 70000 bytes, UTF-8, CRLF and exit code: PASS");
    return 0;
}
/* Real, user-edited Math code. An unchanged example would execute the
   prebuilt LMX procedure and would skip the separate process. */
static int plot(void) {
    const char *code="import: @Plot\ndot\\draw(0.25 0.5 3 0xFF0000)\n";
    char token[32],buffer[8192];
    int len=(int)strlen(code);
    snprintf(token,sizeof token,"-p%d",len);
    __dos_argv0="C:\\LMX.EXE";
    int slot=nc_dos_script("/dev/c/",token);
    CHECK(slot>0 && nc_dos_write(slot,code,len)==len);
    nc_dos_eof(slot);
    NcPlotView *view=nc_plt_new();
    CHECK(view);
    int n;
    while ((n=nc_dos_read(slot,buffer,sizeof buffer))>0)
        CHECK(nc_plt_receive(view,buffer,n));
    int status=nc_dos_wait(slot,0);
    if (status && view->used)
        printf("Worker %d, %.*s\n",status,(int)(view->used<300 ? view->used : 300),view->bytes);
    CHECK(nc_plt_finish(view,status)>0 && view->current.count==1);
    NcPlotMark point=view->current.marks[0];
    CHECK(point.x==0.25 && point.y==0.5 && point.size==3 && point.ink==0xff0000);
    nc_plt_drop(view);
    puts("LMX.EXE --run, edited Math point, binary footer: PASS");
    return 0;
}
#endif
int main(int argc,char **argv) {
#ifdef NC_DOS_PLOT_TEST
    if (argc==2 && !strcmp(argv[1],"ide")) return ide();
    if (argc==2 && !strcmp(argv[1],"plot")) return plot();
#endif
    static const char payload[]="abc\nd\032f.";
    char buf[512]={0},dir[512],after[512],path[512];
    if (argc==3 && !strcmp(argv[1],"--run")) {
        /* A separate DPMI process. Require an unchanged command tail and
           raw snapshot including LF and the legacy DOS EOF character. */
        setmode(0,O_BINARY); setmode(1,O_BINARY);
        CHECK(!strcmp(argv[2],"-p8"));
        CHECK(read(0,buf,sizeof buf)==8 && !memcmp(buf,payload,8));
        CHECK(write(1,payload,8)==8);
        return 0;
    }
    CHECK(nc_dos_tail(cp866,buf,sizeof buf,"Микс") && !memcmp(buf,"\x8c\xa8\xaa\xe1",4));
    CHECK(!nc_dos_tail(cp437,buf,sizeof buf,"Микс"));
    CHECK(nc_tasks_refresh()==1 && nc_task_pid(0)==getpid());
    CHECK(!strcasecmp(nc_task_name(0),"RUNTEST.EXE") && nc_task_focus(0)==0);
    CHECK(getcwd(dir,sizeof dir) && !mkdir("work",0700));
    int slot=nc_dos_spawn("/dev/c/work","echo DOS shell 123",0,25,80);
    CHECK(slot>0 && nc_dos_read(slot,buf,sizeof buf-1)==15);
    CHECK(!memcmp(buf,"DOS shell 123\r\n",15));
    CHECK(nc_dos_read(slot,buf,sizeof buf-1)<0 && !nc_dos_wait(slot,0));
    CHECK(getcwd(after,sizeof after) && !strcmp(dir,after));
    const char *sample=nc_dos_oem()==cp866 ? "echo Микс" : "echo café";
    slot=nc_dos_spawn("/dev/c/work",sample,0,25,80);
    size_t size=strlen(sample+5);
    CHECK(slot>0 && nc_dos_read(slot,buf,sizeof buf)==(int)size+2);
    CHECK(!memcmp(buf,sample+5,size) && !nc_dos_wait(slot,0));
    puts("COMSPEC /C, OEM to UTF-8, capture and cwd: PASS");
    slot=nc_dos_script("/dev/c/work","-p8");
    CHECK(slot>0 && nc_dos_write(slot,payload,4)==4);
    CHECK(!nc_dos_read(slot,buf,sizeof buf));
    CHECK(nc_dos_write(slot,payload+4,4)==4);
    nc_dos_eof(slot);
    CHECK(nc_dos_read(slot,buf,sizeof buf)==8 && !memcmp(buf,payload,8));
    CHECK(nc_dos_read(slot,buf,sizeof buf)<0 && !nc_dos_wait(slot,0));
    slot=nc_dos_script("/dev/c/work","-99");
    CHECK(slot>0 && nc_dos_wait(slot,1)==130);
    DIR *d=opendir("data"); CHECK(d!=NULL);
    struct dirent *e;
    while ((e=readdir(d))!=NULL) CHECK(!strcmp(e->d_name,".") || !strcmp(e->d_name,".."));
    closedir(d);
    puts("DPMI child --run -p8, byte stream and cleanup: PASS");
    CHECK(!setenv("PATH","C:\\WORK;A:\\FREEDOS\\BIN",1));
    CHECK(nc_apps_folder(0,path,sizeof path) && !strcasecmp(path,"/dev/c/work"));
    CHECK(nc_apps_folder(1,path,sizeof path) && !strcasecmp(path,"/dev/a/freedos/bin"));
    CHECK(nc_dos_ext(".com") && nc_dos_ext(".EXE") && nc_dos_ext(".BAT") && !nc_dos_ext(".TXT"));
    FILE *f=fopen("work/launch.bat","wb");
    CHECK(f!=NULL && fputs("@echo DOS launched>mark.txt\r\n",f)>=0 && fclose(f)==0);
    CHECK(nc_apps_start("/dev/c/work/launch.bat"));
    CHECK(!access("mark.txt",F_OK));
    puts("PATH, foreground .BAT application, task identity: PASS");
    return 0;
}
