#ifndef NC_PORT_QR_H
#define NC_PORT_QR_H
#include <quirc.h>
#include <qrcodegen.h>
#include <gui/image.h>
typedef struct quirc_code NcQrCode;
typedef struct quirc_data NcQrData;
static inline int nc_qr_corner_x(const NcQrCode *code,int i) { return code->corners[i].x; }
static inline int nc_qr_corner_y(const NcQrCode *code,int i) { return code->corners[i].y; }
#endif
