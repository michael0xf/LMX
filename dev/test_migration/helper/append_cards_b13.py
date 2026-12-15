import io
NL = chr(10)
T = chr(9)
F0 = 'fn/sub/collector - опись, текст не готовился'
F1 = 'fn/sub/collector - helper, ручной перенос (черновик в drafts/)'
D = 'selfbuild/tests/dyn/'
rows = [
(D+'graph_copy_names.lm2','d8f8beffa8645debf33c686add6eb2281339ba9fdeca8ac992efe1b611161eab','selfbuild/inputs.list + full-suite.tsv:309 (machine, вход 7, gcn_check)',D+'graph_copy_names.expected',F0,'B','(набросок)_areas имён копий; Observed','machine + имена копий','13',
 'Текст не готовился. Имена копий в графе (machine, gcn_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_input_pass.lm2','ee424207d697efc957a86500c323e4e146c31550bd2a9d6339d5648659570986','selfbuild/inputs.list + full-suite.tsv:317 (machine, вход 7, gi_check)',D+'graph_input_pass.expected',F0,'B','(набросок)_areas входов; Observed','machine + передача входов','13',
 'Текст не готовился. Передача входов графа (machine, gi_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_mutation.lm2','54fc32b2c82a5eeeee4d24a51ef57687e9ce2f015f2c3987461370ff36c9e367','selfbuild/inputs.list + full-suite.tsv:311 (machine, вход 7, gm_check)',D+'graph_mutation.expected',F0,'B','(набросок)_areas мутаций; Observed','machine + мутации графа','13',
 'Текст не готовился. Мутации графа (machine, gm_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_name_lifetime.lm2','cb3b76439c91ce1be56af0d10f6bf80badda3c9bf4b2a08bcc972277c0d4d173','selfbuild/inputs.list + full-suite.tsv:298 (machine, вход 7, gn_lifetime_check)',D+'graph_name_lifetime.expected',F0,'B','(набросок)_areas времён жизни; Observed','machine + время жизни имени','13',
 'Текст не готовился. Время жизни имени в графе (machine, gn_lifetime_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_place_owner.lm2','b829645f9990bf6f6ce0794b0aacc8ec6d4f13117e0d131938876979fa4c2095','selfbuild/inputs.list + full-suite.tsv:301 (machine, вход 7, go_owner_check)',D+'graph_place_owner.expected',F0,'B','(набросок)_areas владельцев; Observed','machine + владелец места','13',
 'Текст не готовился. Владелец места графа (machine, go_owner_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_private_binding.lm2','abc4ef92d750070bdb4291fdfc4521126671aedda0107301b7616ab80a6afa15','selfbuild/inputs.list + full-suite.tsv:300 (machine, вход 7, gp_private_check)',D+'graph_private_binding.expected',F0,'B','(набросок)_areas привязок; Observed','machine + private-привязка графа','13',
 'Текст не готовился. private-привязка в графе (machine, gp_private_check; private снят правилом 13 — машинная форма ждёт решения). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_scalar_working.lm2','010bbcb763de77e2c29eed653aff45ff4e42c773333893f1baaacc4c2bf2a0a0','selfbuild/inputs.list + full-suite.tsv:292 (machine, вход 7, gs_working_check)',D+'graph_scalar_working.expected',F0,'B','(набросок)_areas скаляров; Observed','machine + скаляры в работе','13',
 'Текст не готовился. Скаляры в рабочем графе (machine, gs_working_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_structure_result.lm2','3b3dea0f1c4da143beb0febba818833e564b0e970d79bead55eeecc8c11061b8','selfbuild/inputs.list + full-suite.tsv:314 (machine, вход 7, gsr_check)',D+'graph_structure_result.expected',F0,'B','(набросок)_areas результатов; Observed','machine + результат-Structure','13',
 'Текст не готовился. Structure как результат в графе (machine, gsr_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'graph_typed_terminal.lm2','e37e9404a6bd9c3364032ba112788f0280023482a53c4cc6973257f8ed6ebd3b','selfbuild/inputs.list + full-suite.tsv:294 (machine, вход 7, gt_check)',D+'graph_typed_terminal.expected',F0,'B','(набросок)_areas терминалов; Observed','machine + типизированные терминалы','13',
 'Текст не готовился. Типизированные терминалы графа (machine, gt_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'head_index_array_refused.lm2','5eb87bb8a883bc358bfa6901a9c325050f83f1937d3fef453dc703f4fe4e0133','selfbuild/inputs.list + full-suite.tsv:358 (refuses: the array type in a head waits for the answer of the author)',D+'head_index_array_refused.expected',F1,'B','(пример в drafts/) SlotOneArea; WriteArrayArea','','13',
 'Перенос в drafts/. RUN (run-390) --exit 2: отказ воспроизведён в моём маршруте на сборке — build answered 2 (типовая запись char[]: v в индексе головы отвергнута проходом). Нативная игла (full-suite:358) — маршрут нативного транслятора, недоступен (указание -39); расхождение — наблюдение.'),
(D+'head_index_old.lm2','1c3fc31e6e186060371c7bcf354154018c0d01693e1abf4107d89b33496ee062','selfbuild/inputs.list + full-suite.tsv:356 (runs, вход 7)',D+'head_index_old.expected',F0,'B','(набросок)_areas голов; Observed','машинный вход (22)','13',
 'Текст не готовился. Прежняя форма индекса головы на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'head_index_typed.lm2','0c16dc6650a57a6795dea4d51cd53c6e5f0cec2b4a41c2537291f07de48036ef','selfbuild/inputs.list + full-suite.tsv:357 (runs, вход 7)',D+'head_index_typed.expected',F0,'B','(набросок)_areas голов; Observed','машинный вход (22)','13',
 'Текст не готовился. Типовая запись в индексе головы (допустимая форма) на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'held_structure_places.lm2','1e6cbb559318d5e6161852c8080c32c66d2518f433cf05b2efa6970ddc863cf3','selfbuild/inputs.list + full-suite.tsv:106 (runs, вход 7)',D+'held_structure_places.expected',F0,'B','(набросок) Point; Observed','машинный вход (22)','13',
 'Текст не готовился. Места удержанной Structure на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'immutable_formal.lm2','d3d033dfdd32ad20b6382341b5ab756bd22984cd2abdcf2b7ca33e21892244a9','selfbuild/inputs.list + full-suite.tsv:130 (runs, вход 7)',D+'immutable_formal.expected',F0,'B','(набросок)_areas неизменяемых; Observed','машинный вход (22) + const-формал','13',
 'Текст не готовился. Неизменяемый формал (const) на машинном входе 7 (правило 22; const-семантика — правило 46, модификаторы namespace). Набросок после решения о входе.'),
(D+'immutable_formal_cell.lm2','28bfa9e9d5f27b57981b00021f100abca490c267fdf8809ad4fb07c7e9970c97','selfbuild/inputs.list + full-suite.tsv:131 (runs, вход 7)',D+'immutable_formal_cell.expected',F0,'B','(набросок)_areas ячеек; Observed','машинный вход (22) + const-формал','13',
 'Текст не готовился. Неизменяемый формал-ячейка на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'immutable_reached_write.lm2','b7bee426013268228916907ccecb16e9d807c4aa362f9b1216cd6bacabb600c7','selfbuild/inputs.list + full-suite.tsv:148 (runs, вход 7)',D+'immutable_reached_write.expected',F0,'B','(набросок)_areas записей; Observed','машинный вход (22) + const-запись','13',
 'Текст не готовился. Запись в достигнутое неизменяемое место на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'index_checked_access.lm2','5cf58c8cc3ea6d0ce479fbc2cdaa0f2c49f69b613286e515ec5adaaf35dfbd0f','selfbuild/inputs.list + full-suite.tsv:360 (runs, вход 7, f)',D+'index_checked_access.expected',F0,'B','(набросок) CheckedRhsArea; Observed','машинный вход (22) + проверки интерпретатора','13',
 'Текст не готовился. Проверки интерпретатора внутри переносимых методов в форсированном маршруте; заведомо недопустимые смещения нативным телом не выполняются. Вход 7 (правило 22). Набросок после решения о входе.'),
(D+'index_integer_value.lm2','8c7295045c677a408e99936d2c24eab0f7391dbba8bede88437fc0152234ed44','selfbuild/inputs.list + full-suite.tsv:359 (machine, вход 7, ii_value_check)',D+'index_integer_value.expected',F0,'B','(набросок)_areas индексов; Observed','machine + целые значения индексов','13',
 'Текст не готовился. Целые значения индексов (machine, ii_value_check). Набросок не составляется до решения о машинных самопроверках.'),
(D+'index_numeric_receive.lm2','da2441694bf9fd823aea8724ad9ee0f685398561690ad3e89930ae28a5293cea','selfbuild/inputs.list + full-suite.tsv:149 (runs, вход 7)',D+'index_numeric_receive.expected',F0,'B','(набросок)_areas приёма; Observed','машинный вход (22) + числовой приём','13',
 'Текст не готовился. Числовой приём индексов (допустимые маршруты натив/ходок) на машинном входе 7 (правило 22). Набросок после решения о входе.'),
(D+'index_numeric_unavailable.lm2','1663620b50c73c08a8b436c7848ffe1d5557018530659418728d077c8ef496a1','selfbuild/inputs.list + full-suite.tsv:150 (runs, вход 7)',D+'index_numeric_unavailable.expected',F0,'B','(набросок)_areas приёма; Observed','машинный вход (22) + недоступный маршрут приёма','13',
 'Текст не готовился. Число другого типа, чьё преобразование называет неопределённый приёмник программы, принимается недоступным маршрутом — достигнутый приём это неявный convert, ветвь без выполнения ничего не поднимает (срез 299). Вход 7 (правило 22). Набросок после решения о входе.'),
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
    if len(p) > 8 and p[8] == '13':
        n += 1
        assert len(p) == 10, ('bad cols', p[0], len(p))
c = collections.Counter(r.split(chr(9))[5] for r in rows2 if len(r.split(chr(9))) > 8 and r.split(chr(9))[8] == '13')
print('batch 13 rows:', n, 'tally:', dict(c))
