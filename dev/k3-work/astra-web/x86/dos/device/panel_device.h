#ifndef LMX_DOS_PANEL_DEVICE_H
#define LMX_DOS_PANEL_DEVICE_H

/* Native device for the shared Panels application. All offsets are cells. */
int panel_open(void);
void panel_close(void);
int panel_rows(void);
int panel_list(int side, int index);
void panel_begin(int side);
void panel_draw(int side, int top, int focus);
void panel_end(void);
int panel_event(int *side, int *index);
int panel_action(int key, int side, int index);

#endif
