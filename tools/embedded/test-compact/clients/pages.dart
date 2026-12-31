import 'package:lmx_embedded/lmx.dart';

const request = '''message:
    id: "compact"
    limit: 7200000
    expression:
        invoke:
            method: "tools/list"
''';

void main(List<String> args) {
  Context.use(args.single, (c) {
    final doc = c.read('pages: 41\n');
    doc.putLong('pages', doc.get('pages').asLong() + 1);
    final result = doc.dumps().trim();
    if (result != 'pages: 42') throw StateError(result);
    try {
      c.messageText(request);
      throw StateError('Expected LMX_UNAVAILABLE');
    } on LmxException catch (e) {
      if (e.code != 12) rethrow;
    }
    print(result);
  });
}
