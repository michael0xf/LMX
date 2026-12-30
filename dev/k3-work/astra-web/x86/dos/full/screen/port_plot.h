#ifndef NC_PORT_PLOT_H
#define NC_PORT_PLOT_H
#include <fcntl.h>
#include <io.h>
#define nc_plt_worker_finish nc_dos_plot_write
#include <gui/plot_view.h>
#undef nc_plt_worker_finish
static int nc_plt_worker_finish(int status) {
    fflush(stdout);
    int old=setmode(fileno(stdout),O_BINARY);
    int rc=nc_dos_plot_write(status);
    if (old>=0) setmode(fileno(stdout),old);
    return rc;
}
#endif
