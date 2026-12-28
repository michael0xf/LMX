#ifndef NC_PDF_API_H
#define NC_PDF_API_H

#include <stddef.h>
#include "../gui/image.h"

/* The codecs see bytes and a synchronous write callback only. Source bytes
 * belong to the file owner and must outlive every page copy in progress. */
typedef struct NcPdfInput NcPdfInput;
typedef struct NcPdfOutput NcPdfOutput;
typedef struct NcPdfRaster NcPdfRaster;
typedef int (*NcPdfSink)(void *,const void *,size_t);
NC_IMAGE_API unsigned char *nc_pdf_buffer(size_t);
NC_IMAGE_API void nc_pdf_drop(unsigned char *);
NC_IMAGE_API NcPdfInput *nc_pdf_inspect(const unsigned char *,int);
NC_IMAGE_API void nc_pdf_dispose(NcPdfInput *);
NC_IMAGE_API int nc_pdf_count(const NcPdfInput *);
NC_IMAGE_API int nc_pdf_kind(const NcPdfInput *);
NC_IMAGE_API int nc_pdf_width(const NcPdfInput *,int);
NC_IMAGE_API int nc_pdf_height(const NcPdfInput *,int);
NC_IMAGE_API int nc_pdf_rotate(const NcPdfInput *,int);
NC_IMAGE_API NcPdfRaster *nc_pdf_preview(const NcPdfInput *,int,int,unsigned,int,int);
NC_IMAGE_API unsigned *nc_pdf_pixels(NcPdfRaster *);
NC_IMAGE_API int nc_pdf_columns(NcPdfRaster *);
NC_IMAGE_API int nc_pdf_rows(NcPdfRaster *);
NC_IMAGE_API void nc_pdf_release(NcPdfRaster *);
NC_IMAGE_API NcPdfOutput *nc_pdf_create(NcPdfSink,void *);
NC_IMAGE_API int nc_pdf_append(NcPdfOutput *,NcPdfInput *,int,int,int,int,unsigned);
NC_IMAGE_API int nc_pdf_seal(NcPdfOutput *);
NC_IMAGE_API int nc_pdf_verify(NcPdfOutput *,const unsigned char *,int);
NC_IMAGE_API void nc_pdf_destroy(NcPdfOutput *);
#endif
