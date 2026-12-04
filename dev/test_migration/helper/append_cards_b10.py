import io
NL = chr(10)
T = chr(9)
B = chr(92)
F0 = 'fn/sub/collector - опись, текст не готовился'
F1 = 'fn/sub/collector - helper, ручной перенос (черновик в drafts/)'
D = 'selfbuild/tests/dyn/'
COL = 'a form with a colon declares and writes no known place: assign with :='
ASG = ':= writes a place already known: its left side is not one here'
rows = [
(D+'address_of_local.lm2','53c89fc1512e96684e93334e26167d2b509d2ad5c0518cf0a54f7f6a0e4cc0ff','selfbuild/inputs.list + full-suite.tsv:337 (runs, вход 7)',D+'address_of_local.expected','op-414 witness - опись, текст не готовился','B','(набросок) NextLevelArea; OuterPpArea; FirstCharArea; OuterTextArea; Observed','машинный вход (правило 22) + адреса @ (lowlevel-address)','10',
 'Текст не готовился. Адрес локали @x совпадает с самой локалью для int и C-указателя (9 и 97), цитаты @@: quote, cast: — маршрут адресов и ссылок (правило 43/lowlevel-address) на машинном входе. Набросок после решения о маршруте адресов.'),
(D+'arena_hot_subsequence.lm2','2385f144d36e285704bcb1dd2b0ca3122afc0e29b9896a591c10628c46eb46b1','selfbuild/inputs.list + full-suite.tsv:315 (machine, вход 7, ahs_check)',D+'arena_hot_subsequence.expected','kernel-selftest - опись, текст не готовился','B','(набросок) AhsWholeArea; AhsCheckArea; Observed','машинный режим + C-ABI арены','10',
 'Текст не готовился. Самопроверка ядра: подпоследовательность горячих видов арены (predef l2src-заголовков, c.calloc, lmx_arena_*). Машинный режим и C-ABI ядра — вне R0-переноса. Набросок не составляется до решения о машинных самопроверках.'),
(D+'assign_known.lm2','9cdfca2641bcb39a19cd65d3fd5f3b99a54b1064bbda7bc5cfa7a43a6e7cdf0c','selfbuild/inputs.list + full-suite.tsv:209 (runs, вход 7)',D+'assign_known.expected',':= slice - опись, текст не готовился','B','(набросок) OneArea; TwoArea; FArea; SwapArea; RunArea; Observed','машинный вход (правило 22) + сигнатура cb(fn: () int) (правило 32)','10',
 'Текст не готовился. := по известному месту (локаль, формал, путь, ссылка на метод); формал cb(fn: () int) с переприсваиванием cb := two внутри метода — сигнатурный маршрут (правило 32) на машинном входе. Набросок после решения о сигнатурах.'),
(D+'assign_method_name_refused.lm2','94d17f3a1b969b97d22ca68c232209204a8a1eb92b2f32f8a16b84cee6318ad6','selfbuild/inputs.list + full-suite.tsv:218 (refuses: writing a hidden input that has no activation value is not supported yet)',D+'assign_method_name_refused.expected',':= slice - опись, текст не готовился','B','(набросок) OneArea; TwoArea; FArea; Observed','субъект отказа снят вместе с fn (область вместо юнит-поля)','10',
 'Текст не готовился. Прежний отказ: запись имени метода (юнит-поле вызываемого) — механизм исчез вместе с fn (fn -> область, правило 1); запись OneArea' + B + 'one := TwoArea' + B + 'two — запись поля тела, другая проверка. Набросок: наблюдение «тело не записываемое место» после решения.'),
(D+'assign_quoted_head_limit.lm2','217572806ef18444eab89848a4706d53f678c4a4ebd2110f1441d6752a8f496a','selfbuild/inputs.list + full-suite.tsv:226 (refuses: unsupported body)',D+'assign_quoted_head_limit.expected',F1,'B','(пример в drafts/) FArea','лимит снят в графовом маршруте (наблюдение)','10',
 'Перенос в drafts/assign_quoted_head_limit.lm2.dyn-refusal. RUN (run-359): отказ «unsupported body» НЕ воспроизведён — P0 нормализует `x` := 5 в :=: x 5, вызов проходит, выход 0 (запись работает). Причина отказа прежнего теста не сохраняется — класс B; тест лимита уходит в историю либо новый положительный пин (вопрос в questions.md п.5). Нативная игла full-suite:226 — маршрут нативного компилятора, моими средствами недоступен (окно закрыто).'),
(D+'assign_typed_known.lm2','250f52e01d25aeca6951931fbc9f4cc52fa10693c3917b0eb4e36abc560d8247','selfbuild/inputs.list + full-suite.tsv:222 (runs, вход 7)',D+'assign_typed_known.expected',':= slice - опись, текст не готовился','B','(набросок) RunArea; Observed','машинный вход (правило 22)','10',
 'Текст не готовился. Положительный контроль := с типизированной правой (x := int: 5, s := size_t: 3U) — повторная типизированная запись (REPEATED-DECL-TYPED-RECEPTION) на машинном входе. Набросок: RunArea + Observed после решения о входе.'),
(D+'assign_typed_unknown_refused.lm2','0d48614146784fa77ab40832685ddfe45851892c94b6408e1331012d5a60eef0','selfbuild/inputs.list + full-suite.tsv:228 (refuses: ' + ASG + ')',D+'assign_typed_unknown_refused.expected',F1,'B','(пример в drafts/) FArea','маршруты отказов расходятся: граф 3, нативная игла 228','10',
 'Перенос в drafts/. RUN (run-358): графовый маршрут не отказывает на переводе — отвечает 3 на выполнении (запись zz := int: 5 в неизвестное место). Нативная игла «' + ASG + '» — поведение нативного компилятора, недоступного мне (окно закрыто). Наблюдение записано; класс B до сверки маршрутов.'),
(D+'assign_unknown_refused.lm2','db11d3e719ec0812827634953e67883bcbabcf2346efd463219296a4c111bf7c','selfbuild/inputs.list + full-suite.tsv:210 (refuses: ' + ASG + ')',D+'assign_unknown_refused.expected',F1,'B','(пример в drafts/) FArea','маршруты отказов расходятся: граф 3, нативная игла 210','10',
 'Перенос в drafts/. RUN (run-357): графовый маршрут отвечает 3 (zz := 5 в неизвестное место на выполнении), отказ на переводе не наблюдается. Нативная игла — маршрут нативного компилятора. Наблюдение записано; класс B до сверки маршрутов.'),
(D+'bound_order_axby.lm2','077cc818f12e3c2fe4fc1f1ff666d6a8f431c6d6c605d6df352f8f3ec968f8a7','selfbuild/inputs.list + full-suite.tsv:185 (runs, вход 7)',D+'bound_order_axby.expected','op-305 - опись, текст не готовился','B','(набросок) Trace; Fail; Places; Two; Dflt; Observed','машинный вход (правило 22); порядок фактических — правило 45','10',
 'Текст не готовился. Порядок: выбор до вычисления фактических, каждый фактический принимается своим формалом сразу (1323), отказ приёмки останавливает (13), отсутствие формала не отказ (95/9 — решение автора 2026-11-16) — правило 45 фиксирует этап; машинный вход. Набросок после решения о входе.'),
(D+'bound_typed_reception.lm2','df87e4712b8c7717adf6e4173175e695830c1de4ba571e1951b32594b84c2f9d','selfbuild/inputs.list + full-suite.tsv:181 (runs, вход 7)',D+'bound_typed_reception.expected','op-305 - опись, текст не готовился','B','(набросок)_areas приёма; Observed','машинный вход (правило 22)','10',
 'Текст не готовился. Типизированный приём фактических по формалам на машинном входе (правило 22). Набросок после решения о входе.'),
(D+'call_launch_throws_obligation.lm2','c3bbfa6caa910922648161f2e8049f1f8e5766288f968e9864ff6b00d2e2aa54','selfbuild/inputs.list + full-suite.tsv:349 (runs, вход 7)',D+'call_launch_throws_obligation.expected','op-418 - опись, текст не готовился','B','(набросок)_areas с throws; Observed','машинный вход (правило 22)','10',
 'Текст не готовился. Обязанность throws при launch на машинном входе (правило 22). Набросок после решения о входе.'),
(D+'call_throws_obligation.lm2','90d97b761a1b3628be139b44ac951be492c8acae8937568cffddd5aeb52b401f','selfbuild/inputs.list + full-suite.tsv:348 (runs, вход 7)',D+'call_throws_obligation.expected','op-418 - опись, текст не готовился','B','(набросок) BadArea; Observed','машинный вход (правило 22)','10',
 'Текст не готовился. Обязанность throws при call: отказ до тела без catch (entered 0), вход с catch: Bad, payload 5 — на машинном входе (правило 22). Набросок после решения о входе.'),
(D+'callable_place_signature.lm2','44a22b8094c90ccc60d8410b74a9e08109c5a507624db8b1e228e4466d2daa99','selfbuild/inputs.list + full-suite.tsv:144 (runs, вход 7)',D+'callable_place_signature.expected','op-286 - опись, текст не готовился','B','(набросок) GArea; HArea; Observed','сигнатуры вызываемых мест (правило 32) + машинный вход','10',
 'Текст не готовился. Вызываемое место хранит callable; запись несовместимого fn/sub — неявный satisfies до изменения (правило 32); call над fn без формалей не отказ (решение автора 2026-11-16). Машинный вход. Набросок после приёмки пути сигнатур.'),
(D+'code_place_absent_assigned.lm2','355bf3312c8b145bc0312e15d13cce976dffa81d0a10465631e671eaa8f89676','selfbuild/inputs.list + full-suite.tsv:353 (runs, вход 7)',D+'code_place_absent_assigned.expected','op-420 - опись, текст не готовился','B','(набросок) D; E; S; T; ThroughPlaceArea; DirectArea; Observed','call с двумя операндами (правило 30) + данные запуска (18)','10',
 'Текст не готовился. Свои места кода, которых нет в данных, не публикуются (кадр 20261115 п.2); call(D held) / call(E S) — двухоперандный call (правило 30); data' + B + 'seen — явный путь. Набросок после решения о call.'),
(D+'code_place_data_input.lm2','438ce413912f535c2ca9be59b72271e14080522f59052ab39bbcb3277f2fa047','selfbuild/inputs.list + full-suite.tsv:354 (runs, вход 7)',D+'code_place_data_input.expected','op-420 - опись, текст не готовился','B','(набросок) D; S; OverFormalArea; OverNamedArea; Observed','call с двумя операндами (правило 30) + данные запуска (18)','10',
 'Текст не готовился. Место кода, объявленное данными, держит значение данных от входа; call(d S) / call(D S) — правило 30; формал @: d D — правило 43. Набросок после решения о call.'),
(D+'code_write_walked.lm2','c5743e8cb20cceebfa9a20d15cab32fd32d3d40ca38c87964bd92c4b98d2fbd7','selfbuild/inputs.list + full-suite.tsv:122 (runs, вход 7, f)',D+'code_write_walked.expected','walk-route - опись, текст не готовился','B','(набросок) TargetArea; ReplacementArea; CallerArea; PutBodyArea; MArea; Observed','перезапись тела (--walk-methods) — маршрут ходока','10',
 'Текст не готовился. Под --walk-methods тело target перезаписывается телом replacement (quote' + B + 'code := src' + B + 'code) — маршрут ходока и перезапись тел, не определённая правилами 1-45. Набросок после решения о перезаписи тел.'),
(D+'colon_known_call_refused.lm2','7cbbffa2f6423b7f2175f208fd70f75ddd7d717a680e5a50de7de720bd02e633','selfbuild/inputs.list + full-suite.tsv:251 (refuses: ' + COL + ')',D+'colon_known_call_refused.expected',F1,'B','(пример в drafts/) GArea; FArea','маршруты отказов расходятся: граф 8, нативная игла 251','10',
 'Перенос в drafts/. RUN (run-355): графовый маршрут принимает i: GArea' + B + 'g() и отвечает 8 на выполнении. Нативная игла «' + COL + '» — маршрут нативного компилятора (окно закрыто). Наблюдение записано; класс B до сверки маршрутов.'),
(D+'colon_known_deref_refused.lm2','7ce791c4d7497a49524da1ec304bf362ed9eef6ce6ed888fb044c50025d788d1',D[:0]+'selfbuild/inputs.list + full-suite.tsv:255 (refuses: ' + COL + ')',D+'colon_known_deref_refused.expected',F1,'B','(пример в drafts/) FArea','маршруты отказов расходятся: граф 3, нативная игла 255','10',
 'Перенос в drafts/. Бывший корневой int: x 1 перенесён локалью тела (субъект — отказ deref-записи, @ адресует ту же локаль). RUN (run-356): графовый маршрут отвечает 3. Нативная игла «' + COL + '» — маршрут нативного компилятора. Наблюдение записано; класс B.'),
(D+'colon_known_literal_refused.lm2','edd2963dff5c9bcf37994ac52579c4db403035f3d0c6cfb671c0e21682d973ce','selfbuild/inputs.list + full-suite.tsv:249 (refuses: ' + COL + ')',D+'colon_known_literal_refused.expected',F1,'B','(пример в drafts/) GArea; FArea','маршруты отказов расходятся: граф 8, нативная игла 249','10',
 'Перенос в drafts/. RUN (run-353): графовый маршрут принимает i: 6 и отвечает 8. Нативная игла «' + COL + '» — маршрут нативного компилятора. Наблюдение записано; класс B.'),
(D+'colon_known_name_refused.lm2','de35357b44f7d55f94882a7a7a11f3927ef9190d7e19682192c3d0b33cceb5d0','selfbuild/inputs.list + full-suite.tsv:250 (refuses: ' + COL + ')',D+'colon_known_name_refused.expected',F1,'B','(пример в drafts/) FArea','маршруты отказов расходятся: граф 8, нативная игла 250','10',
 'Перенос в drafts/. RUN (run-354): графовый маршрут принимает i: j и отвечает 8. Нативная игла «' + COL + '» — маршрут нативного компилятора. Наблюдение записано; класс B.'),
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
    if len(p) > 8 and p[8] == '10':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '10')
print('batch 10 rows:', n, 'tally:', dict(c))
