#ifndef NC_PORT_BUILTIN_ICONS_H
#define NC_PORT_BUILTIN_ICONS_H
#include <stddef.h>
#include <string.h>

/* Shared by graphical and terminal views. A glyph is UTF-8 text; a theme
   name, when present, selects an installed desktop icon in the GUI. */
static const struct { const char *id,*theme,*glyph; } nc_builtin_icons[]={
    {"BROWSE","system-file-manager","▤"},{"CALC","accessories-calculator","±"},
    {"PLAYER","multimedia-player","♫"},{"NOTES","accessories-text-editor","✎"},
    {"ARCHIVE","utilities-file-archiver","▦"},{"JOBS","utilities-system-monitor","⌛"},
    {"PAINT","applications-graphics","✎"},{"SSH","utilities-terminal","↔"},
    {"MATH","accessories-calculator","Σ"},{"BASE64",NULL,"64"},
    {"JSON_FORMAT",NULL,"{}"},{"LINE_ENDINGS",NULL,"↵"},{"URL_CODEC",NULL,"%"},
    {"HEX_DUMP",NULL,"0x"},{"IMAGE_STATS",NULL,"▧"},{"HISTOGRAM",NULL,"▥"},
    {"ZIP_CHECK",NULL,"✓"},{"JSON_LINES",NULL,"≡"},{"CHECKSUMS",NULL,"#"},
    {"TEXT_STATS",NULL,"¶"},{"XML_TREE",NULL,"<>"},{"BYTE_DIFF",NULL,"≠"},
    {"PHOTO_BATCH","camera-photo","▣"},{"MARKDOWN",NULL,"M"},
    {"JSON_TREE",NULL,"⇳"},{"DUPLICATES",NULL,"≡"},{"TRACK_GPS",NULL,"⌖"},
    {"EDIT_AUDIO",NULL,"♪"},{"MAKE_PDF",NULL,"P"},{"RENAME_GROUP",NULL,"→"},
    {"QR",NULL,"▩"},{"IDE","utilities-terminal",">_"},{"TABLES","x-office-spreadsheet","▦"},
    {"SYSINFO","computer","ⓘ"},
    {"DATABASES",NULL,"⊕"},{"PERMISSIONS","preferences-desktop-security","⚿"},{"CHAT","internet-chat","@"}
};
#define NC_BUILTIN_ICON_COUNT (sizeof nc_builtin_icons / sizeof nc_builtin_icons[0])
static inline size_t nc_builtin_index(const char *key) {
    size_t i=0;
    while (i<NC_BUILTIN_ICON_COUNT && strcmp(key,nc_builtin_icons[i].id)) ++i;
    return i;
}
static inline const char *nc_builtin_glyph(const char *key) {
    size_t i=nc_builtin_index(key);
    return i<NC_BUILTIN_ICON_COUNT?nc_builtin_icons[i].glyph:"•";
}
#endif
