/* This test exercises the actual FAT ports and ZIP extractor directly.
   Its temporary packages and receipts never enter the signed catalogue. */
#include <port_install_files.h>
#include <port_archive.h>
#define REQUIRE(x) do { if (!(x)) { printf("Line %d: %s (errno=%d)\n",__LINE__,#x,errno); return 1; } } while (0)

int main(int argc,char **argv)
{
    char root[LI_CAP],dir[LI_CAP],test[LI_CAP];
    REQUIRE(lmx_app_root(root,sizeof root));
    if (argc==2 && !strcmp(argv[1],"child")) {
        REQUIRE(li_join(test,root,"LMX.LMX") && li_regular(test));
        REQUIRE(li_join(test,root,"LMX.DB") && li_regular(test));
        printf("Child found graph and database in %s\n",root);
        return 0;
    }
    const char *apps[]={"lmx","lmx-terminal","loader","loader-terminal"};
    const char *files[]={"apps/GUI.ZIP","apps/TERM.ZIP","apps/CMPGUI.ZIP","apps/CMPTERM.ZIP"};
    const char *receipt="0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef";
    const char *entry="LMX/LMX.EXE";
    char busy[LI_CAP],stage[LI_CAP],dest[4][LI_CAP];
    REQUIRE(li_join(dir,root,"DATA") && li_mkdir(dir));
    REQUIRE(li_dos_root(root,dir) && li_join(test,dir,"M") && !strcmp(root,test));
    REQUIRE(li_join(root,dir,"MODULES") && li_mkdir(root));
    REQUIRE(li_dos_root(test,dir) && !strcasecmp(test,root));
    REQUIRE(li_join(busy,root,"BUSY") && li_mkdir(busy));
    REQUIRE(li_join(stage,busy,"M"));
    REQUIRE(li_dos_module(test,root,"toy@1") && strstr(test,"/toy@1"));
    REQUIRE(li_dos_target(test,root,"android-arm64",-1) && !li_kind(test));
    REQUIRE(li_dos_target(test,root,"android-arm64",1) && li_folder(test));
    REQUIRE(li_dos_target(dir,root,"android-arm64",0) && !strcmp(dir,test));
    REQUIRE(li_dos_target(dir,root,"android-x86_64",1) && strcmp(dir,test));
    REQUIRE(!strcmp(li_dos_payload("apps/LMX-Libraries-233-r32.tar.gz"),"PACK.TGZ"));
    REQUIRE(!strcmp(li_dos_payload("apps/LMX-233-r32-android.apk"),"PACK.APK"));
    REQUIRE(!strcmp(li_dos_source(NULL,"lmx-libraries","apps/LMX-Libraries-233-r32.tar.gz"),"apps/PACK.TGZ"));
    REQUIRE(!strcmp(li_dos_source(NULL,"lmx-apk","apps/LMX-233-r32-android.apk"),"apps/PACK.APK"));
    REQUIRE(!strcmp(li_dos_source(NULL,"lmx","apps/LMX-233-r32-windows-x64.zip"),"apps/PACK.ZIP"));
    REQUIRE(!strcmp(li_dos_source(NULL,"lmx-compact","apps/LMX-Compact-233-r32-freedos-x86.zip"),"apps/CMPGUI.ZIP"));
    REQUIRE(!strcmp(li_dos_source(NULL,"lmx-compact-terminal","apps/LMX-Compact-Terminal-233-r32-freedos-x86.zip"),"apps/CMPTERM.ZIP"));
    REQUIRE(!strcmp(li_dos_source(NULL,"python","tools/cpython-foreign.tar.gz"),"tools/PACK.TGZ"));
    REQUIRE(!strcmp(li_dos_source(NULL,"python","tools/py1241d1.zip"),"tools/py1241d1.zip"));
    for (int i=0;i<4;++i) {
        char tag[200];
        snprintf(tag,sizeof tag,"%s@233-r15",apps[i]);
        const char *path=li_dos_source(".",apps[i],"apps/LMX-233-r15-freedos-x86.zip");
        REQUIRE(!strcmp(path,files[i]));
        REQUIRE(li_dos_module(dest[i],root,tag) && !strchr(dest[i],'@'));
        REQUIRE(li_mkdir(stage) && li_unpack("zip",path,stage));
        REQUIRE(li_join(test,stage,entry) && li_entry(test,1));
        REQUIRE(li_join(test,stage,"LMXINST.DAT") && li_save(test,receipt));
        REQUIRE(li_dos_mark(stage,apps[i],"233-r15"));
        REQUIRE(li_move(stage,dest[i],0));
        char *exe=li_app(root,tag,entry,receipt);
        REQUIRE(exe!=NULL);
        printf("%s -> %s\n",tag,exe);
        if (i==0) {
            void *args[]={"child"};
            REQUIRE(!li_run(exe,1,args));
        }
        free(exe);
    }
    /* An existing directory with the wrong owner must remain untouched. */
    REQUIRE(li_join(test,dest[0],"LMXTAG.DAT"));
    REQUIRE(li_remove(test) && li_save(test,"different@1"));
    REQUIRE(!li_dos_module(dir,root,"lmx@233-r15"));
    REQUIRE(!li_app(root,"lmx@233-r15",entry,receipt));
    REQUIRE(li_regular(test));
    REQUIRE(li_dos_module(dir,root,"lmx-terminal@233-r15"));
    REQUIRE(li_move(dir,stage,0) && li_remove(stage));
    REQUIRE(li_folder(dest[0]) && !li_kind(dest[1]) && li_folder(dest[2]) && li_folder(dest[3]));
    puts("FreeDOS short aliases, long tags, ZIP, launch, ownership and removal OK");
    return 0;
}
