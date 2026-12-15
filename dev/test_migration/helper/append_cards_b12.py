import io
NL = chr(10)
T = chr(9)
F0 = 'fn/sub/collector - опись, текст не готовился'
D = 'selfbuild/tests/dyn/'
rows = [
(D+'frame_description_gc.lm2','c713ebd8f3658b552f71579122b3428244a52155e07719ff8cd364ab2fbd3844','selfbuild/inputs.list + full-suite.tsv:286 (machine, вход 7, wd_description_gc_check)',D+'frame_description_gc.expected',F0,'B','(набросок)_areas описания; Observed','machine + GC-маршрут','12',
 'Текст не готовился. Выбранное вычисляемое описание переживает подмену источника и явную зачистку корней исполнения (machine, wd_description_gc_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'free_c_abi.lm2','9497f3c647af74fea47a56df001980b824fa5bf9fa694f0e3df43e62675a8564','selfbuild/inputs.list + full-suite.tsv:117 (runs, вход 7)',D+'free_c_abi.expected',F0,'B','(набросок)_areas C-дверей; Observed','машинный вход (22) + C-контракты (33)','12',
 'Текст не готовился. Свободное (типизированное в работе) значение у сырых потребителей с известным C-контрактом: объявление predef-документа называет параметр C-двери (правило 33). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_c_pointer.lm2','033155c12cbf821624bb543ed4a8155c8f4dcffcb414e550b0b21a2cce9c72bf','selfbuild/inputs.list + full-suite.tsv:120 (runs, вход 7)',D+'free_c_pointer.expected',F0,'B','(набросок)_areas указателей; Observed','машинный вход (22) + C-указатели (33/43)','12',
 'Текст не готовился. Свободное значение у C-указательных потребителей. Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_entry_binding.lm2','9224b3e2b82e97c45c482c99e4c88a88df3d159a9e14173b9f18ceb9d7f3b064','selfbuild/inputs.list + full-suite.tsv:62 (runs, вход 7)',D+'free_entry_binding.expected',F0,'B','(набросок) LeafArea; RelayArea; Point; Observed','машинный вход (22) + связывание входа','12',
 'Текст не готовился. Только leaf читает ticket; relay выполняется без входа, вызывающий relay может дать его; leaf требует связывание при достижении своего входа (вход = Point). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_field_places.lm2','38513e6cc4b362d6eb2eed2318b09e7cb33e56b9ec123f2e40b96ae3dc70f22b','selfbuild/inputs.list + full-suite.tsv:118 (runs, вход 7)',D+'free_field_places.expected',F0,'B','(набросок)_areas держателей; Observed','машинный вход (22) + свободные значения','12',
 'Текст не готовился. Поле по имени из типизированного в работе держателя, одно хранение в нативном и ходоке; путь с хвостом передаёт значение существующему полю после обычного допуска. Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_graph_address.lm2','0a69c73dc3ca633dbf5de987115f1684110b8bfdb8b9b2bcb9dff971948a803f','selfbuild/inputs.list + full-suite.tsv:92 (runs, вход 7)',D+'free_graph_address.expected',F0,'B','(набросок)_areas адресов; Observed','машинный вход (22) + адрес свободного имени','12',
 'Текст не готовился. Адрес свободного имени, связанного ссылкой графа — типизированная в работе ссылка на ячейку входа активации (ядро, P1-PTR-COVERAGE). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_held_model.lm2','74ffa81361fd6e8514e464df525976dd2796a3f63c9e1fb7e87df3677ff32964','selfbuild/inputs.list + full-suite.tsv:95 (runs, вход 7)',D+'free_held_model.expected',F0,'B','(набросок) Point; Observed','машинный вход (22)','12',
 'Текст не готовился. Держатель Point (int: y 2) со свободными значениями. Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_held_receive.lm2','0e5c927f36d58ac95a9fc4a1befcd69b2bbc33cb230c7134b4b595fa3bb82360','selfbuild/inputs.list + full-suite.tsv:94 (runs, вход 7)',D+'free_held_receive.expected',F0,'B','(набросок)_areas приёма; Observed','машинный вход (22) + приём с моделью','12',
 'Текст не готовился. Удержанный числовой захват берёт отсутствующее умолчание или значение вызывающего через обычный принимающий преобразователь программы (size_t: increment 2U). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_index_places.lm2','57b349811605e66eb3774098afc292f1b757a998d2608af7bb7f03877a25f129','selfbuild/inputs.list + full-suite.tsv:116 (runs, вход 7)',D+'free_index_places.expected',F0,'B','(набросок)_areas индексов; Observed','машинный вход (22) + Array/указатели','12',
 'Текст не готовился. Удержанный скрытый вход даёт фактический Array или указатель; допустимые INDEX-места читаются, пишутся и адресуются в нативном L2 и ходоке; недопустимые границы и не-ссылочные операнды отказывают. Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_machine_ops.lm2','b82ee4cf01435a421abcfdaf63d23f9695229c7900f54e0c19e9e2777f0cb18b','selfbuild/inputs.list + full-suite.tsv:82 (runs, вход 7)',D+'free_machine_ops.expected',F0,'B','(набросок)_areas операций; Observed','машинный вход (22) + профиль машины','12',
 'Текст не готовился. Битовые и сдвиговые операторы машинного профиля над свободным операндом — одна реализация ядра (BITWISE-OPERATORS-NOT-CLASSIFIED, срез 259). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_model_admit.lm2','fcde5d23787b8fecbd8bc74a2df1158c9ed0796e368a704cd1de20a624f4f1fc','selfbuild/inputs.list + full-suite.tsv:87 (runs, вход 7)',D+'free_model_admit.expected',F0,'B','(набросок)_areas допуска; Observed','машинный вход (22) + приём по модели','12',
 'Текст не готовился. Свободное значение принимается местом С принимающей моделью во время работы, в обоих исполнителях (срез 260). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_name_chain.lm2','12e9e79abc8ea980a24020896d84b28de1486f6db0c483e675f9643c9bb9c020','selfbuild/inputs.list + full-suite.tsv:61 (runs, вход 7)',D+'free_name_chain.expected',F0,'B','(набросок)_areas цепочки; Observed','машинный вход (22) + цепочка активаций','12',
 'Текст не готовился. Свободное имя разрешается по цепочке записей активаций — ближайшая текущая привязка первая; поле данных, которого активация не держит, не публикуется (срез 254). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_number_places.lm2','fb8f204af3a02aba758143f6904432ec59c9503ad0211b18da328df52e9c39a7','selfbuild/inputs.list + full-suite.tsv:97 (runs, вход 7)',D+'free_number_places.expected',F0,'B','(набросок)_areas чисел; Observed','машинный вход (22)','12',
 'Текст не готовился. Записанная int-цель принимает фактическое свободное значение на каждом маршруте (int: quote 11; fn copy_value). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_pointer_paths.lm2','e284c9b3f29df107497ec6c9dd870544b42dc99a7d2b383c50f1a080e22479e5','selfbuild/inputs.list + full-suite.tsv:77 (runs, вход 7)',D+'free_pointer_paths.expected',F0,'B','(набросок)_areas путей; Observed','машинный вход (22) + deref/@ свободного имени','12',
 'Текст не готовился. Разыменование \\quote, запись \\quote: v и адрес @ quote свободного имени (срез 258; решение автора по @x 2026-11-02). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_result_convert.lm2','cc7742db42c177d4d170cd5b1700bc93313b5cf12309667e2dec73503744bac3','selfbuild/inputs.list + full-suite.tsv:73 (runs, вход 7)',D+'free_result_convert.expected',F0,'B','(набросок)_areas результата; Observed','машинный вход (22) + приём результата','12',
 'Текст не готовился. Объявлённый результат пройденного метода принимает каждое присутствующее типизированное в работе значение одним допуском ядра (срез 257). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_slot_rebind.lm2','c9bc87a3118c6924cdc900a85ad26dca3adae72542ae621b25e9a057a39aa179','selfbuild/inputs.list + full-suite.tsv:119 (runs, вход 7)',D+'free_slot_rebind.expected',F0,'B','(набросок)_areas слотов; Observed','машинный вход (22) + перезапись слота','12',
 'Текст не готовился. Слот со Structure или Array напрямую, записанный именем из типизированного в работе держателя, перезаписывается как PUT_REF после обычного допуска (срез 272). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_value_consumers.lm2','308532d2d0d1e250583a590fa45523ba7ced9ce656ec29f163a488a9e5382157','selfbuild/inputs.list + full-suite.tsv:69 (runs, вход 7)',D+'free_value_consumers.expected',F0,'B','(набросок)_areas потребителей; Observed','машинный вход (22) + потребители свободного значения','12',
 'Текст не готовился. Потребители типизированного в работе значения общей семантикой работы: префиксный знак, арифметика, сравнения (срез 256). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'free_value_types.lm2','3abea2c1324db43c7052d5961bc8fe4d3ea1313fb3c09192fa610ad116f6b69c','selfbuild/inputs.list + full-suite.tsv:66 (runs, вход 7)',D+'free_value_types.expected',F0,'B','(набросок)_areas типов; Observed','машинный вход (22) + тип в работе','12',
 'Текст не готовился. Свободное имя типизировано в работе — его тип это тип значения ближайшей привязки, читается там, где значение используется (срез 255). Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'graph_call_explicit_roots.lm2','24d223fe324d5c5927f745dbde7e1ace878d914cb14296e1eb75b16283bf0b7b','selfbuild/inputs.list + full-suite.tsv:361 (machine, вход 7, cer_roots_check)',D+'graph_call_explicit_roots.expected',F0,'B','(набросок)_areas корней; Observed','machine + явные корни вызова','12',
 'Текст не готовился. Явный вызов ресивера держит то, что дают операнды, и Structure без родителя выполняется (21.7 K2, S3); цепочка корней исполнения линейна (machine, cer_roots_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_context_ownership.lm2','a11030107f1f420c637b92c81d4ee58b2e1a19ee11cb102ac6572ada4b749248','selfbuild/inputs.list + full-suite.tsv:313 (machine, вход 7, wc_graph_context_check)',D+'graph_context_ownership.expected',F0,'B','(набросок)_areas арены; Observed','machine + арена графа','12',
 'Текст не готовился. Метаданные арены сохраняют имена при присоединении и изолируют одновременные обходы (predef lmx_graph, machine). Набросок не составляется до решения о машинных самопроверках.'),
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
    if len(p) > 8 and p[8] == '12':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '12')
print('batch 12 rows:', n, 'tally:', dict(c))
