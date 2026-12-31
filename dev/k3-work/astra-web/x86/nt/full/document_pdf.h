/* Preview a bounded subset of PDF graphics after the normal scan extractor.
   PDFio and the portable codec handle object references and decompression.
   Anything beyond solid paths and simple horizontal base-font text fails
   the whole page, leaving the viewer free to navigate to the next page. */
#include <pdfio.h>
pdfio_file_t *nt_pdf_open(const unsigned char *,int);
int nt_pdf_bytes(pdfio_obj_t *,int,unsigned char **);
void nc_pdfio_free(void *);

static pdfio_dict_t *pdf_dict(pdfio_dict_t *parent,const char *key){
    if(!parent) return NULL;
    pdfio_obj_t *obj=pdfioDictGetObj(parent,key);
    return obj?pdfioObjGetDict(obj):pdfioDictGetDict(parent,key);
}
typedef struct {
    Style style;
    double size,leading;
    const char *font;
    int ansi;
} PdfState;
static int pdf_label(Canvas *c,PdfState *s,Matrix tm,double *offset,const char *text){
    Matrix m=compose(s->style.m,tm);
    POINT origin;
    if(!s->font || m.b || m.c || !(m.a>0 && m.d<0 && fabs(m.a+m.d)<0.001) ||
       !point(m,*offset,0,&origin)) return 0;
    const char *font=s->font,*family=NULL;
    if(!strncmp(font,"Helvetica",9)) family="Arial";
    if(!strncmp(font,"Times-",6)) family="Times New Roman";
    if(!strncmp(font,"Courier",7)) family="Courier New";
    if(!family || !(m.a*s->size>=1 && m.a*s->size<=2048)) return 0;
    WCHAR chars[2048];
    int len=0;
    for(;*text;text++){
        int ch=(unsigned char)*text;
        if(ch<32 || ch==127 || len==2048 || (!s->ansi && ch>=128)) return 0;
        if(!MultiByteToWideChar(1252,0,text,1,chars+len,1)) return 0;
        len++;
    }
    if(!len) return 1;
    HFONT f=CreateFontA(-coord(m.a*s->size),0,0,0,strstr(font,"Bold")?FW_BOLD:FW_NORMAL,
             strstr(font,"Italic")!=NULL || strstr(font,"Oblique")!=NULL,0,0,ANSI_CHARSET,
             OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,DEFAULT_QUALITY,DEFAULT_PITCH,family);
    if(!f) return 0;
    HGDIOBJ old=SelectObject(c->dc,f);
    SIZE size;
    int ok=old && SetTextColor(c->dc,s->style.fill)!=CLR_INVALID &&
           GetTextExtentPoint32W(c->dc,chars,len,&size) &&
           TextOutW(c->dc,origin.x,origin.y,chars,len);
    if(ok) *offset+=size.cx/m.a;
    if(old) SelectObject(c->dc,old);
    DeleteObject(f);
    return ok;
}
static const char *pdf_literal(const char *p,char *text,size_t limit){
    int depth=1;
    while(*p){
        unsigned char ch=*p++;
        if(ch=='(') depth++;
        if(ch==')' && !--depth){*text=0; return p;}
        if(ch=='\\'){
            if(!*p) return NULL;
            ch=*p++;
            if(ch>='0' && ch<='7'){
                ch-='0';
                for(int i=0;i<2 && *p>='0' && *p<='7';i++) ch=8*ch+(*p++-'0');
            }else if(ch!='\\' && ch!='(' && ch!=')') return NULL;
        }
        if(!ch || limit--<=1) return NULL;
        *text++=ch;
    }
    return NULL;
}
static int pdf_paint(Canvas *c,pdfio_dict_t *fonts,Matrix base,const char *p){
    PdfState state[33]={{{base,0,0,1,0},0,0,NULL,0}};
    int depth=0,path=0,bt=0,n=0,kind=0;
    double arg[6],offset=0;
    Matrix line=identity;
    char string[2049],op[16];
    while(*p){
        if(isspace((unsigned char)*p)){p++;continue;}
        if(*p=='%'){p+=strcspn(p,"\r\n");continue;}
        if(++c->commands>131072) return 0;
        if(*p=='('){
            if(!bt || kind || n) return 0;
            p=pdf_literal(p+1,string,sizeof string);
            if(!p) return 0;
            kind=1;
            continue;
        }
        if(*p=='/'){
            if(!bt || kind || n) return 0;
            size_t len=strcspn(++p," \t\r\n\f()<>[]{}/%");
            if(len==0 || len>=sizeof string) return 0;
            memcpy(string,p,len); string[len]=0; p+=len;
            kind=2;
            continue;
        }
        if(strchr("0123456789+-.",*p)){
            if(n>=6 || !number(&p,arg+n)) return 0;
            n++;
            continue;
        }
        size_t len=strcspn(p," \t\r\n\f()<>[]{}/%");
        if(!len || len>=sizeof op) return 0;
        memcpy(op,p,len); op[len]=0; p+=len;
        PdfState *s=state+depth;
        Style *z=&s->style;
        Matrix m=z->m;
#define OP(name,count) (n==(count) && !strcmp(op,(name)))
        if(kind==2 && OP("Tf",1)){
            pdfio_dict_t *font=pdf_dict(fonts,string);
            if(!font || !(s->font=pdfioDictGetName(font,"BaseFont"))) return 0;
            const char *enc=pdfioDictGetName(font,"Encoding");
            s->ansi=enc && !strcmp(enc,"WinAnsiEncoding");
            if(pdfioDictGetType(font,"Encoding")!=PDFIO_VALTYPE_NONE && !s->ansi) return 0;
            s->size=arg[0];
        }else if(kind==1 && OP("Tj",0)){
            if(!pdf_label(c,s,line,&offset,string)) return 0;
        }else if(kind) return 0;
        else if(!bt && OP("BT",0)){ bt=1; line=identity; offset=0; }
        else if(bt && OP("ET",0)) bt=0;
        else if(bt && OP("TL",1)) s->leading=arg[0];
        else if(bt && (OP("Td",2) || OP("TD",2) || OP("T*",0))){
            if(*op=='T' && op[1]=='D') s->leading=-arg[1];
            line=compose(line,(Matrix){1,0,0,1,n?arg[0]:0,n?arg[1]:-s->leading});
            offset=0;
        }else if(OP("cm",6) || (bt && OP("Tm",6))){
            Matrix t={arg[0],arg[1],arg[2],arg[3],arg[4],arg[5]};
            if(*op=='T'){ line=t; offset=0; }
            else z->m=compose(m,t);
        }else if(OP("g",1) || OP("G",1) || OP("rg",3) || OP("RG",3)){
            if(n==1) arg[1]=arg[2]=arg[0];
            for(int i=0;i<3;i++) if(arg[i]<0 || arg[i]>1) return 0;
            COLORREF rgb=RGB(coord(arg[0]*255),coord(arg[1]*255),coord(arg[2]*255));
            if(*op=='g' || *op=='r') z->fill=rgb;
            else z->stroke=rgb;
        }else if(bt) return 0;
        else if(OP("q",0) && depth<32){state[depth+1]=*s;depth++;}
        else if(OP("Q",0) && depth) depth--;
        else if(OP("w",1) && arg[0]>=0) z->width=arg[0];
        else if(OP("n",0)){ if(path && !AbortPath(c->dc)) return 0; path=0; }
        else{
            if(!path && !BeginPath(c->dc)) return 0;
            path=1;
            if(OP("re",4)){
                if(!box(c,m,arg[0],arg[1],arg[2],arg[3])) return 0;
            }else if(OP("m",2) || OP("l",2)){
                if(!vertex(c,m,arg[0],arg[1],*op=='m')) return 0;
            }else if(OP("c",6)){
                if(!curve(c,m,arg)) return 0;
            }else if(OP("h",0)){
                if(!CloseFigure(c->dc)) return 0;
            }else if(OP("S",0) || OP("s",0) || OP("f",0) || OP("F",0) ||
                     OP("f*",0) || OP("B",0) || OP("B*",0) || OP("b",0) || OP("b*",0)){
                if((*op=='s' || *op=='b') && !CloseFigure(c->dc)) return 0;
                z->evenodd=op[1]=='*';
                if(!finish(c,*z,*op!='S' && *op!='s',*op!='f' && *op!='F')) return 0;
                path=0;
            }else return 0;
        }
#undef OP
        kind=n=0;
    }
    return !path && !bt && !depth && !kind && !n;
}

static int pdf_sheet(Canvas *c,pdfio_dict_t *sheet){
    if(!sheet || pdfioDictGetType(sheet,"Annots")!=PDFIO_VALTYPE_NONE ||
       pdfioDictGetType(sheet,"UserUnit")!=PDFIO_VALTYPE_NONE) return 0;
    pdfio_dict_t *resources=NULL,*parent=sheet;
    pdfio_rect_t media,crop,*paper=NULL,*clip=NULL;
    for(int depth=0;parent && depth<32;depth++,parent=pdf_dict(parent,"Parent")){
        if(pdfioDictGetNumber(parent,"Rotate")!=0) return 0;
        if(!paper) paper=pdfioDictGetRect(parent,"MediaBox",&media);
        if(!clip) clip=pdfioDictGetRect(parent,"CropBox",&crop);
        if(!resources) resources=pdf_dict(parent,"Resources");
    }
    if(clip) paper=clip;
    if(!paper || !canvas(c,paper->x2-paper->x1,paper->y2-paper->y1,1)) return 0;
    double k=c->scale;
    Matrix m={k,0,0,-k,-k*paper->x1,k*paper->y2};
    pdfio_obj_t *object=pdfioDictGetObj(sheet,"Contents");
    pdfio_array_t *list=object?pdfioObjGetArray(object):pdfioDictGetArray(sheet,"Contents");
    size_t count=list?pdfioArrayGetSize(list):1;
    if(!count || count>64) return 0;
    int ok=0,used=0,limit=1024*1024;
    char *data=malloc(limit+1);
    if(!data) return 0;
    for(size_t i=0;i<count;i++){
        pdfio_obj_t *obj=list?pdfioArrayGetObj(list,i):object;
        unsigned char *bytes=NULL;
        if(!obj || used>=limit-1) goto done;
        int n=nt_pdf_bytes(obj,limit-used-1,&bytes);
        if(n<=0) goto done;
        memcpy(data+used,bytes,n);
        nc_pdfio_free(bytes);
        used+=n;
        data[used++]='\n';
    }
    data[used]=0;
    if(!memchr(data,0,used)) ok=pdf_paint(c,pdf_dict(resources,"Font"),m,data);
done:
    free(data);
    return ok;
}
static int pdf_render(Canvas *c,const unsigned char *src,int bytes,int page){
    pdfio_file_t *pdf=nt_pdf_open(src,bytes);
    if(!pdf) return 0;
    pdfio_obj_t *obj=pdfioFileGetPage(pdf,page);
    int ok=obj && pdf_sheet(c,pdfioObjGetDict(obj));
    pdfioFileClose(pdf);
    return ok;
}
