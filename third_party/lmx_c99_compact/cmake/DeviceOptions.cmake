# Environment values supply initial defaults only. A CMake cache entry or
# explicit -D value takes precedence, including an explicit OFF.
option(LMX_NO_GRAPHICS "Omit native rendering, windows, dialogs and SDL dependencies" "$ENV{LMX_NO_GRAPHICS}")
option(LMX_NO_AUDIO "Omit audio device drivers but retain CPU codecs and signal processing" "$ENV{LMX_NO_AUDIO}")
