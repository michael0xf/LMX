# Открытые вопросы автору: внутренний адрес в слиянии и функция `copy`

17 декабря 2026. Вопросы поставлены при разборе теста `ownership` (`lmx-dev/kernel-3/tests/ownership.lm2`). Тест ждёт, что слияние перенаправит указатель внутрь хранилища массива, а ядро отказывает; документы этого не решают. Работа над ядром не ждёт ответа: тест записан как известный предсуществующий сбой.

## Вопрос 1. Что делает слияние с адресом внутри хранилища массива

Указатель ведёт не на начало записи, а на элемент хранилища массива: в тесте это `characters` плюс один байт (`ownership.lm2`, строки 312–314). Такой адрес — сырой адрес уровня L2: «An L2 pointer remains a raw address.» (`docs/spec/kernel-implementation.en.md`, строка 345).

Варианты:
1. **Перенести.** Адрес копии — базовый адрес хранилища скопированного массива плюс то же смещение, через ту же карту.
2. **Сохранить исходный адрес.** Копия указывает на хранилище оригинала.
3. **Отказать.** Копирование завершается ошибкой.

## Вопрос 2. Какой контракт у функции `copy` в ядре

Функция `GraphTransfer\source_destination_graph_eternal_roots\copy` (`lmx-dev/kernel-3/kernel/graph_transfer.lm2`, строка 424) делает глубокий перенос через общую карту и исправляет указатели. По документам это контракт слияния: «This graph-copying contract belongs to merge, not copy.» (`docs/spec/CORE.md`, строка 661). Копирование описано иначе: «Copy retains that original target and parent.» (`html/LMX_semantics.en.md`, строка 869).

Варианты:
1. Это слияние. Тогда функцию надо переименовать или описать как слияние.
2. Это копирование. Тогда ожидание теста (перенаправление) не соответствует контракту, и тест надо исправить.

## Что стоит в документах сейчас

- Слияние переписывает ссылки и родительские связи через карту: «ordinary references and parent links are redirected through that map. Mutable copied material has distinct storage.» (`docs/spec/CORE.md`, строка 661); «References and `parent` links are rewritten through the same map» (`docs/spec/LMX_semantics.en.md`, строка 3099).
- Копирование сохраняет исходную цель: «copy retains original target addresses» (`html/LMX_semantics.en.md`, строка 2292); «It does not copy the addresses of the slots themselves and does not clone the addressed `{type value}` records.» (`docs/spec/ARRAY_STORAGE.en.md`, строки 455–456).
- Ни одно предложение не говорит, как слияние переводит адрес внутри хранилища, и не называет отказ для таких адресов.
- Ссылка L3 на элемент массива — это дескриптор и индекс: «An L3 element pointer holds a reference to the array descriptor and an explicit index» (`docs/spec/LMX_semantics.en.md`, строка 97). Сырой адрес к ней не относится.
- Смещения от элемента выражаются через обычный указатель: «Use ordinary pointers for relative address offsets.» (`docs/spec/ARRAY_STORAGE.en.md`, строка 531).

Что делает ядро сейчас: при адресе внутри хранилища поиск владельца не находит его, и перенос возвращает ошибку (`lmx-dev/kernel-3/kernel/graph_transfer.lm2`, строки 359–378, возврат 3; поиск владельца — строки 9–24). Этого поведения нет ни в одном документе.

## Что нужно от автора

Ответ на вопрос 1 (перенос, сохранение исходного адреса или отказ) и на вопрос 2 (слияние или копирование и как назвать функцию). От ответа зависит, исправляется ли ядро или тест.

## Ответ

Закрыт документами 18 декабря 2026 года (фразы нашёл `fable_pc`, Opus их открыл).

- Вопрос 1 — перенести, вариант 1. «Parent links and internal references use that same map» и «It does not retain the original mutable Model» ([слияние](../../html/LMX_semantics.en.md#merge-graph-copy)). Адрес копии — хранилище скопированного массива плюс то же смещение; ядро уже делает так на одном из двух путей (`graph_transfer.lm2`, строка 207), второй путь исправляется. Тест `ownership` верен.
- Вопрос 2 — это глубокая копия по контракту слияния; в заголовке функции это надо написать. Функция языка `copy` остаётся копией адресов слотов.
- Заодно `memory`, случай 16: после отката имя, интернированное после отметки, освобождается, новая запись получает новый адрес; «Identical spellings use one shared string with a stable address» связывает живые строки. Проверка: после отката два интернирования дают один указатель с нужными байтами.
