#ifndef NC_PORT_QR_H
#define NC_PORT_QR_H
#include <quirc.h>
#include <qrcodegen.h>
#include <gui/image.h>
typedef struct quirc_code NcQrCode;
typedef struct quirc_data NcQrData;
#define nc_qr_corner_x(code, i) ((code)->corners[(i)].x)
#endif
