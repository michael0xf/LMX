/* Small, self-contained SVG profile. Parse XML with the codec's yxml and
   paths (including relative curves and arcs) with the vendored libsvgtiny.
   Only numbers from the current NUL-terminated attribute are accepted. */
#include <yxml.h>
#include <svgtiny.h>

static svgtiny_code svgtiny_parse_number(const char *p,const char **end,float *value){
    double x;
    if(p>=*end || !number(&p,&x) || p>*end) return svgtiny_SVG_ERROR;
    *value=(float)x;
    *end=p;
    return svgtiny_OK;
}
static svgtiny_code svgtiny_parse_none(const char *p,const char *end){
    return end-p==4 && !memcmp(p,"none",4)?svgtiny_OK:svgtiny_SVG_ERROR;
}
#include "svg_path.inc"

static int svg_path(Canvas *c,Matrix m,const char *s){
    float *v=NULL;
    unsigned n=0;
    if(svgtiny_parse_path_data(s,strlen(s),&v,&n)!=svgtiny_OK) return 0;
    int ok=n && v[0]==svgtiny_PATH_MOVE;
    for(unsigned i=0;i<n && ok;){
        int cmd=(int)v[i++];
        if(cmd==svgtiny_PATH_CLOSE) ok=CloseFigure(c->dc);
        else if(cmd==svgtiny_PATH_BEZIER && n-i>=6){
            double args[6];
            for(int j=0;j<6;j++) args[j]=v[i++];
            ok=curve(c,m,args);
        }else if((cmd==svgtiny_PATH_MOVE || cmd==svgtiny_PATH_LINE) && n-i>=2){
            ok=vertex(c,m,v[i],v[i+1],cmd==svgtiny_PATH_MOVE);
            i+=2;
        }else ok=0;
    }
    free(v);
    return ok;
}
static char *strip(char *s){
    while(isspace((unsigned char)*s)) s++;
    char *end=s+strlen(s);
    while(end>s && isspace((unsigned char)end[-1])) *--end=0;
    return s;
}
static int svg_color(const char *s,COLORREF *out){
    static const struct { const char *name; unsigned rgb; } names[]={
        {"black",0},{"white",0xffffff},{"red",0xff0000},{"green",0x008000},
        {"blue",255},{"yellow",0xffff00},{"cyan",65535},{"aqua",65535},
        {"orange",0xffa500},{"magenta",0xff00ff},{"fuchsia",0xff00ff},
        {"gray",0x808080},{"grey",0x808080},{"silver",0xc0c0c0},
        {"lime",0x00ff00},{"navy",128},{"teal",0x008080},{"maroon",0x800000},
        {"purple",0x800080},{"olive",0x808000},{NULL,0}
    };
    unsigned rgb;
    if(!_stricmp(s,"none")){ *out=CLR_INVALID; return 1; }
    if(*s=='#'){
        int n=strlen(++s);
        if((n!=3 && n!=6) || strspn(s,"0123456789abcdefABCDEF")!=(size_t)n) return 0;
        rgb=strtoul(s,NULL,16);
        if(n==3) rgb=((rgb&0xf00)<<8 | (rgb&0xf0)<<4 | (rgb&15))*17;
    }else if(!strncmp(s,"rgb(",4)){
        double x[3];
        s+=4;
        for(int i=0;i<3;i++) if(!number(&s,x+i) || x[i]<0 || x[i]>255) return 0;
        *out=RGB(coord(x[0]),coord(x[1]),coord(x[2]));
        return !strcmp(s,")");
    }else{
        int i=0;
        while(names[i].name && _stricmp(s,names[i].name)) i++;
        if(!names[i].name) return 0;
        rgb=names[i].rgb;
    }
    *out=RGB(rgb>>16,rgb>>8,rgb);
    return 1;
}
static int svg_transform(Matrix *m,const char *s){
    while(*s){
        s+=strspn(s,", \n\t\r");
        if(!*s) break;
        const char *name=s;
        s=strchr(s,'(');
        if(!s) return 0;
        int len=s++-name,n=0;
        double v[6];
        while(n<6 && number(&s,v+n)) n++;
        s+=strspn(s," \n\t\r");
        if(*s++!=')') return 0;
        Matrix t=identity;
        if(len==9 && !memcmp(name,"translate",9) && (n==1 || n==2)){
            t.x=v[0]; t.y=n==2?v[1]:0;
        }else if(len==5 && !memcmp(name,"scale",5) && (n==1 || n==2)){
            t.a=v[0]; t.d=n==2?v[1]:v[0];
        }else if(len==6 && !memcmp(name,"matrix",6) && n==6)
            t=(Matrix){v[0],v[1],v[2],v[3],v[4],v[5]};
        else if(len==6 && !memcmp(name,"rotate",6) && (n==1 || n==3)){
            double a=v[0]*M_PI/180;
            t.a=t.d=cos(a); t.b=sin(a); t.c=-t.b;
            if(n==3){
                t.x=v[1]*(1-t.a)-v[2]*t.c;
                t.y=v[2]*(1-t.d)-v[1]*t.b;
            }
        }else return 0;
        *m=compose(*m,t);
    }
    return 1;
}

typedef struct {
    char tag[24],key[64],style[1024];
    int len;
    double x,y,w,h,rx,ry,x2,y2,view[4];
    Matrix transform;
    char path[65536],value[65536];
} Element;
static int svg_attr(Element *e,Style *s,const char *key,char *value){
    const char *v=strip(value);
    if(!strcmp(key,"fill")) return svg_color(v,&s->fill);
    if(!strcmp(key,"stroke")) return svg_color(v,&s->stroke);
    if(!strcmp(key,"fill-rule")){
        s->evenodd=!strcmp(v,"evenodd");
        return s->evenodd || !strcmp(v,"nonzero");
    }
    if(!strcmp(key,"transform")) return svg_transform(&e->transform,v);
    if(!strcmp(key,"d") || !strcmp(key,"points")){
        strcpy(e->path,v);
        return 1;
    }
    if(!strcmp(key,"viewBox")){
        for(int i=0;i<4;i++) if(!number(&v,e->view+i)) return 0;
        return !*v && e->view[2]>0 && e->view[3]>0;
    }
    struct { const char *key; double *dst; } fields[]={
        {"width",&e->w},{"height",&e->h},{"x",&e->x},{"y",&e->y},
        {"cx",&e->x},{"cy",&e->y},{"x1",&e->x},{"y1",&e->y},
        {"x2",&e->x2},{"y2",&e->y2},{"rx",&e->rx},{"ry",&e->ry},
        {"r",&e->rx},{"stroke-width",&s->width},{NULL,NULL}
    };
    for(int i=0;fields[i].key;i++)
        if(!strcmp(key,fields[i].key))
            return number(&v,fields[i].dst) && (!*v || !strcmp(v,"px"));
    return !strncmp(key,"xmlns",5) || !strcmp(key,"version") || !strcmp(key,"id") ||
           !strncmp(key,"data-",5) || !strncmp(key,"aria-",5) || !strcmp(key,"role");
}
static int svg_shape(Canvas *c,Element *e,Style *s,int white){
    for(char *p=e->style;*p;){
        char *end=strchr(p,';');
        if(end) *end++=0;
        char *value=strchr(p,':');
        if(!value){
            if(!*strip(p) && !end) break;
            return 0;
        }
        *value++=0;
        if(!svg_attr(e,s,strip(p),value)) return 0;
        if(!end) break;
        p=end;
    }
    const char *tag=e->tag;
    if(!strcmp(tag,"svg")){
        double *v=e->view;
        double w=e->w?e->w:(v[2]?v[2]:300),h=e->h?e->h:(v[3]?v[3]:150);
        if(!canvas(c,w,h,white)) return 0;
        double z=v[2]?min(w/v[2],h/v[3]):1;
        double x=v[2]?(w-z*v[2])/2-z*v[0]:0,y=v[3]?(h-z*v[3])/2-z*v[1]:0;
        s->m=(Matrix){z*c->scale,0,0,z*c->scale,x*c->scale,y*c->scale};
    }
    Matrix m=s->m=compose(s->m,e->transform);
    if(!strcmp(tag,"svg") || !strcmp(tag,"g")) return 1;
    if(!c->dc || !BeginPath(c->dc)) return 0;
    double x=e->x,y=e->y;
    if(!strcmp(tag,"rect")){
        if(e->rx || e->ry || e->w<=0 || e->h<=0 || !box(c,m,x,y,e->w,e->h)) return 0;
    }else if(!strcmp(tag,"line")){
        if(!vertex(c,m,x,y,1) || !vertex(c,m,e->x2,e->y2,0)) return 0;
    }else if(!strcmp(tag,"path")){
        if(!svg_path(c,m,e->path)) return 0;
    }else if(!strcmp(tag,"polygon") || !strcmp(tag,"polyline")){
        const char *p=e->path;
        int n=0;
        while(*p){
            if(!number(&p,&x) || !number(&p,&y) || !vertex(c,m,x,y,!n++)) return 0;
        }
        if(n<2 || (!strcmp(tag,"polygon") && !CloseFigure(c->dc))) return 0;
    }else if(!strcmp(tag,"circle") || !strcmp(tag,"ellipse")){
        double rx=e->rx,ry=!strcmp(tag,"circle")?rx:e->ry;
        double a=rx*0.55228475,b=ry*0.55228475;
        double arcs[][6]={{x+rx,y+b,x+a,y+ry,x,y+ry},{x-a,y+ry,x-rx,y+b,x-rx,y},
                          {x-rx,y-b,x-a,y-ry,x,y-ry},{x+a,y-ry,x+rx,y-b,x+rx,y}};
        if(rx<=0 || ry<=0 || !vertex(c,m,x+rx,y,1)) return 0;
        for(int i=0;i<4;i++) if(!curve(c,m,arcs[i])) return 0;
        if(!CloseFigure(c->dc)) return 0;
    }else return 0;
    return finish(c,*s,strcmp(tag,"line")!=0,s->width>0);
}
static int svg_render(Canvas *c,const unsigned char *src,int bytes,int white){
    yxml_t xml;
    unsigned char stack[4096];
    yxml_init(&xml,stack,sizeof stack);
    Style state[33]={{identity,0,CLR_INVALID,1,0}};
    Element e;
    int depth=0,pending=0,skip=0,shapes=0;
    if(bytes>4*1024*1024) return 0;
    for(int i=0;i<bytes;i++){
        yxml_ret_t ev=yxml_parse(&xml,src[i]);
        if(ev<0) return 0;
        if((ev==YXML_ELEMSTART || ev==YXML_ELEMEND) && pending){
            if(!svg_shape(c,&e,state+depth,white)) return 0;
            pending=0;
        }
        if(ev==YXML_ELEMSTART){
            if(++depth>32 || ++shapes>8192) return 0;
            if(skip) continue;
            if((depth==1)!=(!strcmp(xml.elem,"svg"))) return 0;
            if(!strcmp(xml.elem,"title") || !strcmp(xml.elem,"desc") || !strcmp(xml.elem,"metadata")){
                skip=depth;
                continue;
            }
            if(strlen(xml.elem)>=sizeof e.tag) return 0;
            state[depth]=state[depth-1];
            /* Reuse the large attribute buffers without clearing 128 KiB per tag. */
            memset(&e,0,offsetof(Element,path));
            e.path[0]=0;
            e.transform=identity;
            strcpy(e.tag,xml.elem);
            pending=1;
        }else if(ev==YXML_ELEMEND){
            if(depth<1) return 0;
            if(skip==depth) skip=0;
            depth--;
        }else if(skip) continue;
        else if(ev==YXML_ATTRSTART){
            if(!pending || strlen(xml.attr)>=sizeof e.key) return 0;
            strcpy(e.key,xml.attr);
            e.len=0;
        }else if(ev==YXML_ATTRVAL){
            int n=strlen(xml.data);
            if(e.len+n>=(int)sizeof e.value) return 0;
            memcpy(e.value+e.len,xml.data,n);
            e.len+=n;
        }else if(ev==YXML_ATTREND){
            e.value[e.len]=0;
            if(!strcmp(e.key,"style")){
                if(e.len>=(int)sizeof e.style) return 0;
                strcpy(e.style,e.value);
            }else if(!svg_attr(&e,state+depth,e.key,e.value)) return 0;
        }
    }
    return c->dc && !depth && yxml_eof(&xml)==YXML_OK;
}
