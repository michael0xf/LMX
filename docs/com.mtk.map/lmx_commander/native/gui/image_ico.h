#ifndef NC_IMAGE_ICO_H
#define NC_IMAGE_ICO_H

/* ICO directory dimensions of zero denote 256. Store one full-colour PNG.
   Larger canvases need an explicit resize to avoid accidental data loss. */
static int nc_ico_encode(const unsigned *pixels,int w,int h,unsigned char **out) {
    if (w>256 || h>256) return 0;
    unsigned char *png=NULL;
    int n=nc_png_encode(pixels,w,h,&png);
    if (!n) return 0;
    unsigned char *p=malloc(22+n);
    if (p) {
        unsigned char head[22]={0,0,1,0,1,0,(unsigned char)w,(unsigned char)h,
                                0,0,1,0,32,0,0,0,0,0,22,0,0,0};
        for (int i=0;i<4;++i) head[14+i]=(unsigned char)(n>>(8*i));
        memcpy(p,head,22);
        memcpy(p+22,png,n);
    }
    free(png);
    *out=p;
    return p ? 22+n : 0;
}

/* BI_RGB DIBs in an icon have a doubled height and two bottom-up planes.
   Respect the AND mask on old icons with no usable per-pixel alpha. */
static unsigned char *nc_ico_dib(const unsigned char *p,size_t n,int w,int h) {
    if (n<40 || le32(p)!=40 || le32(p+4)!=(unsigned)w ||
        le32(p+8)!=2u*h || p[12]!=1 || p[13] || p[15] || le32(p+16)) return NULL;
    int b=p[14];
    if (b!=1 && b!=4 && b!=8 && b!=24 && b!=32) return NULL;
    size_t colours=le32(p+32);
    if (!colours && b<=8) colours=1u<<b;
    if (colours>256 || colours>(n-40)/4) return NULL;
    const unsigned char *table=p+40, *rgb=table+colours*4;
    n-=40+colours*4;
    int stride=((w*b+31)/32)*4, mask=((w+31)/32)*4;
    if (n<(size_t)stride*h) return NULL;
    int hasMask=n>=(size_t)(stride+mask)*h;
    if (!hasMask && b<32) return NULL;
    unsigned char *rgba=new_block(w*h*4);
    if (!rgba) return NULL;
    int alpha=0;
    for (int y=0;y<h;++y) {
        const unsigned char *row=rgb+(h-y-1)*stride;
        for (int x=0;x<w;++x) {
            const unsigned char *c;
            if (b<=8) {
                unsigned i=(row[x*b/8]>>(8-b-x*b%8)) & ((1u<<b)-1);
                if (i>=colours) { release_block(rgba); return NULL; }
                c=table+4*i;
            } else c=row+x*(b/8);
            unsigned char *q=rgba+4*(y*w+x);
            q[0]=c[2]; q[1]=c[1]; q[2]=c[0]; q[3]=b==32 ? c[3] : 0;
            alpha|=q[3];
        }
    }
    if (!alpha) for (int y=0;y<h;++y) for (int x=0;x<w;++x) {
        int bit=hasMask && (rgb[stride*h+(h-y-1)*mask+x/8] & (128>>(x%8)));
        rgba[4*(y*w+x)+3]=bit ? 0 : 255;
    }
    return rgba;
}

static unsigned char *nc_ico_read(const unsigned char *p,int bytes,int *w,int *h) {
    int count=p[4] | p[5]<<8, best=0, depth=0;
    const unsigned char *data=NULL;
    size_t n=0;
    if (!count || count>(bytes-6)/16) return NULL;
    for (int i=0;i<count;++i) {
        const unsigned char *entry=p+6+16*i;
        int x=entry[0]?entry[0]:256, y=entry[1]?entry[1]:256;
        int bits=entry[6] | entry[7]<<8;
        if (x*y<best || (x*y==best && bits<=depth)) continue;
        size_t len=le32(entry+8), off=le32(entry+12);
        if (off<6u+16u*count || off>(size_t)bytes || len>bytes-off || len<24) continue;
        data=p+off; n=len; *w=x; *h=y; best=x*y; depth=bits;
    }
    if (!data) return NULL;
    if (memcmp(data,"\x89PNG\r\n\x1a\n",8)) return nc_ico_dib(data,n,*w,*h);
    if (be32(data+16)!=(unsigned)*w || be32(data+20)!=(unsigned)*h) return NULL;
    return first_image(data,(int)n,w,h);
}
#endif
