/* Keep the Commander binary independent of the SDK's strchrnul availability.
   GCC can introduce this call even when the source uses a plain search loop. */
__attribute__((visibility("hidden")))
char *strchrnul(const char *s, int c)
{
    const unsigned char *p = (const unsigned char *)s;
    while (*p && *p != (unsigned char)c)
        ++p;
    return (char *)p;
}
