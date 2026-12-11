# План сжатия истории GitHub LMX (developer review)

**Статус:** черновик для согласования разработчиками. **Историю пока не переписывать.**  
**Репозиторий:** [github.com/michael0xf/LMX](https://github.com/michael0xf/LMX)  
**Дата плана:** 2026-12-11 (America/Montevideo)  
**Аудитория:** текущие разработчики LMX — нужно явное «да» до любых `filter-repo` / orphan / force-push на GitHub `main`.

---

## 1. Цель / Goal

Сократить размер GitHub-репозитория LMX с **~1.23 GB** (API `size` ≈ 1 257 166 KB) до **≤ 1 GB**, в идеале примерно **вдвое (~0.6 GB)**.

Рабочее дерево на HEAD остаётся нужным; экономия — за счёт **отрезания старой истории** и **удаления прошлых версий крупных бинарников** из object store, с сохранением **текущих** blob’ов на HEAD.

---

## 2. Утверждённая политика (намерение владельца)

| Пункт | Решение |
| --- | --- |
| Cutoff истории | Удалить **всю** git-историю **до 2026-12-01** |
| Часовой пояс cutoff | **America/Montevideo** (`UTC−3`): полночь **2026-12-01 00:00:00 −03:00**. Эквивалент UTC: **2026-12-01 03:00:00Z**. (Альтернатива «UTC midnight» = 2026-12-01 00:00Z — **не** предлагается по умолчанию: сдвинет границу на 3 часа раньше по локальному времени.) |
| Бинарная история | **Не нужна.** На HEAD оставляем актуальные blob’ы (search-index `*.json.gz`, core_catalog `*.gz` / крупные индексы, media). Предыдущие версии тех же путей из истории **вычищаются**. |
| Исполнение | **Только после** письменного/явного approve разработчиков по этому плану. Этот документ — **не** разрешение на rewrite. |

Ориентир по локальному клону на момент плана (America/Montevideo):

- GitHub API `size`: **~1.23 GB**
- Локальный `size-pack`: **~1.10 GiB**; `.git` ≈ **1.2G**
- Коммитов на `main`: **~6246** всего; **~4220** до cutoff; **~2026** с 2026-12-01 00:00 −03:00
- Крупные «жирные» пути на HEAD (нужны сейчас): `html/search-index/` (~90M), `docs/core_catalog/` (~454M дерево; в т.ч. `bindings/index.json.gz` ~23M), прочие gz/png/pdf/media; в истории также встречались разовые архивы (например sqlite catalog ~82M, third_party tar.gz ~74M), которых на текущем HEAD может уже не быть — их blob’ы всё ещё раздувают pack, пока жива старая история

---

## 3. Ожидаемый эффект

| Ожидание | Комментарий |
| --- | --- |
| GitHub `size` → ≤1 GB, ideally ~0.6 GB | Реалистично при отрезании ~2/3 коммитов **и** дедупликации/удалении старых версий крупных бинарников. Точная цифра — только после dry-run + `git count-objects -vH` / повторного API `size` (GitHub обновляет size с задержкой). |
| Clone / fetch быстрее | Меньше pack, меньше unreachable history. |
| Blame / bisect до Dec 2026 | Станут недоступны для отрезанного периода (см. риски). |
| Содержимое HEAD | **Не** меняется намеренно: дерево `main` после rewrite должно совпасть с текущим HEAD tree (кроме служебного «root»/graft commit при orphan-варианте). |

Нижняя граница размера ≈ сумма уникальных blob’ов текущего дерева (сейчас working tree без `.git` порядка **~1.5 GiB** несжато; в pack сжатие сильнее). Цель **~0.6 GB** pack/API — ориентир; если после cutoff pack всё ещё ≫1 GB, нужен **доп. проход** по историческим версиям тех же крупных путей (filter-repo path/blob rewrite), а не только date cutoff.

---

## 4. Предлагаемые шаги (после approve)

Порядок важен. **Ничего из §4 не выполнять**, пока чеклист §6 не закрыт.

### 4.1. Backup / зеркало «как было»

1. Заморозить окно работ (объявить freeze на push в `main` / зеркала).
2. Создать **backup tag** на текущем GitHub `main`, например:  
   `pre-history-rewrite-2026-12` → SHA текущего `main` (зафиксировать в чате/тикете).
3. Сделать **bare mirror** локально (и желательно на отдельный диск/хост):  
   `git clone --mirror https://github.com/michael0xf/LMX.git LMX-backup-YYYYMMDD.git`  
   Хранить до проверки, что новый `main` и зеркала живы.
4. При наличии: отметить тот же SHA на Bitbucket/GitLab зеркалах *до* remirror (для отката ссылок).

### 4.2. Выбор метода rewrite (два варианта)

**Вариант A — `git filter-repo` (предпочтительнее для «оставить историю с Dec 1»):**

- Отрезать коммиты до cutoff (America/Montevideo midnight).
- Дополнительно: strip/replace-text / path callbacks, чтобы **исторические** копии крупных бинарных путей не тащили старые blob’ы, если date-cutoff недостаточен для цели ≤1 GB / ~0.6 GB.
- Сохранить линейную/ветвящуюся историю **после** cutoff (удобнее blame с 2026-12).

**Вариант B — orphan / single-root (максимальное сжатие, как уже на Bitbucket mirror sync):**

- Новый корневой коммит с **текущим** tree HEAD.
- Все SHA меняются; история до/после cutoff как цепочка **не** сохраняется (или сохраняется только искусственно поверх orphan — обычно не нужно).
- Плюс: проще гарантировать минимум object store. Минус: сильнее ломает ссылки на старые SHA, PR, bisect.

**Рекомендация плана:** сначала dry-run **A** с замером `size-pack`; если >1 GB — усилить A (binary history strip) или перейти к **B**. Исполнитель фиксирует выбранный вариант в коротком follow-up перед force-push.

### 4.3. Dry-run и критерии приёмки

1. Копия репо → rewrite → `git count-objects -vH`, сравнение tree SHA с исходным HEAD^{tree}.
2. Smoke: сборка/документация по принятому LMX чеклисту (минимум: наличие `html/search-index`, ключевых `docs/core_catalog` gz, `tools/sync_lmx_mirrors.sh`).
3. Цель: GitHub API size ≤1 GB (идеально ~0.6); HEAD tree идентичен; backup mirror цел.

### 4.4. Force-push на GitHub

1. `git push --force-with-lease origin main` (и другие нужные refs, если остаются после rewrite — согласовать список: только `main` vs tags).
2. **Не** удалять backup tag / mirror, пока не подтверждён успех.
3. Закрыть/пересоздать устаревшие PR (см. риски).

### 4.5. Remirror Bitbucket / GitLab

1. Прогнать `/Users/mtk0xf/nyahska_planet/git/LMX/tools/sync_lmx_mirrors.sh` (или актуальный принятый sync):
   - **Bitbucket** (`bb/lmx`, pages): уже orphan + force-push — привести к новому HEAD tree.
   - **GitLab** (`gitlab/lmx`): сейчас incremental; после GitHub rewrite нужна **полная пересинхронизация** (force/orphan или recreate), иначе зеркало останется на старых SHA/истории.
2. Проверить Pages / GitLab Pages после sync.

### 4.6. Обновление клонов у разработчиков

После force-push **нельзя** просто `git pull`:

```text
git fetch origin
git checkout main
git reset --hard origin/main
# либо свежий clone
```

Локальные ветки от старых SHA — перебазировать на новый `main` или бросить. CI caches / actions checkout на старых SHA — инвалидировать.

---

## 5. Риски

| Риск | Влияние | Митигация |
| --- | --- | --- |
| **Переписывание всех SHA** после cutoff (и всех — при orphan) | Битые ссылки в тикетах, chat, witness-записях, внешних доках | Backup tag + mirror; таблица «старый SHA → новый» только если нужен точечный маппинг; обновить критичные пины |
| **Открытые PR** | Diff/CI на старых base/head; минимум 1 draft PR известен | Закрыть или пересоздать после rewrite; не merge’ить «старые» PR |
| **CI / GitHub Actions / Pages** | Workflows на старых SHA; деплои могут флапать на force-push | Дождаться зелёного post-push run; при необходимости re-run |
| **`git blame` / bisect** | История до 2026-12-01 недоступна в основном репо | Backup mirror для археологии; политика «binary history not needed» принята сознательно |
| **Неполный remirror** | GitLab/BB расходятся с GitHub | Обязательный шаг 4.5; чеклист SHA на трёх хостах |
| **Цель ~0.6 GB не достигнута одним date-cutoff** | Pack всё ещё большой из‑за повторных версий gz/каталогов *после* Dec 1 | Доп. binary-strip в filter-repo или orphan B |
| **Ошибка оператора без backup** | Потеря удобного отката | Hard gate: нет mirror → нет force-push |

---

## 6. Чеклист согласования (approve)

Отметить **до** исполнения:

- [ ] Согласен cutoff: **2026-12-01 00:00:00 America/Montevideo** (не UTC midnight)
- [ ] Согласен: история до cutoff **удаляется** из GitHub `main`
- [ ] Согласен: **бинарная история не нужна**; HEAD blob’ы search-index / core_catalog gz / media **сохраняются**
- [ ] Выбран метод: **A filter-repo** / **B orphan** / «A, затем B если size…»
- [ ] Назначен исполнитель + окно freeze
- [ ] План backup tag + bare mirror понятен и выполним
- [ ] Понятен remirror BB + GitLab и refresh клонов
- [ ] Риски PR / CI / blame приняты
- [ ] Цель: ≤1 GB, ideally ~0.6 GB; при недоборе — доп. binary strip / orphan, без расширения scope в «чистить working tree»
- [ ] **Явное approve** от разработчиков LMX (имена/даты ниже)

**Approve:**

| Кто | Дата (America/Montevideo) | Метод A/B | Подпись/комментарий |
| --- | --- | --- | --- |
| | | | |
| | | | |

---

## 7. Вне scope / Out of scope

- **Исполнение** rewrite, force-push, удаление backup — пока нет approve.
- Перевод GitHub LMX на **Git LFS** (на GitHub сейчас LFS = 0; LFS на Bitbucket — отдельная зеркальная политика).
- Удаление или сжатие **текущих** файлов working tree / смена структуры `docs/core_catalog` или `html/search-index`.
- Смена зеркальной локализации URL (`tools/sync_lmx_mirrors.sh` localize) — не часть history rewrite.
- Миграция wiki, Issues, Discussions; чистка Actions artifacts / Packages.
- Гарантия точного **0.6 GB** без dry-run замера.
- Любые другие репозитории `michael0xf/*` кроме LMX (+ согласованный remirror BB/GitLab копий LMX).

---

## 8. Ссылки / контекст

- Локальный клон: `/Users/mtk0xf/nyahska_planet/git/LMX`
- Sync зеркал: `tools/sync_lmx_mirrors.sh` (BB уже orphan force-push на `main` с 2026-12-11, SHA скрипта на момент плана: см. `main` history)
- Политика коммитов LMX: правки плана/фиксов — обычно прямо в `main` (без feature branch), пока не сказано иное

---

*Конец плана. Следующий шаг после approve — backup + dry-run (§4.1–4.3), затем force-push и remirror (§4.4–4.6).*
