import {resultUrl} from './site-search-core.mjs?v=46';

const mounted = new WeakMap();
let nextId = 0;
export function shownResultLimit(value) {
  const text = String(value ?? '');
  const number = /^[1-9]\d*$/.test(text) ? Number(text) : NaN;
  return Number.isSafeInteger(number) && number >= 50 && number % 50 === 0 ? number : 50;
}
export function searchPageUrl(query, {htmlDir = new URL('./', import.meta.url), language = 'en'} = {}) {
  const url = new URL('read.html', htmlDir);
  url.searchParams.set('doc', 'search');
  url.searchParams.set('q', String(query ?? '').trim());
  url.searchParams.set('lang', language === 'ru' ? 'ru' : 'en');
  return url;
}

export function mountSiteSearch({container, query, language = 'en', htmlDir = new URL('./', import.meta.url), initialLimit = 50, onLimitChange = () => {}, workerFactory = url => new Worker(url, {type: 'module'})}) {
  mounted.get(container)?.cancel();
  const ru = language === 'ru', t = (en, russian) => ru ? russian : en;
  query = String(query ?? '').trim();
  const element = (tag, className, text) => {
    const node = document.createElement(tag); node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  };
  const root = element('section', 'site-search');
  const heading = element('h1', 'line-content', t('Search the entire site', 'Поиск по всему сайту'));
  const request = element('p', 'site-search-query line-content', query ? t('Query: ', 'Запрос: ') + query : '');
  const scope = element('p', 'site-search-scope line-content'); scope.dataset.siteSearchScope = '';
  const status = element('p', 'site-search-status line-content'); status.dataset.siteSearchStatus = '';
  status.setAttribute('role', 'status'); status.setAttribute('aria-live', 'polite');
  const cancel = element('button', 'site-search-cancel', t('Cancel', 'Остановить'));
  cancel.type = 'button'; cancel.dataset.siteSearchCancel = '';
  const results = element('ol', 'site-search-results'); results.dataset.siteSearchResults = '';
  const more = element('button', 'site-search-more'); more.type = 'button'; more.hidden = true; more.dataset.siteSearchMore = '';
  root.append(heading, request, scope, status, cancel, results, more); container.replaceChildren(root);
  container.dataset.rawSource = 'false'; container.setAttribute('aria-busy', 'false');
  let worker, done = false, shown = 0, limit = shownResultLimit(initialLimit), finish;
  const found = [], id = ++nextId;
  const finished = new Promise(resolve => { finish = resolve; });
  const complete = state => {
    if (done) return;
    done = true; cancel.hidden = true; worker?.terminate();
    window.removeEventListener('pagehide', controller.cancel);
    finish({state, results: found.length});
  };
  const controller = {finished, cancel() {
    if (done) return;
    worker?.postMessage({type: 'cancel', id});
    status.dataset.state = 'cancelled';
    status.textContent = t('Search cancelled. Results already found are shown below.', 'Поиск остановлен. Уже найденные результаты сохранены ниже.');
    complete('cancelled');
  }};
  mounted.set(container, controller);
  function showMore() {
    const fragment = document.createDocumentFragment();
    while (shown < found.length && shown < limit) {
      const result = found[shown++];
      const item = element('li', 'site-search-result');
      const link = element('a', 'site-search-link line-content', result.title || result.path);
      link.href = resultUrl(result, query, {htmlDir, language}).href;
      const meta = element('p', 'site-search-meta line-content', result.path + (result.language ? ' · ' + result.language.toUpperCase() : '')
        + t(' · matches: ', ' · совпадения: ') + result.matches + (result.line ? t(' · line ', ' · строка ') + result.line : ''));
      const snippet = element('p', 'site-search-snippet line-content');
      const mark = element('mark', '', result.match);
      snippet.append(result.before, mark, result.after); item.append(link, meta, snippet); fragment.append(item);
    }
    results.append(fragment);
    more.hidden = shown === found.length;
    more.textContent = t('Show next 50', 'Показать следующие 50') + ' (' + shown + '/' + found.length + ')';
  }
  more.addEventListener('click', () => { limit += 50; showMore(); onLimitChange(limit); });
  cancel.addEventListener('click', controller.cancel);
  window.addEventListener('pagehide', controller.cancel, {once: true});
  if (!query) {
    status.dataset.state = 'empty';
    status.textContent = t('Enter text in the search field, then press all. This searches document and source contents.', 'Введите текст в строке поиска и нажмите all. Поиск проверяет содержимое документов и исходников.');
    complete('empty'); return controller;
  }
  status.dataset.state = 'loading';
  status.textContent = t('Preparing search…', 'Подготовка поиска…');
  try {
    worker = workerFactory(new URL('site-search-worker.mjs?v=46', htmlDir));
    worker.onmessage = event => {
      const message = event.data;
      if (done || message.id !== id) return;
      if (message.type === 'manifest') {
        const coverage = message.coverage;
        scope.textContent = t('Documents, examples and source files · ', 'Документы, примеры и исходники · ') + coverage.documents
          + t(' files · RU/EN', ' файлов · RU/EN');
      } else if (message.type === 'result') { found.push(message.result); showMore(); }
      else if (message.type === 'progress') {
        status.dataset.state = 'searching';
        const percent = message.total ? Math.round(100 * message.processed / message.total) : 100;
        status.textContent = t('Searching: ', 'Поиск: ') + percent + '%'
          + t(' · files found: ', ' · найдено файлов: ') + found.length;
      } else if (message.type === 'complete') {
        status.dataset.state = found.length ? 'complete' : 'none';
        status.textContent = found.length ? t('Search complete. Matching files: ', 'Поиск завершён. Файлов с совпадениями: ') + found.length
          : t('No matches in the site documents and source files.', 'Совпадений в документах и исходниках сайта не найдено.');
        complete('complete');
      } else if (message.type === 'error') fail(message.message);
    };
    worker.onerror = event => { event.preventDefault?.(); fail(event.message || 'Worker failed'); };
    worker.postMessage({type: 'search', id, query, manifestURL: new URL('search-index/manifest.json', htmlDir).href});
  } catch (error) { fail(error.message); }
  function fail(message) {
    if (done) return;
    status.dataset.state = 'error';
    status.textContent = t('Search could not finish. Reload this page to retry. ', 'Поиск не удалось завершить. Перезагрузите страницу для повторной попытки. ') + message;
    complete('error');
  }
  return controller;
}
