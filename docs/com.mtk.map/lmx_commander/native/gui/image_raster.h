#ifndef NC_IMAGE_RASTER_H
#define NC_IMAGE_RASTER_H
/* In-memory formats for libnc_image. A reader allocation travels with its
   Block header. A completed encoder buffer belongs to the caller via free. */
#include <math.h>
#include <stdio.h>
#ifndef NC_IMAGE_TERMINAL
#include <src/webp/encode.h>
#define STBI_WRITE_NO_STDIO
#define STB_IMAGE_WRITE_IMPLEMENTATION
#include <stb_image_write.h>
#define MSF_GIF_IMPL
#define MSF_GIF_NO_SSE2
#define MSF_GIF_MALLOC(ctx,n) zero_block(1,(n))
#define MSF_GIF_FREE(ctx,p,n) release_block(p)
#define MSF_GIF_REALLOC(ctx,p,old,n) resize_block((p),(n))
#include <msf_gif.h>
#endif
#define QOI_NO_STDIO
#define QOI_IMPLEMENTATION
#define QOI_MALLOC(n) new_block(n)
#define QOI_FREE(p) release_block(p)
#include <qoi.h>

/* qoi_decode tolerates a missing final chunk and repeats the last pixel.
   Walk the opcodes first so a short file cannot appear to be complete. */
static int nc_qoi_read(const unsigned char *p, int n, unsigned **out, int *w, int *h) {
    if (n < 23 || memcmp(p+n-8,qoi_padding,8)) return 0;
    unsigned width=be32(p+4), height=be32(p+8);
    if (width>65535 || height>65535 || !within_limits(width,height)) return 0;
    int left=(int)(width*height);
    for (int i=14;i<n-8;) {
        unsigned op=p[i++];
        int len=1, skip=0;
        if (op==QOI_OP_RGB) skip=3;
        else if (op==QOI_OP_RGBA) skip=4;
        else if ((op&QOI_MASK_2)==QOI_OP_LUMA) skip=1;
        else if ((op&QOI_MASK_2)==QOI_OP_RUN) len+=op&63;
        if (skip>n-8-i || len>left) return 0;
        i+=skip;
        left-=len;
    }
    if (left) return 0;
    qoi_desc d;
    unsigned char *rgba=qoi_decode(p,n,&d,4);
    if (!rgba) return 0;
    unsigned *pixels=(unsigned *)rgba;
    for (unsigned i=0;i<width*height;i++) {
        const unsigned char *q=rgba+4*i;
        pixels[i]=(unsigned)q[3]<<24 | q[0]<<16 | q[1]<<8 | q[2];
    }
    *out=pixels;
    *w=(int)width;
    *h=(int)height;
    return 1;
}

/* P1..P6 share a token header. Binary formats consume exactly one separator
   at the boundary; a whitespace or '#' byte after it is an actual sample. */
typedef struct { const unsigned char *p,*end; } NcPnm;
static int nc_pnm_space(unsigned c) { return c==32 || (c>=9 && c<=13); }
static void nc_pnm_skip(NcPnm *s) {
    while (s->p<s->end) {
        if (nc_pnm_space(*s->p)) s->p++;
        else if (*s->p=='#')
            while (s->p<s->end && *s->p!='\r' && *s->p!='\n') s->p++;
        else break;
    }
}
static int nc_pnm_number(NcPnm *s) {
    nc_pnm_skip(s);
    const unsigned char *start=s->p;
    int value=0;
    while (s->p<s->end && *s->p>='0' && *s->p<='9') {
        value=value*10+(*s->p++-'0');
        if (value>65535) return -1;
    }
    if (start==s->p || (s->p<s->end && !nc_pnm_space(*s->p) && *s->p!='#')) return -1;
    return value;
}
static int nc_pnm_separator(NcPnm *s) {
    if (s->p==s->end || !nc_pnm_space(*s->p)) return 0;
    if (*s->p++=='\r' && s->p<s->end && *s->p=='\n') s->p++;
    return 1;
}

/* PAM has one un-ordered key/value pair per line. Reject unknown tuple
   layouts rather than treating a fourth CMYK component as transparency. */
static int nc_pam_header(NcPnm *s, int *w, int *h, int *depth, int *max) {
    static const char *const tags[]={"WIDTH","HEIGHT","DEPTH","MAXVAL","TUPLTYPE","ENDHDR"};
    static const char *const types[]={"BLACKANDWHITE","BLACKANDWHITE_ALPHA",
                                      "GRAYSCALE","GRAYSCALE_ALPHA","RGB","RGB_ALPHA"};
    int *fields[]={w,h,depth,max};
    int tuple=-1;
    while (s->p<s->end) {
        nc_pnm_skip(s);
        const unsigned char *e=s->p;
        while (e<s->end && *e!='\n' && *e!='\r') e++;
        NcPnm row={s->p,e};
        s->p=e;
        if (!nc_pnm_separator(s)) return 0;
        const unsigned char *start=row.p;
        while (row.p<e && !nc_pnm_space(*row.p) && *row.p!='#') row.p++;
        size_t len=(size_t)(row.p-start);
        int tag=0;
        while (tag<6 && (strlen(tags[tag])!=len || memcmp(start,tags[tag],len))) tag++;
        if (tag<4) {
            if (*fields[tag] || (*fields[tag]=nc_pnm_number(&row))<=0) return 0;
        } else if (tag==4) {
            if (tuple>=0) return 0;
            nc_pnm_skip(&row);
            start=row.p;
            while (row.p<e && !nc_pnm_space(*row.p) && *row.p!='#') row.p++;
            len=(size_t)(row.p-start);
            for (tuple=0;tuple<6;tuple++)
                if (strlen(types[tuple])==len && !memcmp(start,types[tuple],len)) break;
            if (tuple==6) return 0;
        } else if (tag!=5) return 0;
        nc_pnm_skip(&row);
        if (row.p!=e) return 0;
        if (tag==5) {
            if (tuple>=0 && (*depth!=(tuple<2?tuple+1:tuple-1) || (tuple<2 && *max!=1))) return 0;
            return *depth>=1 && *depth<=4 && *max>0;
        }
    }
    return 0;
}
static int nc_pnm_read(const unsigned char *p, int n, unsigned **out, int *w, int *h) {
    int kind=p[1]-'0', width=0, height=0, max=0, depth=0;
    NcPnm s={p+2,p+n};
    if (!nc_pnm_space(*s.p)) return 0;
    if (kind==7) {
        if (!nc_pam_header(&s,&width,&height,&depth,&max)) return 0;
    } else {
        width=nc_pnm_number(&s);
        height=nc_pnm_number(&s);
        depth=kind==3 || kind==6 ? 3 : 1;
        max=kind==1 || kind==4 ? 1 : nc_pnm_number(&s);
        if (max<1 || (kind>=4 && !nc_pnm_separator(&s))) return 0;
    }
    if (!within_limits(width,height)) return 0;
    int count=width*height, stride=(width+7)/8;
    size_t need=kind==4 ? (size_t)height*stride :
                (size_t)count*depth*(kind>3 && max>255?2:1);
    if ((size_t)(s.end-s.p)<need) return 0;
    unsigned *pixels=new_block((size_t)count*sizeof(unsigned));
    if (!pixels) return 0;
    for (int i=0;i<count;i++) {
        if (kind==1 || kind==4) {
            int black;
            if (kind==1) {
                nc_pnm_skip(&s);
                if (s.p==s.end || *s.p<'0' || *s.p>'1') goto bad;
                black=*s.p++=='1';
            } else {
                int x=i%width;
                black=s.p[(i/width)*stride+x/8] & (128>>(x%8));
            }
            pixels[i]=black?0xff000000u:0xffffffffu;
            continue;
        }
        unsigned a[4]={0,0,0,255};
        for (int c=0;c<depth;c++) {
            int v;
            if (kind<4) v=nc_pnm_number(&s);
            else {
                v=*s.p++;
                if (max>255) v=v*256+*s.p++;
            }
            if (v<0 || v>max) goto bad;
            a[c]=(unsigned)(v*255+max/2)/max;
        }
        if (depth<=2) {
            if (depth==2) a[3]=a[1];
            a[1]=a[2]=a[0];
        }
        pixels[i]=a[3]<<24 | a[0]<<16 | a[1]<<8 | a[2];
    }
    *out=pixels;
    *w=width;
    *h=height;
    return 1;
bad:
    release_block(pixels);
    return 0;
}
static int nc_raster_decode(const unsigned char *p,int n,unsigned **out,int *w,int *h) {
    if (!p || n<3 || n>NC_IMAGE_BYTES || !out || !w || !h) return 0;
    if (p[0]=='P' && p[1]>='1' && p[1]<='7') return nc_pnm_read(p,n,out,w,h);
    if (n>=4 && !memcmp(p,"qoif",4)) return nc_qoi_read(p,n,out,w,h);
    return 0;
}

#ifndef NC_IMAGE_TERMINAL
/* All streaming writers use the same bounded buffer. A short write or
   failed allocation invalidates the whole file, including earlier chunks. */
typedef struct { unsigned char *data; int bytes,capacity,failed; } NcRasterBytes;
static void nc_raster_write(void *context, void *src, int count) {
    NcRasterBytes *s=context;
    if (s->failed || !count) return;
    if (count<0 || count>NC_IMAGE_BYTES-s->bytes) { s->failed=1; return; }
    if (s->capacity<s->bytes+count) {
        int cap=s->capacity?s->capacity:4096;
        while (cap<s->bytes+count) cap=cap>NC_IMAGE_BYTES/2 ? NC_IMAGE_BYTES : cap*2;
        unsigned char *next=realloc(s->data,(size_t)cap);
        if (!next) { s->failed=1; return; }
        s->capacity=cap;
        s->data=next;
    }
    memcpy(s->data+s->bytes,src,(size_t)count);
    s->bytes+=count;
}
static int nc_raster_finish(NcRasterBytes *s,int ok,unsigned char **out) {
    if (!ok || s->failed || !s->bytes) {
        free(s->data);
        *out=NULL;
        return 0;
    }
    *out=s->data;
    return s->bytes;
}
#endif
static unsigned nc_raster_white(unsigned c,unsigned a) {
    return (c*a+255*(255-a)+127)/255;
}
static unsigned char *nc_raster_rgba(const unsigned *pixels,int count,int flatten) {
    unsigned char *rgba=malloc((size_t)count*4);
    if (!rgba) return NULL;
    for (int i=0;i<count;i++) {
        unsigned p=pixels[i], a=p>>24;
        unsigned char *q=rgba+4*i;
        q[0]=(unsigned char)(p>>16);
        q[1]=(unsigned char)(p>>8);
        q[2]=(unsigned char)p;
        q[3]=(unsigned char)a;
        if (flatten && a<255) {
            for (int c=0;c<3;c++) q[c]=(unsigned char)nc_raster_white(q[c],a);
            q[3]=255;
        }
    }
    return rgba;
}

#ifndef NC_IMAGE_TERMINAL
/* Write one flattened composite, without Photoshop layers. The fourth
   plane is opacity; RGB is matted against white as in the PSD reader. */
static int nc_psd_write(const unsigned *pixels,int w,int h,unsigned char **out) {
    int count=w*h;
    if (w>30000 || h>30000 || count>(NC_IMAGE_BYTES-40)/4) return 0;
    int bytes=40+count*4;
    unsigned char *p=malloc((size_t)bytes);
    if (!p) return 0;
    memset(p,0,40);
    memcpy(p,"8BPS",4);
    p[5]=1;
    p[13]=4;
    p[16]=(unsigned char)(h>>8); p[17]=(unsigned char)h;
    p[20]=(unsigned char)(w>>8); p[21]=(unsigned char)w;
    p[23]=8;
    p[25]=3;
    for (int i=0;i<count;i++) {
        unsigned v=pixels[i], a=v>>24;
        for (int j=0;j<3;j++)
            p[40+j*count+i]=(unsigned char)nc_raster_white((v>>(16-8*j))&255,a);
        p[40+3*count+i]=(unsigned char)a;
    }
    *out=p;
    return bytes;
}

/* The generic .pnm suffix uses P6. PAM carries straight RGBA. */
static int nc_pnm_write(int kind,const unsigned *pixels,int w,int h,unsigned char **out) {
    char header[120];
    int len, stride;
    if (kind==7) {
        len=snprintf(header,sizeof header,
            "P7\nWIDTH %d\nHEIGHT %d\nDEPTH 4\nMAXVAL 255\nTUPLTYPE RGB_ALPHA\nENDHDR\n",w,h);
        stride=w*4;
    } else {
        len=snprintf(header,sizeof header,"P%d\n%d %d\n%s",kind,w,h,kind==4?"":"255\n");
        stride=kind==4?(w+7)/8:kind==5?w:w*3;
    }
    if (len<1 || len>=(int)sizeof header || h>(NC_IMAGE_BYTES-len)/stride) return 0;
    int bytes=len+h*stride;
    unsigned char *p=malloc((size_t)bytes);
    if (!p) return 0;
    memcpy(p,header,(size_t)len);
    for (int y=0;y<h;y++) {
        unsigned char *row=p+len+y*stride;
        if (kind==4) memset(row,0,(size_t)stride);
        for (int x=0;x<w;x++) {
            unsigned v=*pixels++, a=v>>24;
            unsigned r=(v>>16)&255, g=(v>>8)&255, b=v&255;
            if (kind!=7 && a<255) {
                r=nc_raster_white(r,a);
                g=nc_raster_white(g,a);
                b=nc_raster_white(b,a);
            }
            if (kind==4 || kind==5) {
                unsigned gray=(299*r+587*g+114*b+500)/1000;
                if (kind==5) row[x]=(unsigned char)gray;
                else if (gray<128) row[x/8]|=(unsigned char)(128>>(x%8));
            } else {
                *row++=(unsigned char)r;
                *row++=(unsigned char)g;
                *row++=(unsigned char)b;
                if (kind==7) *row++=(unsigned char)a;
            }
        }
    }
    *out=p;
    return bytes;
}

/* Radiance stores linear RGB. Convert one scanline at a time to avoid
   allocating a second, 12-byte-per-pixel floating point image. */
static int nc_hdr_write(const unsigned *pixels,int w,int h,NcRasterBytes *sink) {
    float linear[256], *row=malloc((size_t)w*3*sizeof(float));
    unsigned char *scratch=malloc((size_t)w*4);
    if (!row || !scratch) { free(row); free(scratch); return 0; }
    for (int i=0;i<256;i++) linear[i]=(float)pow(i/255.,2.2);
    stbi__write_context ctx={0};
    stbi__start_write_callbacks(&ctx,nc_raster_write,sink);
    char header[90];
    int n=snprintf(header,sizeof header,"#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n",h,w);
    nc_raster_write(sink,header,n);
    for (int y=0;y<h && !sink->failed;y++) {
        for (int x=0;x<w;x++) {
            unsigned v=*pixels++;
            for (int j=0;j<3;j++)
                row[3*x+j]=linear[nc_raster_white((v>>(16-8*j))&255,v>>24)];
        }
        stbiw__write_hdr_scanline(&ctx,w,3,scratch,row);
    }
    free(scratch);
    free(row);
    return !sink->failed;
}

static int nc_webp_sink(const uint8_t *data,size_t bytes,const WebPPicture *pic) {
    NcRasterBytes *sink=pic->custom_ptr;
    if (bytes>NC_IMAGE_BYTES) return 0;
    nc_raster_write(sink,(void *)data,(int)bytes);
    return !sink->failed;
}
static int nc_webp_write(const unsigned *pixels,int w,int h,NcRasterBytes *sink) {
    WebPConfig config;
    WebPPicture pic;
    if (w>WEBP_MAX_DIMENSION || h>WEBP_MAX_DIMENSION ||
        !WebPConfigInit(&config) || !WebPPictureInit(&pic)) return 0;
    config.lossless=1;
    config.exact=1;
    config.method=3;
    pic.use_argb=1;
    pic.width=w;
    pic.height=h;
    pic.argb=(uint32_t *)pixels;
    pic.argb_stride=w;
    pic.writer=nc_webp_sink;
    pic.custom_ptr=sink;
    int ok=WebPEncode(&config,&pic);
    WebPPictureFree(&pic);
    return ok;
}

static int nc_raster_encode(const char *ext,const unsigned *pixels,int w,int h,unsigned char **out) {
    if (!out) return 0;
    *out=NULL;
    if (!ext || !pixels || !within_limits(w,h)) return 0;
    if (!strcmp(ext,".psd")) return nc_psd_write(pixels,w,h,out);
    if (!strcmp(ext,".pbm")) return nc_pnm_write(4,pixels,w,h,out);
    if (!strcmp(ext,".pgm")) return nc_pnm_write(5,pixels,w,h,out);
    if (!strcmp(ext,".ppm") || !strcmp(ext,".pnm")) return nc_pnm_write(6,pixels,w,h,out);
    if (!strcmp(ext,".pam")) return nc_pnm_write(7,pixels,w,h,out);

    NcRasterBytes sink={0};
    int ok=0;
    if (!strcmp(ext,".hdr")) ok=nc_hdr_write(pixels,w,h,&sink);
    else if (!strcmp(ext,".webp")) ok=nc_webp_write(pixels,w,h,&sink);
    else {
        int jpg=!strcmp(ext,".jpg") || !strcmp(ext,".jpeg") || !strcmp(ext,".jpe");
        if (!jpg && strcmp(ext,".bmp") && strcmp(ext,".tga") &&
            strcmp(ext,".qoi") && strcmp(ext,".gif")) return 0;
        unsigned char *rgba=nc_raster_rgba(pixels,w*h,jpg);
        if (!rgba) return 0;
        if (jpg) ok=stbi_write_jpg_to_func(nc_raster_write,&sink,w,h,4,rgba,95);
        else if (!strcmp(ext,".bmp")) ok=stbi_write_bmp_to_func(nc_raster_write,&sink,w,h,4,rgba);
        else if (!strcmp(ext,".tga")) ok=stbi_write_tga_to_func(nc_raster_write,&sink,w,h,4,rgba);
        else if (!strcmp(ext,".qoi")) {
            qoi_desc d={(unsigned)w,(unsigned)h,4,QOI_SRGB};
            int n=0;
            void *data=qoi_encode(rgba,&d,&n);
            if (data) {
                nc_raster_write(&sink,data,n);
                release_block(data);
                ok=1;
            }
        } else {
            MsfGifState state={0};
            if (msf_gif_begin(&state,w,h) && msf_gif_frame(&state,rgba,0,16,w*4)) {
                MsfGifResult gif=msf_gif_end(&state);
                if (gif.data && gif.dataSize<=NC_IMAGE_BYTES) {
                    nc_raster_write(&sink,gif.data,(int)gif.dataSize);
                    ok=1;
                }
                msf_gif_free(gif);
            }
        }
        free(rgba);
    }
    return nc_raster_finish(&sink,ok,out);
}
#endif
#endif
