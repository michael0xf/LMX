#!/usr/bin/env python3
"""Export the shared reading pages as one self-contained HTML document.

Run after build_reading_pages.py --write. The topic bodies remain together;
source attribution is collected in a single appendix after the final topic.
The export uses the repository's Markdown parser, embeds its SVG drawings and
keeps peer-topic links local. No browser, network access or extra Python package
is needed. Node.js is required for the vendored Markdown renderer.
"""
from __future__ import annotations

import argparse
import base64
from collections import Counter
import gzip
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import parse_qs, unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

import build_reading_pages as pages
import reading_links
import reading_routes as routes
from reading_teasers import TEASERS, image_name as teaser_name, display_size as teaser_size


ROOT = Path(__file__).resolve().parents[3]
SITE = 'https://michael0xf.github.io/LMX/'
RENDER_JS = r"""
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {pathToFileURL} from 'node:url';
const root = process.argv[1];
const require = createRequire(import.meta.url);
const MarkdownIt = require(path.join(root, 'html/vendor/markdown-it.min.js'));
const {installDetailsBlocks} = await import(
  pathToFileURL(path.join(root, 'html/markdown-details.mjs')).href);
const parser = new MarkdownIt({html: true, linkify: false, typographer: false});
installDetailsBlocks(parser);
const chunks = JSON.parse(fs.readFileSync(0, 'utf8'));
const result = Object.fromEntries(chunks.map(row => [row.key, parser.render(row.markdown)]));
process.stdout.write(JSON.stringify(result));
"""

CSS = """
html{scroll-behavior:smooth}
body{margin:0;background:#02091d;color:#bcd5e2;font:19px/1.65 system-ui,Arial,sans-serif}
header,main{max-width:1000px;margin:auto;padding:28px}
header{padding-top:50px}
h1{font-size:clamp(29px,4.5vw,43px);line-height:1.18}
h2{font-size:28px;line-height:1.3}h3{font-size:22px}
a{color:#80d9e1;text-decoration-thickness:1.5px;text-underline-offset:3px}
article{padding:28px 0 55px;border-top:3px solid #3b6587;margin-top:45px}
article nav{font-weight:650}
img{display:block;width:auto;max-width:none;height:auto;margin:18px auto}
p:has(>img){max-width:100%;overflow-x:auto;overscroll-behavior-x:contain}
blockquote{background:#0c1d33;border-left:6px solid #75b7c9;margin:24px 0;padding:8px 24px;
  border-radius:0 12px 12px 0}blockquote p{margin:12px 0}
details{background:#10243b;border:1px solid #40627d;border-radius:8px;padding:10px 16px;
  margin:18px 0;font-size:16px;overflow-wrap:anywhere}
summary{cursor:pointer;font-weight:400}
#contents>section{border-top:2px solid #3b5872;padding-top:18px}
code{background:#17304c;color:#e3ce9c;padding:2px 4px;border-radius:4px;font-size:.9em}
pre{background:#10243b;border:1px solid #40627d;border-radius:10px;padding:16px;
  max-width:100%;overflow-x:auto;line-height:1.5;tab-size:4}
pre code{background:transparent;padding:0;border-radius:0;white-space:pre}
li{margin:6px 0}
#sources{border-top:2px solid #3b5872;margin-top:45px;padding-top:24px}
#sources-title{font:inherit;font-weight:400;margin:0 0 24px}
.source-entry{margin:9px 0}.source-list{margin:0;padding:0}
.source-group>summary{font-size:17px}.page-notice{font-size:16px;margin-top:28px}
@media(max-width:600px){body{font-size:18px}header,main{padding:20px}
  blockquote{padding:8px 14px}details{padding:10px}}
@media print{details>summary{font-weight:400}details>*{display:block!important}img{max-width:100%}}
""".strip()


def preview_href(value, ident, language, known_topics):
    """Keep local topic/anchor links internal; resolve every other local URL."""
    if value.startswith('#'):
        return '#' + ident + '-' + value[1:]
    parts = urlsplit(value)
    if parts.scheme or parts.netloc:
        return value
    if parts.path.endswith('read.html'):
        query = parse_qs(parts.query)
        document = query.get('doc', [''])[0]
        target = re.fullmatch(r'(?:html/)?reading/([^/]+)\.(ru|en)\.md', document)
        if target and target[1] in known_topics and target[2] == language:
            return ('#' + target[1] + '-' + parts.fragment if parts.fragment
                    else '#topic-' + target[1])
    document_url = SITE + reading_links.topic_document(ident, language)
    return urljoin(document_url, value)


class Fragment(HTMLParser):
    """Rewrite only addresses, IDs and source-list presentation in rendered HTML."""
    def __init__(self, root, ident, language, known_topics, material_only=False):
        super().__init__(convert_charrefs=False)
        self.root = root
        self.ident = ident
        self.language = language
        self.known_topics = known_topics
        self.material_only = material_only
        self.output = []
        self.details_depth = 0
        self.tag_stack = []

    def handle_starttag(self, tag, attrs):
        if tag == 'details':
            self.details_depth += 1
        original = tag
        flatten_list = self.material_only or self.details_depth > 0
        attributes = dict(attrs)
        if flatten_list and tag in ('ul', 'ol', 'li'):
            tag = 'div'
            attributes.pop('start', None)
            attributes['class'] = 'source-entry' if original == 'li' else 'source-list'
        if 'id' in attributes:
            attributes['id'] = self.ident + '-' + attributes['id']
        if 'href' in attributes:
            attributes['href'] = preview_href(attributes['href'], self.ident,
                                               self.language, self.known_topics)
        if original == 'img' and 'src' in attributes:
            attributes.setdefault('loading', 'lazy')
            attributes.setdefault('decoding', 'async')
            source = attributes['src']
            if not source.startswith('data:'):
                path = self.root / 'html/reading' / unquote(urlsplit(source).path)
                if path.suffix != '.svg' or not path.resolve().is_relative_to(
                        (self.root / 'html/reading/images').resolve()):
                    raise ValueError('Unexpected preview image: ' + source)
                data = path.read_bytes()
                svg = ET.fromstring(data)
                for dimension in ('width', 'height'):
                    if dimension in svg.attrib:
                        attributes[dimension] = svg.attrib[dimension]
                attributes['src'] = 'data:image/svg+xml;base64,' + base64.b64encode(data).decode('ascii')
        serialized = ''.join(' ' + name + ('="' + escape(value, quote=True) + '"'
                             if value is not None else '')
                             for name, value in attributes.items())
        self.output.append('<' + tag + serialized + '>')
        if original not in ('area', 'base', 'br', 'col', 'embed', 'hr', 'img',
                            'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'):
            self.tag_stack.append((original, tag))

    def handle_endtag(self, tag):
        if not self.tag_stack or self.tag_stack[-1][0] != tag:
            raise ValueError('Unbalanced generated HTML tag: ' + tag)
        _, rendered = self.tag_stack.pop()
        self.output.append('</' + rendered + '>')
        if tag == 'details':
            self.details_depth -= 1

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_data(self, value):
        self.output.append(value)

    def handle_entityref(self, name):
        self.output.append('&' + name + ';')

    def handle_charref(self, name):
        self.output.append('&#' + name + ';')

    def handle_comment(self, value):
        self.output.append('<!--' + value + '-->')

    def result(self, value):
        self.feed(value)
        self.close()
        if self.tag_stack or self.details_depth:
            raise ValueError('Unclosed generated HTML fragment for ' + self.ident)
        return ''.join(self.output)


def body_markdown(root, ident, language):
    text = (root / reading_links.topic_document(ident, language)).read_text()
    start = text.index(routes.CONTENT_ANCHOR)
    ends = [text.index(marker, start) for marker in (routes.BOTTOM_ANCHOR, routes.SOURCES_ANCHOR)
            if marker in text[start:]]
    return text[start:min(ends)].strip()


def contents_html(taxonomy, language, root=ROOT):
    rows = ['<nav id="contents">']
    for category in taxonomy['categories']:
        rows += ['<section><h2>' + escape(category['title_' + language]) + '</h2>']
        teaser=TEASERS.get(category['id'])
        if teaser and teaser['topic'] in taxonomy['_leaves']:
            data=(root/'html/reading/images'/teaser_name(category['id'], language)).read_bytes()
            width,height=teaser_size(data)
            rows += ['<p><img alt="'+escape(teaser[language],quote=True)+'" '
                     f'width="{width}" height="{height}" '
                     'src="data:image/svg+xml;base64,'+base64.b64encode(data).decode('ascii')+'"></p>']
        for subcategory in taxonomy['subcategories']:
            leaves = [leaf for leaf in taxonomy['leaves'] if leaf['category'] == category['id']
                      and leaf['subcategory'] == subcategory['id']]
            if not leaves:
                continue
            rows += ['<h3>' + escape(subcategory['title_' + language]) + '</h3><ul>']
            rows += ['<li><a href="#topic-' + leaf['id'] + '">' +
                     escape(leaf['title_' + language]) + '</a></li>' for leaf in leaves]
            rows.append('</ul>')
        rows.append('</section>')
    rows.append('</nav>')
    return ''.join(rows)


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.hrefs = Counter()
        self.articles = 0
        self.images = 0
        self.capture = []
        self.empty_links = 0
        self.empty_items = 0
        self.related_dropdowns = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids[attrs['id']] += 1
        if 'href' in attrs:
            self.hrefs[attrs['href']] += 1
        if tag == 'article':
            self.articles += 1
        if tag == 'img':
            if not attrs.get('src', '').startswith('data:image/svg+xml;base64,'):
                raise ValueError('A preview drawing is not embedded')
            self.images += 1
        if tag in ('a', 'li', 'summary'):
            self.capture.append([tag, attrs, []])

    def handle_data(self, value):
        for item in self.capture:
            item[2].append(value)

    def handle_endtag(self, tag):
        for index in range(len(self.capture) - 1, -1, -1):
            if self.capture[index][0] == tag:
                _, attrs, pieces = self.capture.pop(index)
                text = ''.join(pieces).strip()
                if tag == 'a' and 'href' in attrs and not text:
                    self.empty_links += 1
                if tag == 'li' and not text:
                    self.empty_items += 1
                if tag == 'summary' and text.startswith(('Связанные материалы (', 'Related materials (')):
                    self.related_dropdowns += 1
                break


def render_preview(root, language, node):
    taxonomy = reading_links.load_reading_topics(root / 'docs/core_catalog')
    content = pages.load_content(root)
    context = json.loads(gzip.decompress((root / pages.CONTEXT).read_bytes()))
    leaves = taxonomy['leaves']
    known_topics = {leaf['id'] for leaf in leaves}
    chunks = []
    for leaf in leaves:
        ident = leaf['id']
        source_context = context['leaves'][ident]
        body = body_markdown(root, ident, language)
        materials = pages.related_materials(source_context, language)
        # The ordinary reader places this dropdown before its permanent parents.
        # The combined preview has no parent menus, so keep it below the title.
        title = re.search(r'(?m)^# .+$', body)
        if not title:
            raise ValueError('Topic body has no title: ' + ident)
        body = body[:title.end()] + '\n\n' + materials + '\n\n' + body[title.end():].lstrip()
        chunks.append({'key': 'body:' + ident, 'markdown': body})
        chunks.append({'key': 'sources:' + ident, 'markdown': pages.source_footer(
            ident, content[ident], source_context, language, include_heading=False,
            include_attributions=False, include_notice=False)})
    credits = list(dict.fromkeys(credit for leaf in leaves
                                for credit in pages.source_credits(content[leaf['id']], language)))
    chunks.append({'key': 'credits', 'markdown': '\n\n'.join(credits)})
    chunks.append({'key': 'art-credits', 'markdown': pages.collection_credits(language)})
    chunks.append({'key': 'notice', 'markdown': pages.page_notice(language)})
    result = subprocess.run([node, '--input-type=module', '-e', RENDER_JS, str(root)],
                            input=json.dumps(chunks, ensure_ascii=False), text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    rendered = json.loads(result.stdout)
    ru = language == 'ru'
    title = 'Занимательное чтение' if ru else 'Reading for the Curious'
    heading = 'Источники, переводы и права' if ru else 'Sources, translations and rights'
    back = 'К содержанию' if ru else 'Contents'
    introduction = (f'{len(leaves)} тем о программах, данных, изображениях, звуке и вычислениях.' if ru else
                    f'{len(leaves)} topics about programs, data, images, sound and computation.')
    output = ['<!doctype html><html lang="' + language + '"><head><meta charset="utf-8">',
              '<meta name="viewport" content="width=device-width,initial-scale=1">',
              '<title>LMX — ' + title + '</title><style>' + CSS + '</style></head><body>',
              '<header><h1>' + title + '</h1><p>' + introduction + '</p>',
              contents_html(taxonomy, language, root), '</header><main>']
    for leaf in leaves:
        ident = leaf['id']
        body = Fragment(root, ident, language, known_topics).result(rendered['body:' + ident])
        output += ['<article id="topic-' + ident + '"><nav><a href="#contents">' + back + '</a></nav>',
                   body, '<nav><a href="#contents">' + back + '</a></nav></article>']
    output += ['<footer id="sources"><p id="sources-title">' + heading + '</p>']
    for leaf in leaves:
        ident = leaf['id']
        source_html = Fragment(root, ident, language, known_topics, material_only=True).result(
            rendered['sources:' + ident])
        output += ['<details class="source-group" id="sources-' + ident + '"><summary>' +
                   escape(leaf['title_' + language]) + '</summary>', source_html, '</details>']
    output += ['<div class="art-credits">' + rendered['art-credits'] + '</div>',
               '<div class="copyright-credits">' + rendered['credits'] + '</div>',
               '<div class="page-notice">' + rendered['notice'] + '</div></footer></main></body></html>']
    html = '\n'.join(output) + '\n'

    checked = Check()
    checked.feed(html)
    missing = sorted(href for href in checked.hrefs if href.startswith('#') and href[1:] not in checked.ids)
    repeated = sorted(ident for ident, count in checked.ids.items() if count > 1)
    expected_sources = Counter()
    for leaf in leaves:
        for source in context['leaves'][leaf['id']]['sources'][language]:
            expected_sources[preview_href(source['url'], leaf['id'], language, known_topics)] += 2
    lost_sources = {url: count - checked.hrefs[url] for url, count in expected_sources.items()
                    if checked.hrefs[url] < count}
    expected_images = sum(len(content[leaf['id']]['figures']) for leaf in leaves)
    expected_images += sum(category['id'] in TEASERS for category in taxonomy['categories'])
    if (missing or repeated or lost_sources or checked.empty_items or checked.empty_links
            or checked.articles != len(leaves) or checked.images != expected_images
            or checked.related_dropdowns != 2 * len(leaves)):
        raise ValueError(json.dumps({'missing_targets': missing, 'duplicate_ids': repeated,
            'lost_sources': lost_sources, 'empty_items': checked.empty_items,
            'empty_links': checked.empty_links, 'articles': checked.articles,
            'images': checked.images, 'related_dropdowns': checked.related_dropdowns}, ensure_ascii=False))
    if html.count('<p id="sources-title">' + heading + '</p>') != 1:
        raise ValueError('The source heading must appear once in ordinary text')
    if html.index('<footer id="sources">') < html.rindex('</article>'):
        raise ValueError('Source attribution interrupts a topic')
    if html.count(rendered['notice']) != 1:
        raise ValueError('The shared page notice must appear exactly once')
    report = {'result': 'PASS', 'topics': checked.articles, 'embedded_svg': checked.images,
              'related_dropdowns': checked.related_dropdowns,
              'retained_source_occurrences': sum(expected_sources.values()),
              'local_links': sum(count for href, count in checked.hrefs.items() if href.startswith('#')),
              'missing_targets': 0, 'duplicate_ids': 0, 'empty_source_labels': 0,
              'sources_after_all_topics': True, 'credits_after_all_source_groups': True,
              'copyright_credits': len(credits), 'source_heading_count': 1, 'page_notice_count': 1}
    return html, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--language', choices=('ru', 'en'), default='ru')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--node', default=shutil.which('node'))
    args = parser.parse_args()
    if not args.node:
        parser.error('Node.js is required; put node on PATH or provide --node')
    html, report = render_preview(args.root.resolve(), args.language, args.node)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html)
    report.update(output=str(args.output.resolve()), bytes=args.output.stat().st_size)
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
