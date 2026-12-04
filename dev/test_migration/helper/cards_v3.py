import io, hashlib, os
OUT = r'C:\Nyasha_Planet\LMX\dev\test_migration\helper'
p = os.path.join(OUT, 'cards.tsv')
lines = io.open(p, encoding='utf-8', newline='').read().split(chr(10))
B1 = os.path.join(OUT, 'batches' + chr(92) + '01' + chr(92) + 'selfbuild' + chr(92) + 'tests' + chr(92) + 'graph')
def sha(pp): return hashlib.sha256(io.open(pp, 'rb').read()).hexdigest()
BSL = chr(92)
upd = {
 'selfbuild/tests/graph/bridge_calls_structure.lm3': (4, 'A', 'Bridge', '',
   'Область под const: в коде R0 (правило 9); текст batches/01 04e47d57d3e6ebb528a5ab12538cc4f828efd4fdb996ef6f4bc0ccafb2c292b2; ожидание поддержки const: над Structure, прогон после.'),
 'selfbuild/tests/graph/bridge_fn_dispatch.lm3': (4, 'A', 'Bridge, Base', '',
   'Области под const: (правило 9); текст f03c0f0c2ebdce10cc989ca933bfd958c285e3c7e9916c88b9ec67c724ea6065.'),
 'selfbuild/tests/graph/call_in_fn.lm3': (4, 'A', 'MainRun', '',
   'Область под const: (правило 9); имя MainRun из-за записи входа Main:; текст 252bcd6d612c72f177347528190bafc349ca79a75ffe31fe0416af23a8438353.'),
 'selfbuild/tests/graph/private_data_write.lm3': (4, 'A', 'CodePrivate, CodePublic, DataPrivate, Main, read в Library', '',
   'Правило 20: обёртки private сняты, тело читает x лексически, явный путь shared' + BSL + 'Library' + BSL + 'x отдельным наблюдением; текст 22d38199d0b9dcc602aa83a1ec23461d098bb5434cecf759d8a088c897cc0a34.'),
 'selfbuild/tests/graph/call_named.lm3': (6, 'A', 'Main, Inside', '',
   'Правило 18: формы data :=/fncall в корпус не добавляются; отдельное наблюдение порядка аргументов в действующей форме; старые формы — предложение в историю (D).'),
 'selfbuild/tests/graph/call_receivers.lm3': (6, 'A', '', '',
   'Правило 18: fncall-формы не добавляются; наблюдение порядка — в действующей форме; сами формы — история (D).'),
 'selfbuild/tests/graph/struct_launch_method.lm3': (6, 'A', '', '',
   'Правило 18: вхождение тела под прежней DATA; пины 7/2/72; формы data := не добавляются.'),
 'selfbuild/tests/graph/named_arguments.lm3': (6, 'A', 'Main, Inside', '',
   'Правило 18, как call_named.'),
 'selfbuild/tests/graph/sub_calls.lm3': (6, 'B', 'Add, Main, Wrapper, Capture, Early, Normal, Outer', 'B1,B2,B3',
   'Накопление решено правилом 16 (пины 12/25/37 + Other=112 при своём накопителе; явный путь на один референт во всех вызовах и finally). ОСТАЮТСЯ вопросами: присваивание late до объявления (58-59) и вложенный захват total в capture (38-44).'),
}
for i, (idx, cls, areas, q, note) in upd.items():
    parts = lines[i].split(chr(9))
    parts[5] = cls; parts[6] = areas; parts[7] = q; parts[9] = note
    lines[i] = chr(9).join(parts)
io.open(p, 'w', encoding='utf-8', newline='').write(chr(10).join(lines))
for name, h in [('bridge_calls_structure.lm3', '04e47d57'), ('bridge_fn_dispatch.lm3', 'f03c0f0c'),
                ('call_in_fn.lm3', '252bcd6d'), ('private_data_write.lm3', '22d38199')]:
    got = sha(os.path.join(B1, name))
    assert got.startswith(h), (name, got)
print('cards v3 ok; texts verified')
