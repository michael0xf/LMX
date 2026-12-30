#ifndef NC_DOS_ROOTS_H
#define NC_DOS_ROOTS_H
/* DOS drive IOCTL does not spin up a disk in an empty floppy drive. */
static int nr_discover(cJSON *list) {
    int current = getdisk();
    for(int i=-1;i<26;i++) {
        if (i==current) continue;
        int drive=i<0?current:i;
        if(i>=0){
            __dpmi_regs r={0};
            r.x.ax=0x4409;r.h.bl=drive+1;
            if(__dpmi_int(0x21,&r)||(r.x.flags&1))continue;
        }
        char label[]="A:/",path[]="/dev/a";
        label[0]='A'+drive;path[5]='a'+drive;
        if(!nr_add(list,path,label,1))return 0;
    }
    return 1;
}
#endif
