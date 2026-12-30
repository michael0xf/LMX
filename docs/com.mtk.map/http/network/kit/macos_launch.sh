#!/bin/sh
# Wrap a finished macOS kit as LMX Commander.app next to a CLI trampoline named lmx.
# Gatekeeper presents "Open" / "Open Anyway" for an application bundle, not for a
# folder of Unix binaries. Do not codesign hashed kit programs: that would break
# ./lmx check. Do not strip quarantine here: that is the user's system, not the build.
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh macos_launch.sh KIT' >&2; exit 2; }
kit=$(cd "$1" && pwd -P)
[ -x "$kit/lmx" ] || { echo "Missing launcher: $kit/lmx" >&2; exit 2; }
parent=$(cd "$kit/.." && pwd -P)
app="$parent/LMX Commander.app"
version=${LMX_VERSION:-233}
here=$(cd "$(dirname "$0")" && pwd -P)
[ "$(basename "$kit")" = LMX ] || { echo "Expected the kit folder to be named LMX." >&2; exit 2; }
[ "$parent/LMX" = "$kit" ] || { echo "Unexpected kit path." >&2; exit 2; }
rm -rf "$app"
mkdir -p "$app/Contents/MacOS"
mv "$kit" "$app/Contents/Resources"
printf 'APPL????' > "$app/Contents/PkgInfo"
cat > "$app/Contents/Info.plist" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>CFBundleDevelopmentRegion</key>
	<string>en</string>
	<key>CFBundleDisplayName</key>
	<string>LMX Commander</string>
	<key>CFBundleExecutable</key>
	<string>LMX Commander</string>
	<key>CFBundleIdentifier</key>
	<string>com.mtk.lmx.commander</string>
	<key>CFBundleInfoDictionaryVersion</key>
	<string>6.0</string>
	<key>CFBundleName</key>
	<string>LMX Commander</string>
	<key>CFBundlePackageType</key>
	<string>APPL</string>
	<key>CFBundleShortVersionString</key>
	<string>$version</string>
	<key>CFBundleVersion</key>
	<string>$version</string>
	<key>LSMinimumSystemVersion</key>
	<string>11.0</string>
	<key>NSHighResolutionCapable</key>
	<true/>
	<key>NSSupportsAutomaticTermination</key>
	<false/>
	<key>NSSupportsSuddenTermination</key>
	<false/>
	<key>NSDesktopFolderUsageDescription</key>
	<string>LMX Commander opens folders you select in its panels.</string>
	<key>NSDocumentsFolderUsageDescription</key>
	<string>LMX Commander opens folders you select in its panels.</string>
	<key>NSDownloadsFolderUsageDescription</key>
	<string>LMX Commander opens folders you select in its panels.</string>
	<key>NSRemovableVolumesUsageDescription</key>
	<string>LMX Commander opens folders you select in its panels.</string>
	<key>NSLocalNetworkUsageDescription</key>
	<string>LMX Commander uses the local network for Mix shared documents.</string>
	<key>NSMicrophoneUsageDescription</key>
	<string>LMX Commander uses the microphone only when you record or play sound.</string>
	<key>CFBundleDocumentTypes</key>
	<array>
		<dict>
			<key>CFBundleTypeExtensions</key>
			<array>
				<string>lmx</string>
				<string>lm2</string>
			</array>
			<key>CFBundleTypeName</key>
			<string>LMX program</string>
			<key>CFBundleTypeRole</key>
			<string>Editor</string>
			<key>LSHandlerRank</key>
			<string>Alternate</string>
		</dict>
	</array>
</dict>
</plist>
PLIST
sdk=$(xcrun --show-sdk-path)
clang -std=c99 -Os -Wall -Werror -mmacosx-version-min=11.0 -isysroot "$sdk" \
    -o "$app/Contents/MacOS/LMX Commander" "$here/macos_launch.c"
# CLI next to the app so unzipped ./lmx check still works.
cat > "$parent/lmx" <<'CLI'
#!/bin/sh
set -e
root=$(cd "$(dirname "$0")" && pwd)
kit="$root/LMX Commander.app/Contents/Resources/lmx"
# Far and Terminal wait for this script. The Cocoa window has no useful
# stdout, so the default GUI start returns at once. check, terminal and
# other commands stay attached. Windows kits do not use this wrapper.
if [ $# -eq 0 ] || { [ $# -eq 1 ] && [ "$1" = window ]; }; then
    nohup "$kit" "$@" </dev/null >/dev/null 2>&1 &
    exit 0
fi
exec "$kit" "$@"
CLI
chmod 755 "$parent/lmx" "$app/Contents/MacOS/LMX Commander"
if command -v codesign >/dev/null 2>&1; then
    # Ad-hoc signature of the wrapper only. Kit binaries stay linker-signed.
    codesign --sign - --force --timestamp=none "$app/Contents/MacOS/LMX Commander" >/dev/null
    codesign --sign - --force --timestamp=none "$app" >/dev/null
fi
printf 'Finder application: %s\n' "$app"
