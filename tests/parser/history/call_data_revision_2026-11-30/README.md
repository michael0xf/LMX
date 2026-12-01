# Исторические P0 ожидания со старой оболочкой fn/sub

52 исходника и соответствующие старые ожидания выведены из текущей выборки. Полный исходный expectations.json (715 entries) сохранён побайтно как expectations.full.before.json; выбранные 52 entries находятся в expectations.retired.json. Остальные 663 entries остаются в current без изменения содержания отдельных записей.

Старые authorities включают fn-aware trailers, signature lowering и removed executable receivers. Это не запрет использовать имя fn в обычных данных: отдельный новый raw-name case сохраняет такую проверку без старой исполняемой семантики. Современные P0 counterpart inputs находятся в current/call_data_revision и остаются pending до настоящего запуска. Ни один исторический golden не перегенерирован.
