#ifndef LMX_DOS_SOUND_H
#define LMX_DOS_SOUND_H
int nc_sb_configured(void);
void *nc_sb_device(int rate,int channels);
int nc_sb_alive(void *stream);
int nc_sb_room(void *stream);
int nc_sb_pending(void *stream);
int nc_sb_push(void *stream,const float *data,int frames,double gain);
void nc_sb_stop(void *stream);
void *nc_sb_open(int fd);
void nc_sb_close(void *player);
int nc_sb_milliseconds(void *player,int duration);
int nc_sb_at_end(void *player);
int nc_sb_start(void *player);
int nc_sb_pause(void *player);
int nc_sb_seek(void *player,int position);
#endif
