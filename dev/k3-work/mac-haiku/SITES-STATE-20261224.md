# Состояние сайтов и зеркал (mac-haiku, 24 декабря 2026)

- Bitbucket: репозитории lmx и mtkravchenko.bitbucket.io удаляет пользователь в интерфейсе (его выбор «Удалите сами»). В интерфейсе кнопки удаления нет, рабочее пространство в режиме только для чтения (больше 1 GB). Я не удалял и не создавал. После удаления: публичные пустые репозитории и обычный push содержимого из bb/lmx (6b363f79d) и bb/mtkravchenko.bitbucket.io (a553218e), без force, по подтверждению пользователя.
- Сайт Bitbucket Pages (https://mtkravchenko.bitbucket.io/lmx/): открывается, код 200, старая версия (нет якоря agent-api).
- Копия GitLab по bb7bdfc9e: не запущена. Жду подтверждения мак-опуса по tools/sync_lmx_mirrors.sh (коммит 6d7aa0060 в main).
- Справка Commander на Mac: exit 0, «Commander help OK», лог build/mac-haiku/commander-help-run.log. Два 500 на /help/view ожидаемы: commander_help.py строки 158 и 160.
- Дальше: после копии ждать деплой GitHub Pages и GitLab Pages по bb7bdfc9e, проверять по списку опуса (страницы на обоих языках, поиск «agent-api» или «TEXT_API», операторы, ссылки и якоря, картинки, подсветка js-парсера, новые страницы commander и TEXT_API.md).
- Не сделано: проба чисел, строки копирования и слияния, колонка по 201, книжное сравнение.
