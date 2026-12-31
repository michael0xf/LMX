/* The screen backend is a separate translation unit for VGA and VESA. */
void nc_dos_present(const NcFrame *frame);
void nc_dos_busy(int phase);
static inline void nc_present(const NcFrame *f) { nc_dos_present(f); }
static inline void nc_device_busy(int phase) { nc_dos_busy(phase); }
