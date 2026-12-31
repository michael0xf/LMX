# Sourced by packages.sh. Stage only verified input DLLs outside the checkout.
export WINDOWS_CC=x86_64-w64-mingw32-gcc-posix RELEASE_TARGET=win
export LMX_DB_CC="$WINDOWS_CC" IMAGE_CC=x86_64-w64-mingw32-gcc-win32
mkdir "$SDL_RUNTIME"
fetch="$PWD/tools/fetch_windows_fixture.py"
(
    cd "$work"
    python3 "$fetch" 229-r3
    cd html/downloads/229-r3
    zip=LMX-Commander-Window-229-r3-windows-x64.zip
    echo 'f6363a62204fa62f4ef58b4391039c03dd81d933a0f39860517f8ce23a234bba  LMX-Ed25519.pem' | sha256sum -c -
    for file in SHA256SUMS "$zip"; do
        openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in "$file" -sigfile "$file.sig"
    done
    grep -F "  $zip" SHA256SUMS | sha256sum -c -
    unzip -j "$zip" LMX-Commander/window/SDL3.dll LMX-Commander/window/ncfont.dll -d "$SDL_RUNTIME"
)
IMAGE_TARGET=win PLATFORM_CC="$IMAGE_CC" SOURCE_DATE_EPOCH=946684800 \
    sh docs/com.mtk.map/lmx_commander/native/gui/build_image.sh "$SDL_RUNTIME"
