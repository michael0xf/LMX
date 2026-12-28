#ifndef NC_IMAGE_PDF_CHECK_H
#define NC_IMAGE_PDF_CHECK_H

/* Verify the compressed stream as well as the decoded pixels. Re-encoding
   the JPEG would lose its original quantisation and metadata. */
static int nc_pdf_check_jpeg(void) {
    unsigned samples[15], *first=NULL, *second=NULL;
    unsigned char *source=NULL, *pdf=NULL, *copy=NULL;
    NcImageJpeg a={0}, b={0};
    int pages,w,h,ok=0;
    for (int i=0;i<15;++i) samples[i]=0xff000000u | (unsigned)i*0x110913u;
    int n=nc_image_encode(".jpg",samples,5,3,&source);
    if (n<=0 || !source ||
        nc_image_decode_source(source,n,0,&pages,&first,&w,&h,&a)!=1 ||
        !first || pages!=1 || w!=5 || h!=3 ||
        a.size!=n || !a.data || memcmp(a.data,source,n)) goto done;
    int len=nc_image_encode_source(".pdf",first,w,h,&a,&pdf);
    if (!pdf || len<=n) goto done;
    int dct=0,original=0;
    for (int i=0;i<len;++i) {
        if (len-i>=10 && !memcmp(pdf+i,"/DCTDecode",10)) dct=1;
        if (dct && len-i>=n && !memcmp(pdf+i,source,n)) { original=1; break; }
    }
    if (!original || nc_image_decode_source(pdf,len,0,&pages,&second,&w,&h,&b)!=1 ||
        !second || pages!=1 || w!=5 || h!=3 || memcmp(first,second,sizeof samples) ||
        b.size!=n || !b.data || memcmp(b.data,source,n)) goto done;
    ok=nc_image_encode_source(".jpg",second,w,h,&b,&copy)==n &&
       copy && !memcmp(copy,source,n);
done:
    nc_image_free(first); nc_image_free(second);
    nc_image_release(a.data); nc_image_release(b.data);
    nc_image_release(source); nc_image_release(pdf); nc_image_release(copy);
    return ok;
}

/* Independent two-page PDF. Both pages inherit the same resources. Only
   the Do operator selects the image. The original dimensions are 2 x 1
   (uncompressed) and 1 x 2 (Flate), unrelated to paper size and margins. */
static int nc_pdf_check_pages(void) {
    static const unsigned char file[] =
        "%PDF-1.4\n"
        "1 0 obj\n"
        "<< /Type /Catalog /Pages 2 0 R >>\n"
        "endobj\n"
        "2 0 obj\n"
        "<< /Type /Pages /Kids [3 0 R 4 0 R] /Count 2 /MediaBox [0 0 612 792]\n"
        "/Resources << /XObject << /A 7 0 R /B 8 0 R >> >> >>\n"
        "endobj\n"
        "3 0 obj\n"
        "<< /Type /Page /Parent 2 0 R /Contents 5 0 R >>\n"
        "endobj\n"
        "4 0 obj\n"
        "<< /Type /Page /Parent 2 0 R /Contents 6 0 R >>\n"
        "endobj\n"
        "5 0 obj\n"
        "<< /Length 28 >>\n"
        "stream\n"
        "q 450 0 0 225 5 6 cm /A Do Q\n"
        "endstream\n"
        "endobj\n"
        "6 0 obj\n"
        "<< /Length 28 >>\n"
        "stream\n"
        "q 200 0 0 400 7 8 cm /B Do Q\n"
        "endstream\n"
        "endobj\n"
        "7 0 obj\n"
        "<< /Type /XObject /Subtype /Image /ColorSpace /DeviceRGB /BitsPerComponent 8 \n"
        "/Width 2 /Height 1 /Length 6 >>\n"
        "stream\n"
        "\377\000\000\000\377\000\n"
        "endstream\n"
        "endobj\n"
        "8 0 obj\n"
        "<< /Type /XObject /Subtype /Image /ColorSpace /DeviceRGB /BitsPerComponent 8 \n"
        "/Width 1 /Height 2 /Filter /FlateDecode /Length 14 >>\n"
        "stream\n"
        "x\234c`\370\377\377?\003\000\010\375\002\376\n"
        "endstream\n"
        "endobj\n"
        "xref\n"
        "0 9\n"
        "0000000000 65535 f \n"
        "0000000009 00000 n \n"
        "0000000058 00000 n \n"
        "0000000195 00000 n \n"
        "0000000258 00000 n \n"
        "0000000321 00000 n \n"
        "0000000399 00000 n \n"
        "0000000477 00000 n \n"
        "0000000626 00000 n \n"
        "trailer\n"
        "<< /Size 9 /Root 1 0 R >>\n"
        "startxref\n"
        "805\n"
        "%%EOF\n";
    static const unsigned expected[2][2]={{0xffff0000u,0xff00ff00u},{0xff0000ffu,0xffffff00u}};
    for (int page=0;page<2;++page) {
        int w,h,pages;
        unsigned *pixels=NULL;
        int ok=nc_image_decode_page(file,sizeof file-1,page,&pages,&pixels,&w,&h)==1 &&
               pixels && pages==2 && w==2-page && h==1+page &&
               !memcmp(pixels,expected[page],sizeof expected[page]);
        nc_image_free(pixels);
        if (!ok) return 0;
    }
    return reject_page(file,sizeof file-1,2);
}

/* An SVG from another writer can have a different viewport, attribute
   order and namespace spelling. Recover its embedded PNG at native size. */
static int nc_pdf_check_svg(void) {
    static const unsigned char svg[] =
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 100'>"
        "<image href='data:image/png;base64,"
        "iVBORw0KGgoAAAANSUhEUgAAAAIAAAABCAIAAAB7QOjdAAAAD0lE"
        "QVR4nGP4z8DA8J8BAAf/Af8Bf4mnAAAAAElFTkSuQmCC"
        "' height='100' width='200'/></svg>";
    int w,h;
    unsigned *pixels=NULL;
    int ok=nc_image_decode(svg,sizeof svg-1,&pixels,&w,&h) && pixels &&
           w==2 && h==1 && pixels[0]==0xffff0000u && pixels[1]==0xff00ff00u;
    nc_image_free(pixels);
    return ok;
}

static int nc_pdf_check(void) {
    if (!nc_pdf_check_jpeg()) { fputs("JPEG to PDF byte preservation failed\n",stderr); return 0; }
    if (!nc_pdf_check_pages()) { fputs("PDF raster page selection failed\n",stderr); return 0; }
    if (!nc_pdf_check_svg()) { fputs("SVG raster extraction failed\n",stderr); return 0; }
    return 1;
}
#endif
