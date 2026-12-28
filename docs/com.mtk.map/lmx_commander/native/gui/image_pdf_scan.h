#ifndef NC_IMAGE_PDF_SCAN_H
#define NC_IMAGE_PDF_SCAN_H

/* Find the single raster actually drawn by a page. A resource dictionary can
   also contain unused images, masks, and images from other pages. Follow Do
   by name, including through a Form, rather than taking the first XObject.
   The page transform describes the placement on paper. Extraction keeps
   the original pixel grid, independent of the paper size and margins. */
typedef struct {
    pdfio_obj_t *image;
    int budget, streams;
} NcPdfScan;

static pdfio_dict_t *nc_scan_dict(pdfio_dict_t *dict,const char *key) {
    if (!dict) return NULL;
    pdfio_dict_t *child=pdfioDictGetDict(dict,key);
    if (child) return child;
    pdfio_obj_t *obj=pdfioDictGetObj(dict,key);
    return obj ? pdfioObjGetDict(obj) : NULL;
}

static int nc_scan_delimiter(unsigned c) {
    return nc_pm_space(c) || c==0 || strchr("()<>[]{}/%",(int)c)!=NULL;
}
static int nc_scan_hex(unsigned c) {
    if (c>='0' && c<='9') return c-'0';
    if (c>='A' && c<='F') return c-'A'+10;
    if (c>='a' && c<='f') return c-'a'+10;
    return -1;
}

/* Restricted operand and operator reader. No execution or font processing.
   Unknown drawing, visible text, or multiple images require page rendering.
   ReportLab writes an empty BT /F1 12 Tf 14.4 TL ET even on image-only pages. */
static int nc_scan_stream(NcPdfScan *scan,pdfio_obj_t *stream,
                          pdfio_dict_t *resources,int depth) {
    if (!stream || depth>8 || ++scan->streams>64 || scan->budget<=0) return 0;
    unsigned char *s=NULL;
    int n=nc_pdf_bytes(stream,scan->budget,&s);
    if (!n) return 0;
    scan->budget-=n;
    char name[256]={0};
    int ok=0;
    for (int i=0;i<n;) {
        unsigned ch=s[i++];
        if (nc_pm_space(ch) || !ch) continue;
        if (ch=='%') {
            while (i<n && s[i]!='\r' && s[i]!='\n') ++i;
            continue;
        }
        if (ch=='/') {
            int len=0;
            while (i<n && !nc_scan_delimiter(s[i])) {
                unsigned c=s[i++];
                if (c=='#') {
                    if (n-i<2) goto done;
                    int a=nc_scan_hex(s[i]), b=nc_scan_hex(s[i+1]);
                    if (a<0 || b<0) goto done;
                    c=(unsigned)(a*16+b);
                    i+=2;
                }
                if (!c || len+1>=(int)sizeof name) goto done;
                name[len++]=(char)c;
            }
            name[len]=0;
            continue;
        }
        if (nc_scan_delimiter(ch)) goto done;
        int start=i-1;
        while (i<n && !nc_scan_delimiter(s[i])) ++i;
        int size=i-start;
        if (size==2 && !memcmp(s+start,"Do",2)) {
            if (scan->image || !*name) goto done;
            pdfio_dict_t *objects=nc_scan_dict(resources,"XObject");
            pdfio_obj_t *obj=objects ? pdfioDictGetObj(objects,name) : NULL;
            if (!obj) goto done;
            pdfio_dict_t *dict=pdfioObjGetDict(obj);
            if (!dict) goto done;
            const char *type=pdfioDictGetName(dict,"Subtype");
            if (nc_pm_is(type,"Image")) scan->image=obj;
            else if (nc_pm_is(type,"Form")) {
                pdfio_dict_t *local=nc_scan_dict(dict,"Resources");
                if (!nc_scan_stream(scan,obj,local ? local : resources,depth+1)) goto done;
            } else goto done;
        } else if ((ch>='0' && ch<='9') || ch=='.' || ch=='-' || ch=='+') {
            for (int j=start+1;j<i;++j)
                if ((s[j]<'0' || s[j]>'9') && s[j]!='.') goto done;
        } else {
            static const char *const allowed[]={
                "q","Q","cm","BT","ET","Tf","TL","Tm","Td","TD","Tr","Ts","Tc","Tw","Tz",
                "ri","i","g","G","rg","RG","k","K","w","J","j","M","BMC","EMC"
            };
            size_t op=0;
            while (op<sizeof allowed/sizeof *allowed &&
                   ((size_t)size!=strlen(allowed[op]) || memcmp(s+start,allowed[op],size))) ++op;
            if (op==sizeof allowed/sizeof *allowed) goto done;
        }
        name[0]=0;
    }
    ok=1;
done:
    release_block(s);
    return ok;
}

static int nc_pdf_scan(const unsigned char *input,int bytes,int page,int *pages,
                       unsigned **pixels,int *width,int *height,NcImageJpeg *original) {
    pdfio_file_t *pdf=nc_pdfio_open(input,bytes);
    if (!pdf) return 0;
    int ok=0;
    size_t total=pdfioFileGetNumPages(pdf);
    if (total>INT_MAX) goto done;
    *pages=(int)total; /* Still allow paging past a text or vector cover. */
    if ((size_t)page>=total) goto done;
    pdfio_obj_t *sheet=pdfioFileGetPage(pdf,(size_t)page);
    pdfio_dict_t *dict=sheet ? pdfioObjGetDict(sheet) : NULL;
    if (!dict) goto done;
    if (pdfioDictGetType(dict,"Annots")!=PDFIO_VALTYPE_NONE) {
        pdfio_array_t *annotations=nc_pm_array(dict,"Annots");
        if (!annotations || pdfioArrayGetSize(annotations)) goto done;
    }
    pdfio_dict_t *resources=NULL;
    pdfio_dict_t *parent=dict;
    for (int i=0;i<32 && parent && !resources;++i) {
        resources=nc_scan_dict(parent,"Resources");
        if (!resources) parent=nc_scan_dict(parent,"Parent");
    }
    if (!resources) goto done;
    NcPdfScan scan={NULL,1024*1024,0};
    pdfio_array_t *list=nc_pm_array(dict,"Contents");
    if (list) {
        size_t size=pdfioArrayGetSize(list);
        if (!size || size>64) goto done;
        for (size_t i=0;i<size;++i)
            if (!nc_scan_stream(&scan,pdfioArrayGetObj(list,i),resources,0)) goto done;
    } else if (!nc_scan_stream(&scan,pdfioDictGetObj(dict,"Contents"),resources,0)) goto done;
    if (!scan.image || !nc_pdf_bitmap(scan.image,pixels,width,height)) goto done;
    if (original) original->size=nc_pdf_jpeg(scan.image,&original->data);
    ok=1;
done:
    pdfioFileClose(pdf);
    return ok;
}
#endif
