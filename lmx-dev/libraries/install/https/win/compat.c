/* TinyCC's Win64 winnt.h declares the intrinsic used by
   RtlSecureZeroMemory, but its runtime does not export it. */
#include <windows.h>
void __stosb(PBYTE dest, BYTE byte, SIZE_T count) {
    volatile BYTE *cursor = dest;
    while (count--) *cursor++ = byte;
}
