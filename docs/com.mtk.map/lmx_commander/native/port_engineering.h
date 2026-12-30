#ifndef NC_ENGINEERING_H
#define NC_ENGINEERING_H

/* A caption and its LMX spelling are separate. The seven sheet commands
   have no spelling. The keyboard host enables them according to the editor. */
typedef struct {
    char *label, *text;
    char *shift_label, *shift_text;
} NcEngKey;

static const NcEngKey *nc_eng_key(int row,int col) {
    static const NcEngKey keys[4][13]={
        { /* 2 */
            {"Vars","",0,0},{"Ans","",0,0},{"ClrV","",0,0},{"AC","",0,0},
            {"R2","",0,0},{"R20","",0,0},{"Eval","",0,0},
            {"7","7",0,0},{"8","8",0,0},{"9","9",0,0},{"/"," / ",0,0},
            {":="," := ","#"," # "}
        },
        { /* 3, after Tab */
            [1]={"sin","sin(","asin","asin("},
            {"cos","cos(","acos","acos("},
            {"tan","tan(","atan","atan("},
            {"rad","toRadians(","ln1p","log1p("},
            {"deg","toDegrees(","eˣ-1","expm1("},
            {"π","pi",0,0},
            {"4","4",0,0},{"5","5",0,0},{"6","6",0,0},{"*"," * ",0,0},
            {"x","x","z","z"},{"y","y","t","t"}
        },
        { /* 4, before Insert */
            {"ln","log(","sinh","sinh("},
            {"lg","log10(","cosh","cosh("},
            {"exp","exp(","tanh","tanh("},
            {"√","sqrt(","∛","cbrt("},
            {"x²"," ** 2","x³"," ** 3"},
            {"xʸ"," ** ","1/x","1.0 / "},
            {"%"," % ",0,0},
            {"1","1",0,0},{"2","2",0,0},{"3","3",0,0},{"-"," - ",0,0}
        },
        { /* 5, after Shift */
            [1]={"abs","abs(","sgn","signum("},
            {"flr","floor(","rnd","round("},
            {"ceil","ceil(","rint","rint("},
            {"e","e",0,0},{"(","(",0,0},{")",")",0,0},
            {"0","0",0,0},{".",".",0,0},{"±","-",0,0},{"+"," + ",0,0},
            {"E","e","E-","e-"},{"c","c",0,0}
        }
    };
    if (row<2 || row>5 || col<0 || col>=13) return 0;
    const NcEngKey *key=&keys[row-2][col];
    return key->label ? key : 0;
}

static char *nc_eng_label(int row,int col,int shift) {
    const NcEngKey *key=nc_eng_key(row,col);
    if (!key) return "";
    return shift && key->shift_label ? key->shift_label : key->label;
}

static char *nc_eng_text(int row,int col,int shift) {
    const NcEngKey *key=nc_eng_key(row,col);
    if (!key) return "";
    return shift && key->shift_text ? key->shift_text : key->text;
}
#endif
