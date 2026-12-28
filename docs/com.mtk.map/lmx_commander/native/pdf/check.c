/* Linux regression for the shared image library. The PTY cases exercise
 * the L2 controls and publish path. Here we can also change the closed file
 * between seal and verification, without racing the Commander actor. */
#ifndef _GNU_SOURCE
#define _GNU_SOURCE
#endif
#include "port_pdf.h"

#define CHECK(test) do { if (!(test)) { \
    fprintf(stderr,"PDF check failed at line %d: %s\n",__LINE__,#test); exit(1); \
} } while (0)

/* An independent PDF containing two content streams on one page, a
 * shared indirect resource dictionary and inherited negative rotation. */
static void sample(const char *path,const char *catalog) {
    FILE *f=fopen(path,"wb");
    CHECK(f);
    long off[10];
    fputs("%PDF-1.4\n",f);
    const char *body[]={
        NULL,NULL,
        "<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 /MediaBox [0 0 310 204]"
        " /CropBox [5 12 290 198] /Rotate -90 /Resources 5 0 R >>",
        "<< /Type /Page /Parent 2 0 R /Contents [7 0 R 8 0 R] >>",
        "<< /Type /Page /Parent 2 0 R /Contents 9 0 R >>",
        "<< /Font << /First 6 0 R >> >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        "q 0 1 0 rg 0 0 90 45 re f Q\n",
        "BT /First 14 Tf 50 100 Td (Alpha) Tj ET\n",
        "BT /First 14 Tf 50 100 Td (Bravo) Tj ET\n"
    };
    for (int i=1;i<10;i++) {
        off[i]=ftell(f);
        fprintf(f,"%d 0 obj\n",i);
        if (i==1) fprintf(f,"<< /Type /Catalog /Pages 2 0 R %s >>",catalog);
        else if (i<7) fputs(body[i],f);
        else fprintf(f,"<< /Length %zu >>\nstream\n%sendstream",strlen(body[i]),body[i]);
        fputs("\nendobj\n",f);
    }
    long start=ftell(f);
    fputs("xref\n0 10\n0000000000 65535 f \n",f);
    for (int i=1;i<10;i++) fprintf(f,"%010ld 00000 n \n",off[i]);
    fprintf(f,"trailer\n<< /Size 10 /Root 1 0 R >>\nstartxref\n%ld\n%%%%EOF\n",start);
    CHECK(!fclose(f));
}

static void photograph(const char *path) {
    unsigned p[32*16];
    for (int i=0;i<32*16;i++) p[i]=i%32<16?0xffff0000u:0xff0000ffu;
    unsigned char *jpg=NULL;
    int n=nc_image_encode(".jpg",p,32,16,&jpg);
    CHECK(n>2 && jpg[0]==255 && jpg[1]==216);
    /* APP1 with orientation=6, 72 dpi on both axes. */
    static const unsigned char exif[]={
        255,225,0,66,'E','x','i','f',0,0,'I','I',42,0,8,0,0,0,3,0,
        18,1,3,0,1,0,0,0,6,0,0,0,
        26,1,5,0,1,0,0,0,50,0,0,0,
        27,1,5,0,1,0,0,0,50,0,0,0,
        0,0,0,0,72,0,0,0,1,0,0,0
    };
    FILE *f=fopen(path,"wb");
    CHECK(f && fwrite(jpg,2,1,f)==1 && fwrite(exif,sizeof exif,1,f)==1 &&
          fwrite(jpg+2,n-2,1,f)==1 && !fclose(f));
    nc_image_release(jpg);
}

static void reordered(NcPdWriter *w) {
    CmdFsStat st;
    unsigned char *data=nc_pd_read(nc_tf_reopen(&w->temp),&st);
    CHECK(data && nc_pdf_verify(w->out,data,(int)st.st_size));
    size_t n=(size_t)st.st_size;
    unsigned char *a=memmem(data,n,"(Alpha) Tj",10),*b=memmem(data,n,"(Bravo) Tj",10);
    CHECK(a && b && b<a && memmem(data,n,"90 45 re f",10) && memmem(data,n,"/Helvetica",10));
    char *kids=memmem(data,n,"/Kids[",6);
    CHECK(kids);
    /* Exchange two equally sized pages with identical rotation. Keep all
     * byte offsets valid. Verification must still distinguish them. */
    char *p=kids+6,*limit=(char *)data+n;
    char *q=memchr(p,'R',(size_t)(limit-p));
    char *end=q?memchr(q+1,'R',(size_t)(limit-q-1)):NULL;
    CHECK(q && end && end-p<80);
    char copy[80];
    memcpy(copy,p,end-p+1);
    memcpy(p,copy+(q-p)+1,end-q);
    memcpy(p+(end-q),copy,q-p+1);
    NcPdfInput *other=nc_pdf_inspect(data,(int)n);
    CHECK(other && nc_pdf_count(other)==4 && !nc_pdf_verify(w->out,data,(int)n));
    nc_pdf_dispose(other);
    nc_pdf_drop(data);
}

static int full(void *ctx,const void *p,size_t n) {
    (void)ctx; (void)p; (void)n;
    return 0;
}

int main(int argc,char **argv) {
    char dir[4096],src[4096],dst[4096],jpg[4096];
    CHECK(argc==2 && *argv[1]=='/' && strlen(argv[1])<4000);
    snprintf(dir,sizeof dir,"%s/check-pdf-XXXXXX",argv[1]);
    CHECK(mkdtemp(dir));
    snprintf(src,sizeof src,"%s/book.pdf",dir);
    snprintf(dst,sizeof dst,"%s/result.pdf",dir);
    snprintf(jpg,sizeof jpg,"%s/input.jpg",dir);
    sample(src,"/AcroForm << /Fields [] >>");
    CHECK(!nc_pd_open(src));
    sample(src,"/Perms << /DocMDP 8 0 R >>");
    CHECK(!nc_pd_open(src));
    sample(src,"");
    photograph(jpg);
    NcPdFile *f=nc_pd_open(src),*photo=nc_pd_open(jpg);
    CHECK(f && photo && nc_pdf_count(f->input)==2 && nc_pdf_rotate(f->input,1)==270);
    CHECK(!nc_pdf_preview(f->input,1,0,0,32,16));
    CHECK(nc_pdf_width(photo->input,1)==16 && nc_pdf_height(photo->input,1)==32);
    NcPdfRaster *r=nc_pdf_preview(photo->input,1,0,0,16,32);
    CHECK(r && (nc_pdf_pixels(r)[0]>>16&255)>220 && (nc_pdf_pixels(r)[511]&255)>220);
    nc_pdf_release(r);
    NcPdWriter *w=nc_pd_begin(dst,NULL);
    CHECK(w && nc_pd_track(w,f) && nc_pd_track(w,photo));
    CHECK(nc_pdf_append(w->out,f->input,2,0,0,18,0));
    CHECK(nc_pdf_append(w->out,f->input,1,0,0,18,0));
    CHECK(nc_pdf_append(w->out,f->input,1,90,0,18,0));
    CHECK(nc_pdf_append(w->out,photo->input,1,0,1,18,0));
    CHECK(nc_pdf_seal(w->out) && nc_pd_check(w) && nc_pd_unchanged(w));
    reordered(w);
    CHECK(nc_tf_commit(&w->temp,dst,NULL)==1);
    nc_pd_cleanup(w);
    NcPdFile *result=nc_pd_open(dst);
    CHECK(result && nc_pdf_count(result->input)==4 && nc_pdf_width(result->input,2)==310);
    CHECK(nc_pdf_rotate(result->input,2)==270 && nc_pdf_rotate(result->input,3)==0);
    CHECK(nc_pdf_width(result->input,4)==16 && nc_pdf_height(result->input,4)==32);
    NcPdfOutput *bad=nc_pdf_create(full,NULL);
    CHECK(!bad || !nc_pdf_append(bad,photo->input,1,0,0,0,0) || !nc_pdf_seal(bad));
    nc_pdf_destroy(bad);
    w=nc_pd_begin(dst,&result->stamp);
    CHECK(w && !nc_pd_track(w,result) && nc_pd_track(w,f));
    CHECK(nc_pdf_append(w->out,f->input,1,0,0,0,0) && !unlink(src));
    CHECK(nc_pdf_seal(w->out) && nc_pd_check(w) && !nc_pd_unchanged(w));
    nc_pd_cleanup(w);
    CHECK(nc_tf_current(&result->stamp,dst));
    nc_pd_close(result);
    nc_pd_close(photo);
    nc_pd_close(f);
    CHECK(!unlink(jpg) && !unlink(dst) && !rmdir(dir));
    puts("PASS PDF inherited resources, turn, ordering, EXIF, forms and failed writes");
    return 0;
}
