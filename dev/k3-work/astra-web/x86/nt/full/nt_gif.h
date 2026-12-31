/* Preserve the original play count when editing an animation. The GIF
   application extension stores additional plays, zero means forever.
   Without an extension play the sequence once. */
static int gif_repeats;
static int nt_repeat_count(const unsigned char *data,int n){
    if(n<13) return -1;
    int pos=13;
    if(data[10]&128) pos+=6<<(data[10]&7);
    /* Read extension sub-blocks before the first image. Never search the
       compressed data for a sequence resembling an application header. */
    while(pos+2<=n && data[pos]==0x21){
        int label=data[pos+1];
        pos+=2;
        if(label==0xff && n-pos>=17 && data[pos]==11 &&
           (!memcmp(data+pos+1,"NETSCAPE2.0",11) || !memcmp(data+pos+1,"ANIMEXTS1.0",11)) &&
           data[pos+12]==3 && data[pos+13]==1 && !data[pos+16])
            return data[pos+14]|(data[pos+15]<<8);
        while(pos<n){
            int len=data[pos++];
            if(!len) break;
            if(len>n-pos) return -1;
            pos+=len;
        }
    }
    return -1;
}

static int nt_gif_write(unsigned **frames,const int *delays,int count,
                        int w,int h,unsigned char **out){
    int bytes=nc_gif_write(frames,delays,count,w,h,out);
    if(!bytes || !gif_repeats) return bytes;
    /* The shared msf encoder starts with a 13-byte logical screen followed
       by the loop block. Adjust only our newly encoded copy. */
    unsigned char *dst=*out;
    if(bytes<32 || (dst[10]&128) ||
       memcmp(dst+13,"\x21\xff\x0bNETSCAPE2.0\x03\x01\0\0\0",19)){
        nc_image_release(dst);
        *out=NULL;
        return 0;
    }
    if(gif_repeats<0){
        memmove(dst+13,dst+32,bytes-32);
        return bytes-19;
    }
    dst[29]=(unsigned char)gif_repeats;
    dst[30]=(unsigned char)(gif_repeats>>8);
    return bytes;
}
