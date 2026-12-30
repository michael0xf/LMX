import 'dart:convert';
import 'dart:typed_data';
import 'package:lmx_embedded/lmx.dart';

void check(bool ok) {
  if (!ok) throw StateError('Unexpected LMX result');
}

void main(List<String> args) {
  final reply = Context.use(args.single, (c) {
    final doc = c.read('count: 1\n');
    doc.putLong('count', doc.get('count').asLong() + 1);
    doc.append(c.text('Минск'), key: 'city');
    check(doc.kind == Kind.structure && doc.count == 2);
    check(utf8.decode(doc.nth('city', 0).view()) == 'Минск');
    check(c.read(doc.dumps()).at(0).asLong() == 2);
    check(c.real(1.25).asDouble() == 1.25);
    check(c.bytes(Uint8List.fromList([0, 1, 255])).view().last == 255);
    doc.erase(1);
    try {
      doc.get('missing');
      throw StateError('Expected missing field');
    } on LmxException catch (e) {
      check(e.code == 1);
    }
    check(c.loaderCheck() == 0);
    return c.messageText('''message:
    id: "dart"
    limit: 7200000
    expression:
        invoke:
            method: "tools/list"
''');
  });
  check(reply.contains('dart') && reply.contains('spawn'));
  print('Dart OK');
}
