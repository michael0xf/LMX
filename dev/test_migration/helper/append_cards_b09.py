import io
NL = chr(10)
T = chr(9)
B = chr(92)
F0 = 'fn/sub/collector - опись, текст не готовился'
G = 'selfbuild/tests/graph/'
D = 'selfbuild/tests/dyn/'
CB = 'computed-тело prepared (правила 32/38)'
rows = [
(G+'computed_body_mixed_refused.lm3','df8bcd89b52e6522f4606ce9841624a9afe0496fe5d313063698ffa7f3c05ac3','selfbuild/inputs.list + graph-full',G+'computed_body_mixed_refused.expected',F0,'B','(набросок) TouchArea; OuterArea; Observed',CB,'09',
 'Текст не готовился. prepared_own/prepared_inner с именами + fn: prepared_own в данных и fn: prepared_inner в ветви — создание вызываемого (правила 32/38); node' + B + 'body_effect — явный путь. Набросок после приёмки пути сигнатур.'),
(G+'computed_body_number_refused.lm3','aab169709af2d0f0d204187764626f19f5fc4a267b6fd97fb1fdd2811d36510f','selfbuild/inputs.list + graph-full',G+'computed_body_number_refused.expected',F0,'B','(набросок) OuterArea; Observed','computed-имя на число (правила 32/38)','09',
 'Текст не готовился. fn: x prepared — prepared-объявление на именованное число, отказ; создание вызываемого (правила 32/38); node' + B + 'before — явный путь. Набросок после приёмки пути сигнатур.'),
(G+'computed_body_privacy.lm3','93a436190b7043eeb2408ba740d5133871cc0fc16445da01236be0013fc22de4','selfbuild/inputs.list + graph-full',G+'computed_body_privacy.expected',F0,'B','(набросок) World; OuterArea; Observed','computed-тело + ссылки Q (правила 32/38/43)','09',
 'Текст не готовился. World с полями и методами change/leaf; prepared_sink с формалом @: value Q и length(value); prepared_number — создание вызываемого (правила 32/38) + типизированные ссылки (правило 43). Набросок после приёмки пути сигнатур.'),
(G+'computed_body_reentry.lm3','788caae08b90867bfe3d305fa53bc2c06fef20265c7a87cdcea0ecb0ae6532f1','selfbuild/inputs.list + graph-full',G+'computed_body_reentry.expected',F0,'B','(набросок) Observed; LeafArea; OuterArea','computed-тело, повторный запуск (правила 32/38)','09',
 'Текст не готовился. fn: leaf объявлен в ветви if (правило 36 — в CODE невозможно); повторный запуск outer (first 790 / second 790) — время жизни созданного вызываемого (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_body_unknown.lm3','1d92fb339ecb0e1efb0a5170790841ebdc1b4f2ea89bff60ac8ce7073f19bf2c','selfbuild/inputs.list + graph-full',G+'computed_body_unknown.expected',F0,'B','(набросок) OuterArea; Observed',CB,'09',
 'Текст не готовился. prepared: (name: made; args (int: a 2)…) + fn: prepared; вызов made(a := 4) — создание вызываемого с именем (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_body_write_refused.lm3','154a1254582581d16b30b1aed7f7d77685856286ab79d907ec30748433d32a9d','selfbuild/inputs.list + graph-full',G+'computed_body_write_refused.expected',F0,'B','(набросок) TouchArea; OuterArea; Observed','computed-имя на число + запись (правила 32/38)','09',
 'Текст не готовился. fn: x prepared; x := touch() — запись в именованное число через prepared (правила 32/38); node' + B + 'calls — явный путь. Набросок после приёмки пути сигнатур.'),
(G+'computed_data_named.lm3','b2d58e65c5819d2b496d3d88f8875da5084aa0df4a5d35e7cd541a07c3bbe608','selfbuild/inputs.list + graph-full',G+'computed_data_named.expected',F0,'B','(набросок) OuterArea; Observed','computed в собственных данных + fncall (правила 32/38/18)','09',
 'Текст не готовился. prepared c args-блоком, fn: local prepared в данных, вызов local(a := 3); by_path fncall(int; outer' + B + 'data' + B + 'local) — форма fncall в корпус не добавляется (правило 18). Набросок после решений.'),
(G+'computed_data_producer_kind_refused.lm3','1c4d6d6308458ee7b6af6a0cee76a75ed8076d574417fde486684f92dc5fcf1d','selfbuild/inputs.list + graph-full',G+'computed_data_producer_kind_refused.expected',F0,'B','(набросок) D; OuterArea; Observed','prepared на место-число (правила 32/38)','09',
 'Текст не готовился. fn: local p — prepared-объявление, чей аргумент место-число p, отказ; создание вызываемого (правила 32/38); node' + B + 'D' + B + 'here — явный путь. Набросок после приёмки пути сигнатур.'),
(G+'computed_data_producer_named.lm3','9fd6cfa044a3bb8adcd2882afbd119eab05970676604cc8d22a679b862e02d74','selfbuild/inputs.list + graph-full',G+'computed_data_producer_named.expected',F0,'B','(набросок) D; OuterArea; Observed','prepared в собственных данных (правила 32/38)','09',
 'Текст не готовился. Записанное имя local получает prepared из собственных данных; голый вызов local(a := 3) применяет объявление (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_data_producer_reused.lm3','50694faf212115584f6f159c8c2d2620f2985fae98b3f670780ab1edb6edc062','selfbuild/inputs.list + graph-full',G+'computed_data_producer_reused.expected',F0,'B','(набросок) D; OuterArea; Observed','prepared, два вызова (правила 32/38)','09',
 'Текст не готовился. Два вызова записанного имени в одной живой области обслуживаются объявлением первого применения (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_data_producer_shadow_callable.lm3','42131a2dc82aba0ca61c9b9a4010cfe4b5375382db86771ad27ba950dd7abfe7','selfbuild/inputs.list + graph-full',G+'computed_data_producer_shadow_callable.expected',F0,'B','(набросок) D; TickArea; LocalArea; OuterArea; Observed','prepared затеняет внешний callable (правила 32/38/29)','09',
 'Текст не готовился. prepared local затеняет внешний fn local до запуска фактических (правила 32/38; затенение — правило 29); счётчики node' + B + 'ticks, node' + B + 'D' + B + 'there — явные пути. Набросок после приёмки пути сигнатур.'),
(G+'computed_data_producer_shadow_caller.lm3','51849ffd4e56f18ad94d3b0f101beb80ce3936a10240203419809a93a3825c74','selfbuild/inputs.list + graph-full',G+'computed_data_producer_shadow_caller.expected',F0,'B','(набросок) D; CallerArea; OuterArea; Observed','prepared против места вызывающего (правила 32/38)','09',
 'Текст не готовился. Готовое место local 77 у вызывающего не затеняет prepared собственных данных (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_data_producer_shadow_outer.lm3','850a919277275e6cabbb159fa84c0cd90da91a07c49426c5c0dc7ef7e8d07d89','selfbuild/inputs.list + graph-full',G+'computed_data_producer_shadow_outer.expected',F0,'B','(набросок) D; OuterArea; Observed','prepared против внешнего уровня (правила 32/38)','09',
 'Текст не готовился. Готовое место внешнего лексического уровня (int: local 5) не затеняет prepared собственных данных (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_data_producer_unknown_refused.lm3','91f1c29412bd29ae4ad5f079898cedde51a4bb4037c8db27a15b936f81b2fc1d','selfbuild/inputs.list + graph-full',G+'computed_data_producer_unknown_refused.expected',F0,'B','(набросок) D; OuterArea; Observed','prepared на неизвестное имя (правила 32/38)','09',
 'Текст не готовился. fn: local nosuch — аргумент prepared называет несуществующее: чтение записанного имени отвечает неизвестное имя (правила 32/38). Набросок после приёмки пути сигнатур.'),
(G+'computed_data_reentry.lm3','de229fe51a6bec8a4c0830a5a9eb01a5cebd3aa81202e528565168d82651e713','selfbuild/inputs.list + graph-full',G+'computed_data_reentry.expected',F0,'B','(набросок) ChangeArea; OuterArea; Observed','computed fn/sub значения в собственных данных (правила 32/38/18)','09',
 'Текст не готовился. prepared с data-блоком (int: calls 0) и prepared_sub — вычисляемые значения в собственных данных при повторном запуске (правила 32/38); data' + B + 'calls — правило 18. Набросок после решений.'),
(G+'computed_data_refused.lm3','237f35c0ad6493b4d3391b5f3334dab84f9b5e68e486fa4f8a651fcf618c8d39','selfbuild/inputs.list + graph-full',G+'computed_data_refused.expected',F0,'B','(набросок) FiveArea; MainArea; Observed','call с двумя операндами (правило 30) + правило 18','09',
 'Текст не готовился. call: Made Step не выполняет вычисляемое объявление z в Made — Step читает z без значения (5); двухоперандный call (правило 30/B-список); чтение main' + B + 'data' + B + 'Made' + B + 'z — правило 18/23. Набросок после решения о call.'),
(G+'computed_line_publishes.lm3','4082accf7513c87e0fe3ca9d7ef972602525c70becd9845b885a3df79af332e1','selfbuild/inputs.list + graph-full',G+'computed_line_publishes.expected',F0,'B','(набросок) FiveArea; BuildArea; Observed','computed-строка + публикация (правила 18/26/30)','09',
 'Текст не готовился. Computed в данных sub build, call: Computed, публикация x в слот объявления в конце запуска — правило 18/26 + двухоперандный call (правило 30). Набросок после решений.'),
(G+'computed_self_refused.lm3','72d80b86f5ecfd1d9646fea33e2203d8d65d2fa872ed0c78abef7b9bcc804839','selfbuild/inputs.list + graph-full',G+'computed_self_refused.expected',F0,'B','(набросок) FiveArea; MainArea; Observed','computed над собой + call (правила 18/30)','09',
 'Текст не готовился. Computed находит x без значения выше строки int: x five() — отказ 5; call: Computed (правило 30); чтение main' + B + 'data' + B + 'Computed' + B + 'y — правило 18/23. Набросок после решений.'),
(D+'absent_head_definition.lm2','7e2ef10676f82f3de78227b008e1d7b97e911a53bdb10f35bfe87ab8a7667e80','selfbuild/inputs.list + full-suite.tsv:141 (runs, вход 7)',D+'absent_head_definition.expected','head-declarations - опись, текст не готовился','B','(набросок)_areas по отсутствующим головам','правило 22 (именованный вход) + семантика отсутствующей головы','09',
 'Текст не готовился. Строка с заданным входом 7 в этой правке на R0 не переводится (правило 22); отсутствующая голова (x: j, fld: a, absent_name: v, y: i) определяет именованную Structure — норма provenance :468-476; send: exit и разделы --- — прежний машинный каркас. Файла .expected нет (эталон — код выхода из full-suite). Набросок после решения об отсутствующих головах и входе.'),
(D+'absent_head_return_refused.lm2','0a56307c7b5a0cbce3b340d6f1eba0f22b75d0aab69489f88055a78523184c24','selfbuild/inputs.list + full-suite.tsv:142 (refuses: return value has incompatible type)',D+'absent_head_return_refused.expected','head-declarations - опись, текст не готовился','B','(набросок) FArea; Observed','правило 22 + отказ возврата Structure как int','09',
 'Текст не готовился. Отказ return: x (Structure вместо int) — общее правило проверки результата; строка с именованным входом не переводится (правило 22); send: exit — прежний каркас. Эталон — строка отказа full-suite:142 (absent_head_return_refused.lm2:7:13). Набросок: FArea со Structure-полем x и return: int — отказ сохраняется при действующей проверке результата.'),
]
with io.open('cards.tsv', 'a', encoding='utf-8', newline='') as f:
    for r in rows:
        f.write(T.join(r) + NL)
print('appended', len(rows))
import collections
rows2 = [r for r in io.open('cards.tsv', encoding='utf-8').read().splitlines() if r and not r.startswith('#')]
n = 0
for r in rows2:
    p = r.split(chr(9))
    if len(p) > 8 and p[8] == '09':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '09')
print('batch 09 rows:', n, 'tally:', dict(c))
