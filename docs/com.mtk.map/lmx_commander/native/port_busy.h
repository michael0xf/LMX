#ifndef NC_PORT_BUSY_H
#define NC_PORT_BUSY_H

/* One clockwise ring, projected into terminal cells or onto a pixel surface.
   A negative phase removes the overlay. No timer or platform state here. */
static inline int nc_busy_x(int i) {
    static const signed char x[8]={0,1,1,1,0,-1,-1,-1};
    return x[i&7];
}
static inline int nc_busy_y(int i) {
    static const signed char y[8]={-1,-1,0,1,1,1,0,-1};
    return y[i&7];
}
static inline unsigned nc_busy_rgb(int phase,int i) {
    static const unsigned tail[8]={0xffffff,0x55ffff,0x42ddec,0x33b8dc,
                                   0x2692ca,0x1a72b8,0x1659a8,0x10409b};
    return tail[(phase+8-i)&7];
}
/* Map the common ring to terminal coordinates without changing NcFrame. */
typedef struct { int x,y; unsigned ink; } NcBusyCell;
static inline int nc_busy_cells(int phase,int cols,int rows,NcBusyCell cells[8]) {
    if (phase<0 || cols<7 || rows<5) return 0;
    for (int i=0;i<8;i++)
        cells[i]=(NcBusyCell){cols/2+2*nc_busy_x(i),rows/2+nc_busy_y(i),nc_busy_rgb(phase,i)};
    return 8;
}
#endif
