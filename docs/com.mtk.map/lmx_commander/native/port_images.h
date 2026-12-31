#ifndef NC_PORT_IMAGES_H
#define NC_PORT_IMAGES_H
#include "port_frame.h"
#if defined(NC_GUI) || defined(NC_SYNC_IMAGES)
void nc_picture_memory(void *data,int bytes);
#ifdef NC_SYNC_IMAGES
/* Immediate decoders return ownership before the event loop resumes. */
#define nc_image_window() (NC_SYNC_IMAGES)
#define nc_image_draining() 0
#else
#define nc_image_window() 1
#define nc_image_draining() nc_picture_draining()
#endif
#define nc_image_file(path) nc_picture_name(path)
#define nc_image_viewing() nc_picture_active()
#define nc_image_begin(data,size) nc_picture_memory(data,size)
#define nc_image_end() nc_picture_close()
#define nc_image_place(x,y,w,h) nc_picture_rect(x,y,w,h)
#define nc_image_state() nc_picture_status()
#else
#define nc_image_window() 0
#define nc_image_file(path) 0
#define nc_image_viewing() 0
#define nc_image_begin(data,size) ((void)0)
#define nc_image_end() ((void)0)
#define nc_image_draining() 0
#define nc_image_place(x,y,w,h) ((void)0)
#define nc_image_state() ""
#endif
#endif
