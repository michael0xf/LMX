/* Windows and Linux documents use UTF-8. Native DOS files retain the
   current single-byte page when their prefix is not valid UTF-8. */
#ifndef LMX_DOS_VIEWER_H
#define LMX_DOS_VIEWER_H

/* Unicode values of bytes 80h..FFh, in the order of each DOS page. */
static int oem(int code,unsigned page) {
    static const unsigned short table[2][128]={
        { /* cp437 */
            0x00c7,0x00fc,0x00e9,0x00e2,0x00e4,0x00e0,0x00e5,0x00e7,
            0x00ea,0x00eb,0x00e8,0x00ef,0x00ee,0x00ec,0x00c4,0x00c5,
            0x00c9,0x00e6,0x00c6,0x00f4,0x00f6,0x00f2,0x00fb,0x00f9,
            0x00ff,0x00d6,0x00dc,0x00a2,0x00a3,0x00a5,0x20a7,0x0192,
            0x00e1,0x00ed,0x00f3,0x00fa,0x00f1,0x00d1,0x00aa,0x00ba,
            0x00bf,0x2310,0x00ac,0x00bd,0x00bc,0x00a1,0x00ab,0x00bb,
            0x2591,0x2592,0x2593,0x2502,0x2524,0x2561,0x2562,0x2556,
            0x2555,0x2563,0x2551,0x2557,0x255d,0x255c,0x255b,0x2510,
            0x2514,0x2534,0x252c,0x251c,0x2500,0x253c,0x255e,0x255f,
            0x255a,0x2554,0x2569,0x2566,0x2560,0x2550,0x256c,0x2567,
            0x2568,0x2564,0x2565,0x2559,0x2558,0x2552,0x2553,0x256b,
            0x256a,0x2518,0x250c,0x2588,0x2584,0x258c,0x2590,0x2580,
            0x03b1,0x00df,0x0393,0x03c0,0x03a3,0x03c3,0x00b5,0x03c4,
            0x03a6,0x0398,0x03a9,0x03b4,0x221e,0x03c6,0x03b5,0x2229,
            0x2261,0x00b1,0x2265,0x2264,0x2320,0x2321,0x00f7,0x2248,
            0x00b0,0x2219,0x00b7,0x221a,0x207f,0x00b2,0x25a0,0x00a0,
        },
        { /* cp866 */
            0x0410,0x0411,0x0412,0x0413,0x0414,0x0415,0x0416,0x0417,
            0x0418,0x0419,0x041a,0x041b,0x041c,0x041d,0x041e,0x041f,
            0x0420,0x0421,0x0422,0x0423,0x0424,0x0425,0x0426,0x0427,
            0x0428,0x0429,0x042a,0x042b,0x042c,0x042d,0x042e,0x042f,
            0x0430,0x0431,0x0432,0x0433,0x0434,0x0435,0x0436,0x0437,
            0x0438,0x0439,0x043a,0x043b,0x043c,0x043d,0x043e,0x043f,
            0x2591,0x2592,0x2593,0x2502,0x2524,0x2561,0x2562,0x2556,
            0x2555,0x2563,0x2551,0x2557,0x255d,0x255c,0x255b,0x2510,
            0x2514,0x2534,0x252c,0x251c,0x2500,0x253c,0x255e,0x255f,
            0x255a,0x2554,0x2569,0x2566,0x2560,0x2550,0x256c,0x2567,
            0x2568,0x2564,0x2565,0x2559,0x2558,0x2552,0x2553,0x256b,
            0x256a,0x2518,0x250c,0x2588,0x2584,0x258c,0x2590,0x2580,
            0x0440,0x0441,0x0442,0x0443,0x0444,0x0445,0x0446,0x0447,
            0x0448,0x0449,0x044a,0x044b,0x044c,0x044d,0x044e,0x044f,
            0x0401,0x0451,0x0404,0x0454,0x0407,0x0457,0x040e,0x045e,
            0x00b0,0x2219,0x00b7,0x221a,0x2116,0x00a4,0x25a0,0x00a0,
        },
    };
    if (code<0) return '?';
    if (code<128) return code;
    for (int i=0;i<128;++i) if (table[page==866][i]==code) return i+128;
    return '?';
}

/* Return EOF, a Unicode scalar or -2 for an invalid sequence. */
static int scalar(FILE *in) {
    int c=fgetc(in);
    if (c<128) return c;
    if (c<0xc2 || c>0xf4) return -2;
    unsigned n=c<0xe0 ? 1 : c<0xf0 ? 2 : 3;
    int value=c&(63>>n);
    for (unsigned i=0;i<n;++i) {
        c=fgetc(in);
        if ((c&0xc0)!=0x80) {
            if (c!=EOF) ungetc(c,in);
            return -2;
        }
        value=value*64+(c&63);
    }
    if ((n==2 && value<0x800) || (n==3 && value<0x10000) ||
        (value>=0xd800 && value<=0xdfff) || value>0x10ffff) return -2;
    return value;
}

static int encoding(FILE *in,long *offset) {
    int utf8=1;
    *offset=0;
    for (int i=0;i<4096;++i) {
        int c=scalar(in);
        if (!i && c==0xfeff) { *offset=3; break; }
        if (c==EOF) break;
        if (c==-2) { utf8=0; break; }
    }
    rewind(in);
    if (!utf8) return 0;
    __dpmi_regs r={0};
    r.x.ax=0x6601;
    if (!__dpmi_int(0x21,&r) && !(r.x.flags&1) && r.x.bx==866) return 866;
    return 437;
}

/* Page boundaries are byte offsets measured after complete glyphs. */
static void view(const char *path) {
    FILE *f=fopen(path,"rb");
    if (!f) { note(strerror(errno)); return; }
    long start,*back=NULL;
    int page=encoding(f,&start);
    long pos=start;
    size_t n=0,capacity=0;
    for (;;) {
        field(0,0,ui.cols,path,0x30);
        for (int y=1;y<ui.rows-1;++y) field(0,y,ui.cols,"",0x1b);
        if (fseek(f,pos,SEEK_SET)) { note("Cannot seek"); break; }
        int x=0,y=1;
        while (y<ui.rows-1) {
            int ch=page ? scalar(f) : fgetc(f);
            if (ch==EOF) break;
            if (ch=='\r') continue;
            if (ch=='\n') { ++y; x=0; continue; }
            if (ch=='\t') x=(x+8)&~7;
            else {
                if (page) ch=oem(ch,page);
                cell(x++,y,ch<32 ? '.' : ch,0x1b);
            }
            if (x>=ui.cols) {
                ++y;
                x=0;
                int look=fgetc(f);
                if (look=='\r') look=fgetc(f);
                if (look!='\n' && look!=EOF) ungetc(look,f);
            }
        }
        if (ferror(f)) { note("Read failed"); break; }
        field(0,ui.rows-1,ui.cols," Home Start   PgUp Back   PgDn Next   Esc Close",0x30);
        present();
        if (ui.failed) break;
        int key=keypress();
        if (key==K_Escape || key==K_F3) break;
        if (key==K_Home) { pos=start; n=0; }
        if ((key==K_PageUp || key==K_Up) && n) pos=back[--n];
        if ((key==K_PageDown || key==K_Down || key==K_Space) && !feof(f)) {
            long end=ftell(f);
            if (end<=pos || fgetc(f)==EOF) continue;
            if (n==capacity) {
                capacity+=64;
                long *history=realloc(back,capacity*sizeof *back);
                if (!history) { note("No memory for page history"); break; }
                back=history;
            }
            back[n++]=pos;
            pos=end;
        }
    }
    free(back);
    fclose(f);
}
#endif
