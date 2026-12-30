# Dart and Flutter Native · LMX Embedded

Add this directory as a local dependency named `lmx_embedded` in
pubspec.yaml. Use Dart 3.3 or later and a native library built for the
target OS and architecture. Run `sh check.sh /path/to/LMX-Embedded`
to check the Dart adapter on a desktop.

~~~dart
import 'package:lmx_embedded/lmx.dart';

String send(String path, String source) =>
    Context.use(path, (ctx) => ctx.messageText(source));
~~~

`Context.use` is synchronous. Return copied data from the callback.
For a sequence of messages, keep a `Context` open on one isolate and
close it in `finally`. The context releases any remaining values.
For large loops call `Value.close()` when finished with each document.

On Flutter desktop bundle the matching DLL, SO or dylib with the
application. A native plugin that already loads the library can pass
its `DynamicLibrary` to `Context.fromLibrary`. On mobile the app must
supply a native build for its ABI. This package uses dart:ffi and
cannot run in a browser.
