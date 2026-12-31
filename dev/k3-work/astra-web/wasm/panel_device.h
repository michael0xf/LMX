/* Platform boundary only. The same Panels, MixaList and MixaShell as NT/DOS
   decide focus, scrolling and navigation inside the WebAssembly module. */
#ifndef LMX_WASI_PANEL_DEVICE_H
#define LMX_WASI_PANEL_DEVICE_H
#define PANEL_IMPORT(name) __attribute__((import_module("panels"), import_name(#name)))
PANEL_IMPORT(open)   int panel_open(void);
PANEL_IMPORT(rows)   int panel_rows(void);
PANEL_IMPORT(begin)  void panel_begin(int active);
PANEL_IMPORT(draw)   void panel_draw(int side, int top, int focus);
PANEL_IMPORT(end)    void panel_end(void);
PANEL_IMPORT(list)   int panel_list(int side, int index);
PANEL_IMPORT(event)  int panel_event(int *side, int *index);
PANEL_IMPORT(action) int panel_action(int key, int side, int index);
PANEL_IMPORT(close)  void panel_close(void);
#undef PANEL_IMPORT
#endif
