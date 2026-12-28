#ifndef NC_IMAGE_PDF_BITMAP_H
#define NC_IMAGE_PDF_BITMAP_H

/* PDFio resolves references and bounds each stream. Read raw bytes before
   applying the filters in PDF order. In particular ASCII85 + DCT must
   yield the original JPEG, not pixels that need another JPEG compression. */
enum { NC_PM_RAW, NC_PM_FLATE, NC_PM_JPEG, NC_PM_FAX };
typedef struct {
    int ascii, compression;
    pdfio_dict_t *params;
} NcPdfFilters;

static int nc_pm_is(const char *s,const char *value) {
    return s && !strcmp(s,value);
}

static pdfio_array_t *nc_pm_array(pdfio_dict_t *dict,const char *key) {
    pdfio_obj_t *ref=pdfioDictGetObj(dict,key);
    return ref ? pdfioObjGetArray(ref) : pdfioDictGetArray(dict,key);
}

static const char *nc_pm_name(pdfio_dict_t *dict,const char *key) {
    pdfio_obj_t *ref=pdfioDictGetObj(dict,key);
    return ref ? pdfioObjGetName(ref) : pdfioDictGetName(dict,key);
}

static int nc_pm_filters(pdfio_dict_t *d,NcPdfFilters *f) {
    *f=(NcPdfFilters){0};
    pdfio_array_t *a=nc_pm_array(d,"Filter");
    size_t n=a ? pdfioArrayGetSize(a) : 1;
    if (!n || n>2 || pdfioDictGetType(d,"F")!=PDFIO_VALTYPE_NONE) return 0;
    if (!a && pdfioDictGetType(d,"Filter")==PDFIO_VALTYPE_NONE) return 1;
    for (size_t i=0;i<n;++i) {
        const char *s=a ? pdfioArrayGetName(a,i) : nc_pm_name(d,"Filter");
        if (!i && nc_pm_is(s,"ASCII85Decode")) f->ascii=85;
        else if (!i && nc_pm_is(s,"ASCIIHexDecode")) f->ascii=16;
        else if (i+1!=n) return 0;
        else if (nc_pm_is(s,"FlateDecode")) f->compression=NC_PM_FLATE;
        else if (nc_pm_is(s,"DCTDecode")) f->compression=NC_PM_JPEG;
        else if (nc_pm_is(s,"CCITTFaxDecode")) f->compression=NC_PM_FAX;
        else return 0;
    }
    pdfio_obj_t *ref=pdfioDictGetObj(d,"DecodeParms");
    pdfio_array_t *params=nc_pm_array(d,"DecodeParms");
    if (params) {
        if (pdfioArrayGetSize(params)!=n) return 0;
        ref=pdfioArrayGetObj(params,n-1);
        f->params=ref ? pdfioObjGetDict(ref) : pdfioArrayGetDict(params,n-1);
        if (!f->params && pdfioArrayGetType(params,n-1)!=PDFIO_VALTYPE_NULL) return 0;
    } else {
        f->params=ref ? pdfioObjGetDict(ref) : pdfioDictGetDict(d,"DecodeParms");
        pdfio_valtype_t t=pdfioDictGetType(d,"DecodeParms");
        if (!f->params && t!=PDFIO_VALTYPE_NONE && t!=PDFIO_VALTYPE_NULL) return 0;
    }
    return 1;
}

static int nc_pm_space(unsigned c) {
    return !c || c==9 || c==10 || c==12 || c==13 || c==32;
}

/* Decode into an independent bounded buffer. The ASCII85 'z' abbreviation
   expands one input byte to four zeroes, so decoding in place is unsafe. */
static int nc_pm_ascii(const unsigned char *src,int n,int base,unsigned char *out,int cap) {
    int i=0,len=0,count=0;
    uint64_t group=0;
    int digits=base==85?5:2;
    while (i<n) {
        unsigned c=src[i++];
        if (nc_pm_space(c)) continue;
        int end=base==85 ? c=='~' : c=='>';
        if (end) {
            if (base==85 && (i==n || src[i++]!='>' || count==1)) return 0;
            while (i<n) if (!nc_pm_space(src[i++])) return 0;
            if (!count) return len;
            for (int j=count;j<digits;++j) group=group*base+(base==85?84:0);
        } else if (base==85 && c=='z') {
            if (count || len>cap-4) return 0;
            memset(out+len,0,4);
            len+=4;
            continue;
        } else {
            int v;
            if (base==85 && c>='!' && c<='u') v=(int)c-'!';
            else if (base==16 && c>='0' && c<='9') v=(int)c-'0';
            else if (base==16 && (c|32)>='a' && (c|32)<='f') v=(int)(c|32)-'a'+10;
            else return 0;
            group=group*base+v;
            if (++count<digits) continue;
        }
        int bytes=base==85 ? count-1 : 1;
        if (group>UINT32_MAX || bytes>cap-len) return 0;
        for (int j=0;j<bytes;++j) out[len++]=(unsigned char)(group>>(base==85?24-8*j:0));
        if (end) return len;
        group=0;
        count=0;
    }
    /* Pillow delimits ASCIIHex streams by /Length alone. Accept only
       complete byte pairs at that exact boundary. ASCII85 still needs ~>. */
    return base==16 && !count ? len : 0;
}

static int nc_pm_stream(pdfio_obj_t *obj,NcPdfFilters *f,int limit,unsigned char **out) {
    *out=NULL;
    size_t n=pdfioObjGetLength(obj);
    if (!n || n>NC_IMAGE_BYTES || limit<=0 ||
        (!f->ascii && f->compression!=NC_PM_FLATE && n>(size_t)limit)) return 0;
    unsigned char *data=new_block(n);
    if (!data) return 0;
    pdfio_stream_t *stream=pdfioObjOpenStream(obj,false);
    if (!stream) goto error;
    ssize_t got=pdfioStreamRead(stream,data,n);
    if (!pdfioStreamClose(stream) || got!=(ssize_t)n) goto error;
    if (f->ascii) {
        size_t cap=f->ascii==85 ? 4*n : (n+1)/2;
        size_t max=f->compression==NC_PM_FLATE?NC_IMAGE_BYTES:limit;
        if (cap>max) cap=max;
        unsigned char *raw=new_block(cap);
        if (!raw) goto error;
        n=nc_pm_ascii(data,(int)n,f->ascii,raw,(int)cap);
        release_block(data);
        data=raw;
        if (!n) goto error;
    }
    if (f->compression==NC_PM_FLATE) {
        unsigned char *raw=new_block(limit);
        if (!raw) goto error;
        size_t size=limit, read=n;
        tinfl_decompressor reader;
        tinfl_init(&reader);
        tinfl_status result=tinfl_decompress(&reader,data,&read,raw,raw,&size,
            TINFL_FLAG_PARSE_ZLIB_HEADER | TINFL_FLAG_USING_NON_WRAPPING_OUTPUT_BUF);
        release_block(data);
        data=raw;
        if (!size || result!=TINFL_STATUS_DONE || read!=n) goto error;
        n=size;
    }
    *out=data;
    return (int)n;
error:
    release_block(data);
    return 0;
}

/* Contents and palette streams use no image-specific predictors. */
static int nc_pdf_bytes(pdfio_obj_t *obj,int limit,unsigned char **out) {
    NcPdfFilters f;
    *out=NULL;
    pdfio_dict_t *dict=pdfioObjGetDict(obj);
    if (!dict || limit<=0 || limit>NC_IMAGE_BYTES || !nc_pm_filters(dict,&f) ||
        f.compression>NC_PM_FLATE || pdfioDictGetNumber(f.params,"Predictor")>1) return 0;
    return nc_pm_stream(obj,&f,limit,out);
}

typedef struct {
    int w,h,bits,channels,invert;
    int indexed,high;
    unsigned palette[256];
    pdfio_obj_t *alpha;
    pdfio_array_t *key;
    NcPdfFilters filters;
} NcPdfBitmap;

static int nc_pm_components(const char *name,pdfio_array_t *a) {
    if (a) {
        name=pdfioArrayGetName(a,0);
        if (nc_pm_is(name,"ICCBased")) {
            /* Extract sample values in their original channels. Like the
               standalone image decoder, this port applies no ICC transform. */
            pdfio_dict_t *profile=pdfioObjGetDict(pdfioArrayGetObj(a,1));
            double n=pdfioDictGetNumber(profile,"N");
            return n==1 || n==3 || n==4 ? (int)n : 0;
        }
    }
    if (nc_pm_is(name,"DeviceRGB")) return 3;
    if (nc_pm_is(name,"DeviceGray")) return 1;
    if (nc_pm_is(name,"DeviceCMYK")) return 4;
    return 0;
}

static unsigned nc_pm_color(const unsigned char *v,int components) {
    if (components==1) return 0xff000000u | 0x10101u*v[0];
    if (components==3) return 0xff000000u | v[0]<<16 | v[1]<<8 | v[2];
    unsigned light=255-v[3], rgb=0;
    for (int c=0;c<3;++c) rgb=(rgb<<8) | ((255-v[c])*light+127)/255;
    return 0xff000000u | rgb;
}

static int nc_pm_palette(NcPdfBitmap *b,pdfio_array_t *a) {
    pdfio_obj_t *base=pdfioArrayGetObj(a,1);
    int components=base ? nc_pm_components(pdfioObjGetName(base),pdfioObjGetArray(base)) :
                          nc_pm_components(pdfioArrayGetName(a,1),pdfioArrayGetArray(a,1));
    double high=pdfioArrayGetNumber(a,2);
    if (!components || pdfioArrayGetSize(a)!=4 || pdfioArrayGetType(a,2)!=PDFIO_VALTYPE_NUMBER ||
        !(high>=0 && high<=255) || high!=(int)high) return 0;
    b->high=(int)high;
    b->channels=1;
    b->indexed=1;
    int count=(b->high+1)*components;
    size_t size=0;
    unsigned char *bytes=pdfioArrayGetBinary(a,3,&size);
    unsigned char *stream=NULL;
    if (!bytes) {
        pdfio_obj_t *obj=pdfioArrayGetObj(a,3);
        if (!obj) return 0;
        size=nc_pdf_bytes(obj,256*components,&stream);
        bytes=stream;
    }
    if (bytes && size>=(size_t)count)
        for (int i=0;i<=b->high;++i) b->palette[i]=nc_pm_color(bytes+components*i,components);
    release_block(stream);
    return size>=(size_t)count;
}

static int nc_pm_describe(pdfio_obj_t *obj,NcPdfBitmap *b) {
    *b=(NcPdfBitmap){0};
    pdfio_dict_t *dict=pdfioObjGetDict(obj);
    if (!dict || !nc_pm_is(pdfioDictGetName(dict,"Subtype"),"Image") ||
        pdfioDictGetBoolean(dict,"ImageMask") || pdfioDictGetType(dict,"Matte")!=PDFIO_VALTYPE_NONE ||
        !nc_pm_filters(dict,&b->filters)) return 0;
    double w=pdfioDictGetNumber(dict,"Width"), h=pdfioDictGetNumber(dict,"Height");
    double bits=pdfioDictGetNumber(dict,"BitsPerComponent");
    if (!(w>=1 && w<=65535 && h>=1 && h<=65535) || w!=(int)w || h!=(int)h ||
        !within_limits((int)w,(int)h) || !(bits==1 || bits==2 || bits==4 || bits==8 || bits==16)) return 0;
    b->w=(int)w; b->h=(int)h; b->bits=(int)bits;
    pdfio_array_t *space=nc_pm_array(dict,"ColorSpace");
    if (space && nc_pm_is(pdfioArrayGetName(space,0),"Indexed")) {
        if (bits>8 || !nc_pm_palette(b,space)) return 0;
    } else {
        b->channels=nc_pm_components(nc_pm_name(dict,"ColorSpace"),space);
        if (!b->channels) return 0;
    }
    pdfio_array_t *decode=nc_pm_array(dict,"Decode");
    if (decode) {
        if (pdfioArrayGetSize(decode)!=2u*b->channels) return 0;
        for (int i=0;i<b->channels;++i) {
            if (pdfioArrayGetType(decode,2*i)!=PDFIO_VALTYPE_NUMBER ||
                pdfioArrayGetType(decode,2*i+1)!=PDFIO_VALTYPE_NUMBER) return 0;
            double lo=pdfioArrayGetNumber(decode,2*i), hi=pdfioArrayGetNumber(decode,2*i+1);
            int max=b->indexed ? (1<<b->bits)-1 : 1;
            if (lo==max && hi==0) b->invert|=1<<i;
            else if (lo!=0 || hi!=max) return 0;
        }
    } else if (pdfioDictGetType(dict,"Decode")!=PDFIO_VALTYPE_NONE) return 0;
    b->alpha=pdfioDictGetObj(dict,"SMask");
    if (!b->alpha && pdfioDictGetType(dict,"SMask")!=PDFIO_VALTYPE_NONE &&
        !nc_pm_is(pdfioDictGetName(dict,"SMask"),"None")) return 0;
    b->key=nc_pm_array(dict,"Mask");
    if (b->key) {
        if (b->alpha || pdfioArrayGetSize(b->key)!=2u*b->channels) return 0;
        for (int i=0;i<2*b->channels;++i)
            if (pdfioArrayGetType(b->key,i)!=PDFIO_VALTYPE_NUMBER) return 0;
    } else if (pdfioDictGetType(dict,"Mask")!=PDFIO_VALTYPE_NONE) return 0;
    return 1;
}

static int nc_pm_dct(pdfio_obj_t *obj,NcPdfBitmap *b,unsigned char **out) {
    /* Explicitly overriding the JPEG colour transform requires a decoder
       with access to the unconverted components. Leave it to the renderer. */
    if (pdfioDictGetType(b->filters.params,"ColorTransform")!=PDFIO_VALTYPE_NONE ||
        b->bits!=8 || b->indexed || b->key || b->filters.compression!=NC_PM_JPEG ||
        (b->channels==4 ? b->invert!=15 : b->invert!=0)) return 0;
    unsigned char *data=NULL;
    int n=nc_pm_stream(obj,&b->filters,NC_IMAGE_BYTES,&data);
    while (n>2 && (data[n-2]!=0xff || data[n-1]!=0xd9) && nc_pm_space(data[n-1])) --n;
    if (n>=12 && data[0]==0xff && data[1]==0xd8 && data[n-2]==0xff && data[n-1]==0xd9) {
        stbi_info_res info=stbi_info2_from_memory(data,n);
        if (info.type==STBI_type_jpeg && info.x==b->w && info.y==b->h &&
            info.comp==(b->channels==1 ? 1 : 3)) {
            *out=data;
            return n;
        }
    }
    release_block(data);
    return 0;
}

static int nc_pdf_jpeg(pdfio_obj_t *obj,unsigned char **out) {
    NcPdfBitmap b;
    *out=NULL;
    if (!nc_pm_describe(obj,&b) || b.alpha || b.channels==4) return 0;
    unsigned char *data=NULL;
    int n=nc_pm_dct(obj,&b,&data);
    if (!n) return 0;
    *out=malloc(n);
    if (*out) memcpy(*out,data,n);
    release_block(data);
    return *out ? n : 0;
}

/* Undo PNG filters or the 8-bit TIFF horizontal predictor. The leading
   PNG tag is part of the input row, never part of the samples. */
static int nc_pm_predict(unsigned char *line,int stride,int pixel,int mode,int first) {
    int png=mode>=10;
    int tag=png ? *line++ : 1;
    if (tag>4) return 0;
    if (!tag) return 1;
    for (int x=0;x<stride;++x) {
        int a=x<pixel ? 0 : line[x-pixel];
        int b=first ? 0 : line[x-stride-png];
        int c=first || x<pixel ? 0 : line[x-stride-png-pixel];
        int delta=tag==1 ? a : tag==2 ? b : tag==3 ? (a+b)/2 : stbi__paeth(a,b,c);
        line[x]=(unsigned char)(line[x]+delta);
    }
    return 1;
}

static unsigned *nc_pm_samples(pdfio_obj_t *obj,NcPdfBitmap *b) {
    pdfio_dict_t *params=b->filters.params;
    double prediction=pdfioDictGetNumber(params,"Predictor");
    if (!(prediction==0 || prediction==1 || (prediction==2 && b->bits==8) ||
          (prediction>=10 && prediction<=15 && (int)prediction==prediction))) return NULL;
    int mode=(int)prediction;
    if (mode>1) {
        double cols=pdfioDictGetNumber(params,"Columns"), channels=pdfioDictGetNumber(params,"Colors");
        double bits=pdfioDictGetNumber(params,"BitsPerComponent");
        if ((cols?cols:1)!=b->w || (channels?channels:1)!=b->channels ||
            (bits?bits:8)!=b->bits) return NULL;
    }
    int stride=(b->w*b->bits*b->channels+7)/8;
    int row=stride+(mode>=10);
    int size=row*b->h;
    if (size>NC_IMAGE_RASTER+65535) return NULL;
    unsigned char *src=NULL;
    unsigned *dst=NULL;
    if (nc_pm_stream(obj,&b->filters,size,&src)!=size) goto failed;
    dst=new_block((size_t)b->w*b->h*4);
    if (!dst) goto failed;
    int max=(1<<b->bits)-1;
    double low[4]={0},high[4]={0};
    if (b->key) for (int c=0;c<b->channels;++c) {
        low[c]=pdfioArrayGetNumber(b->key,2*c);
        high[c]=pdfioArrayGetNumber(b->key,2*c+1);
        if (!(0<=low[c] && low[c]<=high[c] && high[c]<=max)) goto failed;
    }
    for (int y=0;y<b->h;++y) {
        unsigned char *line=src+y*row;
        if (mode>1 && !nc_pm_predict(line,stride,(b->bits*b->channels+7)/8,mode,y==0)) goto failed;
        if (mode>=10) ++line;
        for (int x=0,bit=0;x<b->w;++x) {
            unsigned char v[4];
            int clear=b->key!=NULL;
            for (int c=0;c<b->channels;++c,bit+=b->bits) {
                int q=bit/8;
                int sample=b->bits==16 ? (line[q]<<8)+line[q+1] :
                    (line[q]>>(8-b->bits-bit%8))&max;
                if (clear && (sample<low[c] || sample>high[c])) clear=0;
                if (b->invert & (1<<c)) sample=max-sample;
                if (b->indexed && sample>b->high) goto failed;
                v[c]=(unsigned char)(b->indexed ? sample : b->bits==16 ? sample>>8 : 255*sample/max);
            }
            unsigned color=b->indexed ? b->palette[v[0]] : nc_pm_color(v,b->channels);
            dst[y*b->w+x]=clear ? color & 0xffffffu : color;
        }
    }
    release_block(src);
    return dst;
failed:
    release_block(src);
    release_block(dst);
    return NULL;
}

/* A group-4 scan is already a compressed TIFF strip. Describe the strip to
   the linked TIFF codec without recompressing it or creating a file. */
static unsigned *nc_pm_fax(pdfio_obj_t *obj,NcPdfBitmap *b) {
    pdfio_dict_t *p=b->filters.params;
    double columns=pdfioDictGetNumber(p,"Columns"), rows=pdfioDictGetNumber(p,"Rows");
    if (b->bits!=1 || b->channels!=1 || b->indexed || b->key ||
        pdfioDictGetNumber(p,"K")>=0 || (columns?columns:1728)!=b->w ||
        (rows && rows!=b->h) || pdfioDictGetBoolean(p,"EncodedByteAlign")) return NULL;
    unsigned char *data=NULL;
    int n=nc_pm_stream(obj,&b->filters,NC_IMAGE_BYTES,&data);
    if (!n) return NULL;
    unsigned *dst=NULL;
    int w,h,pages;
    NcTiff mem={0};
    TIFF *t=nc_tiff_open(&mem);
    int reverse=pdfioDictGetBoolean(p,"BlackIs1")!=b->invert;
    int ok=t && TIFFSetField(t,TIFFTAG_IMAGEWIDTH,(uint32_t)b->w) &&
        TIFFSetField(t,TIFFTAG_IMAGELENGTH,(uint32_t)b->h) &&
        TIFFSetField(t,TIFFTAG_BITSPERSAMPLE,1) && TIFFSetField(t,TIFFTAG_SAMPLESPERPIXEL,1) &&
        TIFFSetField(t,TIFFTAG_PLANARCONFIG,PLANARCONFIG_CONTIG) &&
        TIFFSetField(t,TIFFTAG_PHOTOMETRIC,reverse ? PHOTOMETRIC_MINISBLACK : PHOTOMETRIC_MINISWHITE) &&
        TIFFSetField(t,TIFFTAG_COMPRESSION,COMPRESSION_CCITTFAX4) &&
        TIFFSetField(t,TIFFTAG_ROWSPERSTRIP,(uint32_t)b->h) &&
        TIFFWriteRawStrip(t,0,data,n)==n && TIFFWriteDirectory(t);
    release_block(data);
    if (t) TIFFClose(t);
    if (ok && !mem.failed) nc_tiff_decode(mem.output,(int)mem.size,0,&pages,&dst,&w,&h);
    free(mem.output);
    return dst;
}

static unsigned *nc_pm_read(pdfio_obj_t *obj,NcPdfBitmap *b) {
    if (b->filters.compression==NC_PM_FAX) return nc_pm_fax(obj,b);
    if (b->filters.compression!=NC_PM_JPEG) return nc_pm_samples(obj,b);
    unsigned char *data=NULL;
    int n=nc_pm_dct(obj,b,&data);
    if (!n) return NULL;
    int w=0,h=0;
    unsigned char *rgba=first_image(data,n,&w,&h);
    release_block(data);
    if (!rgba || w!=b->w || h!=b->h) {
        release_block(rgba);
        return NULL;
    }
    unsigned *dst=(unsigned *)rgba;
    for (int i=0;i<w*h;++i) dst[i]=nc_pm_color(rgba+4*i,3);
    return dst;
}

static int nc_pdf_bitmap(pdfio_obj_t *obj,unsigned **pixels,int *w,int *h) {
    NcPdfBitmap bitmap,mask;
    *pixels=NULL;
    *w=*h=0;
    if (!nc_pm_describe(obj,&bitmap)) return 0;
    if (bitmap.alpha && (!nc_pm_describe(bitmap.alpha,&mask) ||
        mask.alpha || mask.key || mask.channels!=1 || mask.indexed ||
        mask.w!=bitmap.w || mask.h!=bitmap.h)) return 0;
    unsigned *image=nc_pm_read(obj,&bitmap);
    if (!image) return 0;
    if (bitmap.alpha) {
        unsigned *alpha=nc_pm_read(bitmap.alpha,&mask);
        if (!alpha) {
            release_block(image);
            return 0;
        }
        for (int i=0;i<bitmap.w*bitmap.h;++i)
            image[i]=(image[i]&0xffffffu) | (alpha[i]<<24);
        release_block(alpha);
    }
    *pixels=image;
    *w=bitmap.w;
    *h=bitmap.h;
    return 1;
}
#endif
