#!/bin/sh
# The servers of the measure for mac-opus: the builds on kernel 221 and on 222, then the hour through the window. From the repository root.
W="python3 -B dev/k3-work/texts/window/window.py run --jobs 1"
$W --minutes 60 --mib 800 'mac-haiku: servers doc and orders on 221' -- sh dev/k3-work/mac-haiku/servers/build-pair.sh build/mac-haiku/join221a/plain/gen/b/3/lmx build/mac-haiku/servers/221
$W --minutes 60 --mib 800 'mac-haiku: servers doc and orders on 222' -- sh dev/k3-work/mac-haiku/servers/build-pair.sh build/mac-haiku/join221a/after/gen/b/3/lmx build/mac-haiku/servers/222
$W --minutes 75 --mib 900 'mac-haiku: hour of doc and orders, 221 and 222' -- python3 -B dev/k3-work/mac-haiku/servers/hour.py build/mac-haiku/servers build/mac-haiku/servers/hour-221-222 60
