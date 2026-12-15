# coder: put the archive front page of packet 3 into docs/c99_archive/README.ru.md for the layout of the project
# (Sol and Astra, CODER-DOCS26-20261125-01-ASTRA-ANSWER: fix the relative links; the root README of LMX is kept).
# The author's text is unchanged except: seven links `docs/c99_archive/X` become `X` (they double the path from
# inside that directory), three links `third_party/...` become `../../third_party/...`, and one note of the project is
# inserted before the build command of the standalone delivery.
#   python -I relocate_readme.py REPO
import io
import sys

repo = sys.argv[1]
text = io.open(repo + '/docs/tasks/25-Nov-2026-3/README.ru.md', 'r', encoding='utf-8', newline='').read()
assert '\r' not in text
assert text.count('](docs/c99_archive/') == 7, text.count('](docs/c99_archive/')
assert text.count('](third_party/') == 3, text.count('](third_party/')
text = text.replace('](docs/c99_archive/', '](')
text = text.replace('](third_party/', '](../../third_party/')
block = '```sh\ncmake -S . -B build -DCMAKE_BUILD_TYPE=MinSizeRel -DLMX_ARCHIVE_VERIFY=ON\n'
assert text.count(block) == 1, text.count(block)
note = ('В репозитории LMX корневой CMake-файл пакета не установлен: команда запускается от каталога коллекции,\n'
        '`cmake -S third_party/lmx_c99_compact -B <build-dir> -DCMAKE_BUILD_TYPE=MinSizeRel -DLMX_ARCHIVE_VERIFY=ON`\n'
        '(собственные `project` и `CTest` коллекции поддерживают ее). Ниже приведена команда самостоятельной поставки.\n\n')
text = text.replace(block, note + block)
io.open(repo + '/docs/c99_archive/README.ru.md', 'w', encoding='utf-8', newline='').write(text)
print('written docs/c99_archive/README.ru.md:', len(text.encode('utf-8')), 'bytes;', text.count('\n'), 'lines')
