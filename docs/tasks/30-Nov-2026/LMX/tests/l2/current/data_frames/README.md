# Текущие DATA-frame примеры для проверки

Это точные копии канонических docs/spec/examples/data_frames. Они не являются переписанными goldens или свидетельством запуска. Все роли, обычные вызовы, нормативные значения и отрицательные наблюдения перечислены в expectations.pending.json.

DATA fragments вызываются после обычного R0/setup; 010 — настоящий R0 CODE с DATA=0, 009 — чистый граф без искусственного entrypoint. Проверка копий: python docs/spec/examples/data_frames/register.py --check.
