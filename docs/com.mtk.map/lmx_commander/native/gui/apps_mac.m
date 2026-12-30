/* Native icon lookup, called only on a cache miss from the SDL UI thread. */
#import <AppKit/AppKit.h>
#include <SDL3/SDL.h>

SDL_Surface *nc_mac_icon(const char *path) {
    if (!path || !*path) return NULL;
    @autoreleasepool {
        NSString *file=[NSString stringWithUTF8String:path];
        if (!file) return NULL;
        NSImage *icon=[[NSWorkspace sharedWorkspace] iconForFile:file];
        NSRect rect=NSMakeRect(0,0,32,32);
        CGImageRef image=[icon CGImageForProposedRect:&rect context:nil hints:nil];
        if (!image) return NULL;
        SDL_Surface *s=SDL_CreateSurface(32,32,SDL_PIXELFORMAT_ARGB8888);
        if (!s) return NULL;
        CGColorSpaceRef rgb=CGColorSpaceCreateDeviceRGB();
        CGBitmapInfo format=(CGBitmapInfo)kCGImageAlphaPremultipliedFirst | kCGBitmapByteOrder32Host;
        CGContextRef dc=CGBitmapContextCreate(s->pixels,32,32,8,s->pitch,rgb,format);
        CGColorSpaceRelease(rgb);
        if (!dc) {
            SDL_DestroySurface(s);
            return NULL;
        }
        CGContextSetBlendMode(dc,kCGBlendModeCopy);
        CGContextDrawImage(dc,CGRectMake(0,0,32,32),image);
        CGContextRelease(dc);
        /* SDL_BlitSurfaceScaled expects straight-alpha colour components. */
        for (int y=0;y<32;++y) {
            Uint32 *line=(Uint32 *)((unsigned char *)s->pixels+y*s->pitch);
            for (int x=0;x<32;++x) {
                Uint32 src=line[x],a=src>>24;
                if (!a || a==255) continue;
                Uint32 colour=a<<24;
                for (int bit=0;bit<=16;bit+=8) {
                    Uint32 v=(((src>>bit)&255)*255+a/2)/a;
                    colour|=SDL_min(v,255u)<<bit;
                }
                line[x]=colour;
            }
        }
        return s;
    }
}
