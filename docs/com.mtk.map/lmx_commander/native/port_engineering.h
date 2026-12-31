#ifndef NC_ENGINEERING_H
#define NC_ENGINEERING_H

/* ƒx overlays the 26 US letters. Empty slots inherit the ordinary US key.
   Only a calculator sheet has the seven commands, on punctuation slots. */
typedef struct {
    char *label, *text;
    char *shift_label, *shift_text;
} NcEngKey;

static int nc_eng_command(int row,int col) {
    if (row==3 && (col==11 || col==12)) return col-7; /* [ ]  R2 R20 */
    if (row==4 && (col==9 || col==10)) return col==9?0:2; /* ; '  Vars ClrV */
    if (row==5 && col==8) return 1; /* comma: Ans */
    if (row==5 && (col==11 || col==12)) return col==11?3:6; /* backslash, grave */
    return -1;
}

static const NcEngKey *nc_eng_key(int row,int col,int sheet) {
    static const NcEngKey commands[]={
        {"Vars","",0,0},{"Ans","",0,0},{"ClrV","",0,0},{"AC","",0,0},
        {"R2","",0,0},{"R20","",0,0},{"Eval","",0,0}
    };
    static const NcEngKey keys[4][13]={
        { /* Operators insert their LMX spelling on the US minus and equals. */
            [10]={"-"," - ","_","_"},{"="," = ","+"," + "}
        },
        { /* q w e r t y u i o p. Shifted signs line up with #+=. */
            [1]={"sin","sin(","asin","asin("},
            {"cos","cos(","acos","acos("},
            {"e","e","E","e"},
            {"tan","tan(","atan","atan("},
            {"%"," % ",0,0},{"y","y","t","t"},{"π","pi",0,0},
            {"*"," * ",0,0},{"(","(",0,0},{")",")",0,0}
        },
        { /* a s d f g h j k l */
            {"ln","log(","sinh","sinh("},
            {"lg","log10(","cosh","cosh("},
            {"exp","exp(","tanh","tanh("},
            {"√","sqrt(","∛","cbrt("},
            {"x²"," ** 2","x³"," ** 3"},
            {"xʸ"," ** ","1/x","1.0 / "},
            {"rad","toRadians(","ln1p","log1p("},
            {"deg","toDegrees(","eˣ-1","expm1("},
            {"±","-","E-","e-"}
        },
        { /* z x c v b n m. Keep the slash on the US slash. */
            [1]={"abs","abs(","sgn","signum("},
            {"x","x","z","z"},{"c","c",0,0},
            {"flr","floor(","rnd","round("},
            {"ceil","ceil(","rint","rint("},
            {":="," := ","#"," # "},{"+"," + ",0,0},
            [10]={"/"," / ","?","?"}
        }
    };
    if (row<2 || row>5 || col<0 || col>=13) return 0;
    int action=sheet?nc_eng_command(row,col):-1;
    if (action>=0) return commands+action;
    const NcEngKey *key=&keys[row-2][col];
    return key->label ? key : 0;
}

static char *nc_eng_label(int row,int col,int shift,int sheet) {
    const NcEngKey *key=nc_eng_key(row,col,sheet);
    if (!key) return "";
    return shift && key->shift_label ? key->shift_label : key->label;
}

static char *nc_eng_text(int row,int col,int shift,int sheet) {
    const NcEngKey *key=nc_eng_key(row,col,sheet);
    if (!key) return "";
    return shift && key->shift_text ? key->shift_text : key->text;
}
#endif
