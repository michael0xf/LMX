# Примеры исходного кода

В каждом разделе собраны варианты одной задачи. Начните с описания и ожидаемого результата, затем откройте исходник по имени файла. В примерах с намеренной ошибкой указано, какое правило нарушено.

Некоторые примеры показывают только часть программы. В них удобно сначала найти метод, затем посмотреть, какие данные ему доступны. Роль родительской структуры объясняет раздел [DATA и CODE](LMX_semantics.ru.md#data-code-roles).

## Темы

- [DATA и call frames](#data-frames)
- [Lexical binding и dynamic binding](#dynamic-binding)
- [Присваивание и изменение мест](#assignment-forms)
- [Массивы: хранение, форма и инициализация](#array-storage)
- [Выражения над массивами и матрицами](#array-expressions)
- [Обход последовательностей и управление циклом](#sequence-traversal)
- [Условные выражения и срезы](#expression-slices)
- [Границы групп и формы операторов](#lmx-expression-revision)
- [Глубина поэлементного обхода](#operator-depth)
- [Обработка отказов](#catch)
- [Операторы с внешними библиотеками](#external-operators)

<a id="data-frames"></a>
<a id="data-и-кадры-вызовов"></a>
## DATA и call frames

У методов может быть одна шапка. Каждый вызов получает **call frame** — собственное рабочее состояние с местами объявленных входов и локальных переменных CODE. **Free name** — имя, которое метод ищет за пределами собственных объявлений; оно может обратиться к месту активного владельца по связи с местом объявления метода. Сравните [два примера с `change`](LMX_semantics.ru.md#retained-data-frame).

[Описание и ожидаемые результаты](../docs/spec/examples/data_frames/README.md).

- [001_own_and_retained_outer.lm3](../docs/spec/examples/data_frames/001_own_and_retained_outer.lm3) — Собственный вход и доступ к внешней переменной по лексической связи. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__001_own_and_retained_outer.lm3).
- [002_multiple_depths.lm3](../docs/spec/examples/data_frames/002_multiple_depths.lm3) — Лексический доступ к внешнему месту через несколько уровней. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__002_multiple_depths.lm3).
- [003_sibling_branches.lm3](../docs/spec/examples/data_frames/003_sibling_branches.lm3) — Соседние методы и доступ к внешней переменной без собственного объявления. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__003_sibling_branches.lm3).
- [004_recursive_own_data.lm3](../docs/spec/examples/data_frames/004_recursive_own_data.lm3) — Рекурсивные вызовы сохраняют собственные входы и локальные переменные CODE. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__004_recursive_own_data.lm3).
- [005_independent_activations.lm3](../docs/spec/examples/data_frames/005_independent_activations.lm3) — Раздельные внешние активации сохраняют собственные значения. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__005_independent_activations.lm3).
- [006_inactive_intermediate.lm3](../docs/spec/examples/data_frames/006_inactive_intermediate.lm3) — Поиск внешнего места проходит мимо неактивного промежуточного DATA. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__006_inactive_intermediate.lm3).
- [007_code_local_isolation.lm3](../docs/spec/examples/data_frames/007_code_local_isolation.lm3) — Явная передача локального значения и объекта; ожидаемый отказ при неявном захвате локала CODE. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__007_code_local_isolation.lm3).
- [008_raw_graph_modifiers.lm3](../docs/spec/examples/data_frames/008_raw_graph_modifiers.lm3) — Различие между исходным графом, модификатором и значением активного кадра. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__008_raw_graph_modifiers.lm3).
- [009_primitive_graph_records.lm3](../docs/spec/examples/data_frames/009_primitive_graph_records.lm3) — Примитивные записи значений в арене графа. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__009_primitive_graph_records.lm3).
- [010_root_without_data.lm3](../docs/spec/examples/data_frames/010_root_without_data.lm3) — Выполнение корня R0 с локальными переменными CODE и без DATA. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__010_root_without_data.lm3).
- [011_repeated_argument_binding.lm3](../docs/spec/examples/data_frames/011_repeated_argument_binding.lm3) — Подстановка аргументов в отдельные кадры и ожидаемый отказ при нарушении типа. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__011_repeated_argument_binding.lm3).
- [012_code_local_and_raw_record.lm3](../docs/spec/examples/data_frames/012_code_local_and_raw_record.lm3) — Явный путь читает исходную запись CODE независимо от локального значения кадра. [Копия](../docs/spec/examples/data_frames/doc_examples/src/data_frames__012_code_local_and_raw_record.lm3).

<a id="dynamic-binding"></a>
<a id="лексическое-и-динамическое-связывание"></a>
## Lexical binding и dynamic binding

Откуда берётся значение, если аргумент пропущен? **Lexical binding** находит имя по месту объявления метода. **Dynamic binding** использует окружение вызывающего; в LMX такой дополнительный поиск разрешает модификатор `context`. В объявлении всегда указан тип. Сравните `context: x :int`, `context: x :T` после `T :lmx` и `context: x :type(sample)`.

[Описание и ожидаемые результаты](../docs/spec/examples/dynamic_binding/README.md).

- [001_typed_own.lm3](../docs/spec/examples/dynamic_binding/001_typed_own.lm3) — Типизированный `context`-вход получает значение, сохраняя собственное место. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__001_typed_own.lm3).
- [002_computed_formal.lm3](../docs/spec/examples/dynamic_binding/002_computed_formal.lm3) — Тип входа `x` задаёт `T`. Значение передают явно или получают из контекста. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__002_computed_formal.lm3).
- [003_computed_local.lm3](../docs/spec/examples/dynamic_binding/003_computed_local.lm3) — Объявление `context: x :type(sample)` в CODE создаёт локальную переменную. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__003_computed_local.lm3).
- [004_external_place.lm3](../docs/spec/examples/dynamic_binding/004_external_place.lm3) — Прямая динамическая запись в место вызывающего при `context` у принимающего и исходного объявлений. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__004_external_place.lm3).
- [005_lexical_and_default.lm3](../docs/spec/examples/dynamic_binding/005_lexical_and_default.lm3) — Лексическое связывание, собственное начальное значение и приоритет явного аргумента. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__005_lexical_and_default.lm3).
- [006_unmarked_missing.lm3](../docs/spec/examples/dynamic_binding/006_unmarked_missing.lm3) — Ожидается ошибка: локальная переменная вызывающего не заполняет обычный вход без `context`. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__006_unmarked_missing.lm3).
- [007_source_write_permission.lm3](../docs/spec/examples/dynamic_binding/007_source_write_permission.lm3) — Чтение обычного источника разрешено; попытка прямой динамической записи в него должна отказать. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__007_source_write_permission.lm3).
- [008_frame_value_binding.lm3](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3) — Пропущенный вход может получить значение из активного лексического кадра. Явная передача заполняет своё место. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__008_frame_value_binding.lm3).
- [009_uninit_graph_write_rejected.lm3](../docs/spec/examples/dynamic_binding/009_uninit_graph_write_rejected.lm3) — Ожидается ошибка: присваивание в кадре не создаёт значение в неинициализированной записи исходного графа. [Копия](../docs/spec/examples/dynamic_binding/doc_examples/src/dynamic_binding__009_uninit_graph_write_rejected.lm3).

<a id="assignment-forms"></a>
## Присваивание и изменение мест

При присваивании важно различать место записи и значение. Начните с одной переменной, затем проследите, что будет при обмене значений и при копировании между перекрывающимися участками массива.

[Описание и ожидаемые результаты](../docs/spec/examples/assignment_forms/README.md).

- [001_scalar_place.lm3](../docs/spec/examples/assignment_forms/001_scalar_place.lm3) — Скалярное `:=` меняет существующую переменную. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__001_scalar_place.lm3).
- [002_reference_rebinding.lm3](../docs/spec/examples/assignment_forms/002_reference_rebinding.lm3) — Присваивание меняет адрес, хранимый в переменной-ссылке. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__002_reference_rebinding.lm3).
- [003_element_assignment_identity.lm3](../docs/spec/examples/assignment_forms/003_element_assignment_identity.lm3) — Поэлементная запись сохраняет массив назначения и действующие ссылки на него. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__003_element_assignment_identity.lm3).
- [004_place_rotation.lm3](../docs/spec/examples/assignment_forms/004_place_rotation.lm3) — Перестановка трёх переменных с чтением источников до записи. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__004_place_rotation.lm3).
- [005_scalar_fill.lm3](../docs/spec/examples/assignment_forms/005_scalar_fill.lm3) — Транслирование одноэлементного массива `[7]` на срез через `.:`. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__005_scalar_fill.lm3).
- [006_compound_updates.lm3](../docs/spec/examples/assignment_forms/006_compound_updates.lm3) — `+=` обновляет скаляр и элементы массива. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__006_compound_updates.lm3).
- [007_overlap_shift.lm3](../docs/spec/examples/assignment_forms/007_overlap_shift.lm3) — Сдвиг значений вправо при перекрытии источника и назначения. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__007_overlap_shift.lm3).
- [008_reverse_places.lm3](../docs/spec/examples/assignment_forms/008_reverse_places.lm3) — Запись в места в обратном порядке после сохранения значений источника. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__008_reverse_places.lm3).
- [009_returned_array.lm3](../docs/spec/examples/assignment_forms/009_returned_array.lm3) — Присваивание элементов массива, возвращённого вызовом. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__009_returned_array.lm3).
- [010_sibling_groups.lm3](../docs/spec/examples/assignment_forms/010_sibling_groups.lm3) — Три соседние группы передаются как три структурных значения. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__010_sibling_groups.lm3).
- [011_conditional_rhs.lm3](../docs/spec/examples/assignment_forms/011_conditional_rhs.lm3) — Правая часть выбирает массив или скаляр для заполнения. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__011_conditional_rhs.lm3).
- [012_fused_assignment.lm3](../docs/spec/examples/assignment_forms/012_fused_assignment.lm3) — Присваивание нового результата объединённого поэлементного вычисления. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__012_fused_assignment.lm3).
- [013_comparison_is_not_assignment.lm3](../docs/spec/examples/assignment_forms/013_comparison_is_not_assignment.lm3) — `=` сравнивает значения, `:=` записывает новое значение. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__013_comparison_is_not_assignment.lm3).
- [017_nested_places.lm3](../docs/spec/examples/assignment_forms/017_nested_places.lm3) — Запись ссылочных элементов и отдельная перепривязка указателя. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__017_nested_places.lm3).
- [018_dynamic_depth.lm3](../docs/spec/examples/assignment_forms/018_dynamic_depth.lm3) — Вычисляемая глубина обхода и скалярный множитель. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__018_dynamic_depth.lm3).
- [021_flat_row_places.lm3](../docs/spec/examples/assignment_forms/021_flat_row_places.lm3) — Строки плоской матрицы служат областями назначения. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__021_flat_row_places.lm3).
- [022_flat_fused_places.lm3](../docs/spec/examples/assignment_forms/022_flat_fused_places.lm3) — Новый поэлементный результат записывается в плоскую матрицу. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__022_flat_fused_places.lm3).

### Ожидаемые ошибки

- [014_shape_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/014_shape_mismatch.lm3) — Несовместимые формы: массив из одного элемента не становится скаляром. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__014_shape_mismatch.lm3).
- [015_admission_before_writes.lm3](../docs/spec/examples/assignment_forms/negative/015_admission_before_writes.lm3) — Недопустимый второй элемент должен остановить присваивание до первой записи. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__015_admission_before_writes.lm3).
- [016_fuse_contraction.lm3](../docs/spec/examples/assignment_forms/negative/016_fuse_contraction.lm3) — Объединение проходов не превращает матричную свёртку в поэлементное умножение. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__016_fuse_contraction.lm3).
- [019_frame_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/019_frame_mismatch.lm3) — Внешние размеры входов различаются при depth=1. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__019_depth_mismatch.lm3).
- [020_excess_depth.lm3](../docs/spec/examples/assignment_forms/negative/020_excess_depth.lm3) — Глубина обхода превышает ранг входного массива. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__020_excess_depth.lm3).
- [023_broadcast_mismatch.lm3](../docs/spec/examples/assignment_forms/negative/023_broadcast_mismatch.lm3) — Форма правой части несовместима с формой среза назначения. [Копия](../docs/spec/examples/assignment_forms/doc_examples/src/assignment_forms__023_scalar_to_row.lm3).

<a id="array-storage"></a>
## Массивы: хранение, форма и инициализация

Массив можно представить как ряд элементов в памяти. Форма задаёт, как по координатам найти элемент в этом ряду. Сравните объявления одного и того же типа с разными размерами.

[Описание и ожидаемые результаты](../docs/spec/examples/array_storage/README.md).

- [001_flat_and_coordinates.lm3](../docs/spec/examples/array_storage/001_flat_and_coordinates.lm3) — Линейный индекс и координаты читают элементы одного массива. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__001_flat_and_coordinates.lm3).
- [002_same_place.lm3](../docs/spec/examples/array_storage/002_same_place.lm3) — Запись через линейный индекс видна через координаты того же элемента. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__002_same_place.lm3).
- [003_inline_whole_value.lm3](../docs/spec/examples/array_storage/003_inline_whole_value.lm3) — Массив как один целый элемент и присутствующий пустой массив. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__003_inline_whole_value.lm3).
- [004_ordinary_structure_paths.lm3](../docs/spec/examples/array_storage/004_ordinary_structure_paths.lm3) — Именованные пути Structure и доступ к хранилищу ссылок. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__004_ordinary_structure_paths.lm3).
- [005_axis_depth.lm3](../docs/spec/examples/array_storage/005_axis_depth.lm3) — Обход логических осей сохраняет форму плоско хранимого массива. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__005_axis_depth.lm3).
- [006_rectangular_initializers.lm3](../docs/spec/examples/array_storage/006_rectangular_initializers.lm3) — Разные записи прямоугольных инициализаторов дают одинаковые плоские данные. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__006_rectangular_initializers.lm3).
- [009_data_structure_groups.lm3](../docs/spec/examples/array_storage/009_data_structure_groups.lm3) — Обычные группы DATA могут иметь разные длины. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__009_data_structure_groups.lm3).
- [012_flatten_rank1.lm3](../docs/spec/examples/array_storage/012_flatten_rank1.lm3) — Группы инициализатора раскрываются в поток элементов массива ранга 1. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__012_flatten_rank1.lm3).
- [014_flat_lines_width3.lm3](../docs/spec/examples/array_storage/014_flat_lines_width3.lm3) — Двенадцать элементов образуют строки шириной три. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__014_flat_lines_width3.lm3).
- [016_nested_rank3.lm3](../docs/spec/examples/array_storage/016_nested_rank3.lm3) — Полностью вложенный инициализатор массива формы 4×2×2. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__016_nested_rank3.lm3).
- [017_partial_rank3.lm3](../docs/spec/examples/array_storage/017_partial_rank3.lm3) — Частично вложенный инициализатор массива ранга 3. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__017_partial_rank3.lm3).
- [020_mixed_nesting_depth.lm3](../docs/spec/examples/array_storage/020_mixed_nesting_depth.lm3) — Полная и частичная вложенность в разных группах одного инициализатора. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__020_mixed_nesting_depth.lm3).
- [021_declaration_and_array_copy.lm3](../docs/spec/examples/array_storage/021_declaration_and_array_copy.lm3) — Объявление создаёт экземпляр; присваивание копирует элементы в существующее назначение. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__021_declaration_and_array_copy.lm3).
- [022_pointer_assignment_dispatch.lm3](../docs/spec/examples/array_storage/022_pointer_assignment_dispatch.lm3) — Присваивание через указатель различает массив, другой указатель и числовой адрес. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__022_pointer_assignment_dispatch.lm3).
- [023_pointer_target_type_only.lm3](../docs/spec/examples/array_storage/023_pointer_target_type_only.lm3) — Целевой тип указателя описывает Array без создания экземпляра этого массива. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__023_pointer_target_type_only.lm3).

### Ожидаемые ошибки

- [007_unequal_semicolon_rows.lm3](../docs/spec/examples/array_storage/negative/007_unequal_semicolon_rows.lm3) — Строки, разделённые точкой с запятой, имеют разную длину. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__007_unequal_semicolon_rows.lm3).
- [008_unequal_grouped_rows.lm3](../docs/spec/examples/array_storage/negative/008_unequal_grouped_rows.lm3) — Явно сгруппированные строки имеют разную длину. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__008_unequal_grouped_rows.lm3).
- [010_unequal_three_three_four.lm3](../docs/spec/examples/array_storage/negative/010_unequal_three_three_four.lm3) — Строки длиной 3, 3 и 4 не образуют прямоугольный типизированный массив. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__010_unequal_three_three_four.lm3).
- [011_ragged_rank2.lm3](../docs/spec/examples/array_storage/negative/011_ragged_rank2.lm3) — Неровные вложенные группы несовместимы с массивом ранга 2. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__011_ragged_rank2.lm3).
- [013_explicit_wrong_width.lm3](../docs/spec/examples/array_storage/negative/013_explicit_wrong_width.lm3) — Длина группы не совпадает с объявленной шириной оси. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__013_explicit_wrong_width.lm3).
- [015_flat_lines_width5.lm3](../docs/spec/examples/array_storage/negative/015_flat_lines_width5.lm3) — Двенадцать элементов нельзя разбить на строки шириной пять. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__015_flat_lines_width5.lm3).
- [018_partial_wrong_layer.lm3](../docs/spec/examples/array_storage/negative/018_partial_wrong_layer.lm3) — Общая длина подходит, но отдельные группы не соответствуют размерам слоя. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__018_partial_wrong_layer.lm3).
- [019_explicit_groups_override_total.lm3](../docs/spec/examples/array_storage/negative/019_explicit_groups_override_total.lm3) — Явные границы групп должны соответствовать форме независимо от общей длины. [Копия](../docs/spec/examples/array_storage/doc_examples/src/array_storage__019_explicit_groups_override_total.lm3).

<a id="array-expressions"></a>
## Выражения над массивами и матрицами

Операция может получать матрицу целиком, по строкам или по элементам. Определите, какие данные получит метод за один вызов и какой формы будет результат.

[Описание и ожидаемые результаты](../docs/spec/examples/array_expressions/README.md).

- [matrix_and_elementwise.lm3](../docs/spec/examples/array_expressions/matrix_and_elementwise.lm3) — Матричное произведение и поэлементное вычисление с согласованными входами. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__001_matrix_and_elementwise.lm3).
- [fused_update.lm3](../docs/spec/examples/array_expressions/fused_update.lm3) — Новый результат поэлементного прохода, последующее присваивание и ленивый выбор ветви. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__002_fused_update.lm3).
- [place_rotation.lm3](../docs/spec/examples/array_expressions/place_rotation.lm3) — Сохранение значений перед перестановкой существующих переменных. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__003_place_rotation.lm3).
- [flat_depth.lm3](../docs/spec/examples/array_expressions/flat_depth.lm3) — Обработка целой матрицы, строк или отдельных скалярных элементов. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__004_flat_depth.lm3).
- [inline_array_chains.lm3](../docs/spec/examples/array_expressions/inline_array_chains.lm3) — Встроенные группы массивов в числовых и матричных выражениях. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__005_inline_array_chains.lm3).
- [integer_matrix_power.lm3](../docs/spec/examples/array_expressions/integer_matrix_power.lm3) — Целая степень матрицы, отрицательный показатель и пустая матрица. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__007_integer_matrix_power.lm3).
- [matrix_bridge_models.lm3](../docs/spec/examples/array_expressions/matrix_bridge_models.lm3) — Представления для обратного просмотра, комплексных и разреженных матриц. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__008_matrix_bridge_models.lm3).

### Ожидаемые ошибки

- [inline_singleton_mismatch.lm3](../docs/spec/examples/array_expressions/negative/inline_singleton_mismatch.lm3) — Одноэлементная оболочка `[arr2]` несовместима при сложении с левым массивом длины 2. [Копия](../docs/spec/examples/array_expressions/doc_examples/src/array_expressions__006_inline_singleton_mismatch.lm3).

<a id="sequence-traversal"></a>
## Обход последовательностей и управление циклом

- [map_many.lm3](../docs/spec/examples/sequences/map_many.lm3) — расчёт стоимости по трём спискам. Метод `Order\totals()` возвращает записи `19` и `56`. Третьей позиции нет, потому что в списке количеств только два элемента. [Как работает `mapMany`](operators/seq.ru.md#map-many).
- [finish_restart.lm3](../docs/spec/examples/control/finish_restart.lm3) — четыре перехода в одном цикле. Метод `FinishRestart\run()` возвращает `1`, если условие проверено дважды, тело началось трижды, а блок `retryable` — четыре раза. Вложенное действие `finally` записывает `1`, внешнее — `2`. Ожидаемый порядок — `1121212`. [Правила переходов](LMX_semantics.ru.md#branches).

<a id="expression-slices"></a>
## Условные выражения и срезы

Условие выбирает одну ветвь выражения. Срез выбирает часть массива. Когда условие входит в границу среза, сначала найдите пару `?` и `:`, затем читайте остальные границы.

[Описание и ожидаемые результаты](../docs/spec/examples/expression_slices/README.md).

- [001_author_slices.lm3](../docs/spec/examples/expression_slices/001_author_slices.lm3) — Срезы с шагом, обратным направлением и разными границами. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__001_author_slices.lm3).
- [002_slice_omission.lm3](../docs/spec/examples/expression_slices/002_slice_omission.lm3) — Пропущенные границы среза и пустой результат. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__002_slice_omission.lm3).
- [003_lazy_conditional.lm3](../docs/spec/examples/expression_slices/003_lazy_conditional.lm3) — Не выбранная условием ветвь с отказом не вызывается. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__003_lazy_conditional.lm3).
- [004_conditional_receiver.lm3](../docs/spec/examples/expression_slices/004_conditional_receiver.lm3) — Та же ленивость при явном вызове метода `?:`. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__004_conditional_receiver.lm3).
- [005_overlap_reverse.lm3](../docs/spec/examples/expression_slices/005_overlap_reverse.lm3) — Разворот массива при перекрытии источника и назначения. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__005_overlap_reverse.lm3).
- [006_group_rotation.lm3](../docs/spec/examples/expression_slices/006_group_rotation.lm3) — Циклическая перестановка трёх переменных. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__006_group_rotation.lm3).
- [007_pointer_neighbor.lm3](../docs/spec/examples/expression_slices/007_pointer_neighbor.lm3) — Чтение соседнего элемента через смещение указателя в L2. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__007_pointer_neighbor.lm3).
- [008_nested_conditional.lm3](../docs/spec/examples/expression_slices/008_nested_conditional.lm3) — Вложенный выбор между тремя значениями. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__008_nested_conditional.lm3).
- [009_conditional_bound.lm3](../docs/spec/examples/expression_slices/009_conditional_bound.lm3) — Условное выражение задаёт границу среза. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__009_conditional_bound.lm3).
- [010_slice_zero_step.lm3](../docs/spec/examples/expression_slices/010_slice_zero_step.lm3) — Ожидается отказ `SequenceStep`: шаг среза равен нулю. [Копия](../docs/spec/examples/expression_slices/doc_examples/src/expression_slices__010_slice_zero_step.lm3).

<a id="lmx-expression-revision"></a>
## Границы групп и формы операторов

Как определить, какие поля составят один аргумент? Сравните явно записанную группу со ссылкой на неё, а затем с вызовом, который возвращает эту ссылку. [Зарегистрированные формы](LMX_semantics.ru.md#operand-receiver) задают одну сторону для унарного применения и две для двустороннего. Унарные формы примыкают, двусторонние отделяются пробелами.

[Описание и ожидаемые результаты](../docs/spec/examples/lmx_expression_revision/README.md).

- [001_static_expansion.lm3](../docs/spec/examples/lmx_expression_revision/001_static_expansion.lm3) — Именованная группа данных сохраняет границу правого операнда умножения.
- [002_computed_expansion.lm3](../docs/spec/examples/lmx_expression_revision/002_computed_expansion.lm3) — Группа, возвращённая вызовом, сохраняет границу; производитель вызывается один раз.
- [003_operator_sides.lm3](../docs/spec/examples/lmx_expression_revision/003_operator_sides.lm3) — Применение оператора в инфиксной, префиксной и суффиксной форме.

<a id="operator-depth"></a>
## Глубина поэлементного обхода

Глубина `depth` задаёт, сколько внешних осей массива перебрать. Сопоставьте именованный аргумент метода с модификатором у знака операции. При наличии модификатора `depth := n` передаётся последним.

[Описание и ожидаемые результаты](../docs/spec/examples/operator_depth/README.md).

- [001_nested_values.lm3](../docs/spec/examples/operator_depth/001_nested_values.lm3) — Максимальная глубина обхода матрицы со скалярным правым аргументом. [Копия](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__001_nested_values.lm3).
- [002_assignment_levels.lm3](../docs/spec/examples/operator_depth/002_assignment_levels.lm3) — Групповая перестановка и последующее изменение одной переменной. [Копия](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__002_assignment_levels.lm3).
- [003_custom_dynamic_depth.lm3](../docs/spec/examples/operator_depth/003_custom_dynamic_depth.lm3) — При инфиксном и префиксном применении глубина вычисляется один раз. [Копия](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__003_custom_dynamic_depth.lm3).
- [004_receiver_depth.lm3](../docs/spec/examples/operator_depth/004_receiver_depth.lm3) — Явный вызов `+` получает именованный аргумент depth. [Копия](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__004_receiver_depth.lm3).
- [005_lazy_depth.lm3](../docs/spec/examples/operator_depth/005_lazy_depth.lm3) — Невостребованная ветвь не вычисляет выражение глубины. [Копия](../docs/spec/examples/operator_depth/doc_examples/src/operator_depth__005_lazy_depth.lm3).

<a id="catch"></a>
## Обработка отказов

- [catch_shared_handlers.lmx](../docs/spec/examples/catch_shared_handlers.lmx) — Общая шапка обработчиков `catch`, вызовы вложенных методов и доставка разных отказов.

`CatchExamples\ordinary()` возвращает 18. Вызов `Double(4)` меняет собственный вход и возвращает 12. Затем `Read()` получает 3 из активного кадра `Chain(3)`. Локальная переменная `saved` в `Chain` по-прежнему равна 3.

<a id="external-operators"></a>
## Операторы с внешними библиотеками

- [План производства через GNU GLPK](../docs/spec/examples/external_gpl_operators/README.md#план-производства-через-gnu-glpk) — оператор получает матрицу ограничений, запасы, типы переменных и лимит времени в одной группе аргумента.
- [Минимальный разрез сети через igraph](../docs/spec/examples/external_gpl_operators/README.md#минимальный-разрез-сети-через-igraph) — оператор принимает вершины по имени или номеру и пропускные способности рёбер.
- [Пример на Python](../docs/spec/examples/external_gpl_operators/run.py) связывает обе задачи с функциями GLPK и igraph. [Как подключены операции](../docs/spec/examples/external_gpl_operators/README.md#как-подключены-операции).
