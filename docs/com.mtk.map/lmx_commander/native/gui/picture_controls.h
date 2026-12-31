char *nc_picture_status(void) {
    if (!photo.shown.pixels) return photo.message;
    int n=0;
    if (photo.shown.pages>1)
        n=snprintf(photo.message,sizeof photo.message,"Page %d/%d   ",photo.shown.page+1,photo.shown.pages);
    snprintf(photo.message+n,sizeof photo.message-n,"%d x %d   %s",photo.shown.w,photo.shown.h,
             photo.actual?"1:1":"Fit");
    return photo.message;
}
void nc_picture_move(int key) {
    if (photo.shown.pixels)
        nc_pan_key(key,&photo.actual,&photo.dx,&photo.dy,NC_CELL_WIDTH*2,NC_CELL_HEIGHT);
}
