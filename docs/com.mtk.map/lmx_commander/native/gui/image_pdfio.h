#ifndef NC_IMAGE_PDFIO_H
#define NC_IMAGE_PDFIO_H
#include <pdfio.h>

/* PDFio's private reader and the image port use the same allocation budget.
   A PDF handle and its objects must be closed on the opening worker. */
typedef struct {
    const unsigned char *data;
    size_t size;
} NcPdfSource;
void *nc_pdfio_alloc(size_t bytes);
void *nc_pdfio_zero(size_t n, size_t bytes);
void *nc_pdfio_resize(void *ptr, size_t bytes);
void nc_pdfio_free(void *ptr);
char *nc_pdfio_strdup(const char *text);

#ifdef PDFIO_PRIVATE_H
/* These overrides only apply to PDFio compilation units. */
#undef strdup
#define strdup nc_pdfio_strdup
#define malloc nc_pdfio_alloc
#define calloc nc_pdfio_zero
#define realloc nc_pdfio_resize
#define free nc_pdfio_free

static inline bool nc_pdfio_attach(pdfio_file_t *pdf) {
    const NcPdfSource *src=pdf->error_data;
    pdf->fd=-1;
    pdf->error_data=NULL;
    if (!src || !pdf->filename) return false;
    pdf->nc_data=src->data;
    pdf->nc_size=src->size;
    pdf->nc_pos=0;
    return true;
}

static inline ssize_t nc_pdfio_read(pdfio_file_t *pdf, void *dst, size_t size) {
    size_t remaining=pdf->nc_size-pdf->nc_pos;
    if (size>remaining) size=remaining;
    if (size) memcpy(dst,pdf->nc_data+pdf->nc_pos,size);
    pdf->nc_pos+=size;
    return (ssize_t)size;
}

static inline off_t nc_pdfio_seek(pdfio_file_t *pdf, off_t offset, int whence) {
    off_t base=whence==SEEK_END ? (off_t)pdf->nc_size :
               whence==SEEK_CUR ? (off_t)pdf->nc_pos : 0;
    if (offset < -base || offset > (off_t)pdf->nc_size-base) {
        errno=EINVAL; /* PDFio retries short files with SEEK_SET. */
        return -1;
    }
    pdf->nc_pos=(size_t)(base+offset);
    return base+offset;
}
#else
/* Included by image.c after the allocator definitions. */
/* PDFio copies even empty dictionaries with a zero-byte allocation. */
void *nc_pdfio_alloc(size_t bytes) { return new_block(bytes ? bytes : 1); }
void *nc_pdfio_zero(size_t n,size_t bytes) { return zero_block(n,bytes); }
void *nc_pdfio_resize(void *p,size_t bytes) { return resize_block(p,bytes); }
void nc_pdfio_free(void *p) { release_block(p); }
char *nc_pdfio_strdup(const char *text) {
    size_t n=strlen(text)+1;
    char *copy=new_block(n);
    if (copy) memcpy(copy,text,n);
    return copy;
}
static bool nc_pdfio_error(pdfio_file_t *pdf,const char *message,void *ctx) {
    (void)pdf; (void)message; (void)ctx;
    return false; /* Do not try repairing a damaged cross-reference table. */
}

static pdfio_file_t *nc_pdfio_open(const unsigned char *data,int size) {
    if (!data || size<16 || size>NC_IMAGE_BYTES || memcmp(data,"%PDF-",5)) return NULL;
    NcPdfSource src={data,(size_t)size};
    pdfio_file_t *pdf=pdfioFileOpen("Paint",NULL,NULL,nc_pdfio_error,&src);
    pdfio_encryption_t encryption;
    if (pdf) {
        pdfioFileGetPermissions(pdf,&encryption);
        if (encryption!=PDFIO_ENCRYPTION_NONE) {
            pdfioFileClose(pdf);
            return NULL;
        }
    }
    return pdf;
}
#endif
#endif
