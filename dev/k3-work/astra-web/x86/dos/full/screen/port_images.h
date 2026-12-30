#ifndef NC_PORT_IMAGES_H
#define NC_PORT_IMAGES_H
#include "port_frame.h"
#include "canvas.h"
#define nc_image_window() 1
#define nc_image_file(path) nc_picture_name(path)
#define nc_image_viewing() nc_picture_active()
#define nc_image_begin(data,size) nc_picture_memory(data,size)
#define nc_image_end() nc_picture_close()
#define nc_image_place(x,y,w,h) nc_picture_rect(x,y,w,h)
#define nc_image_state() nc_picture_status()
#endif
