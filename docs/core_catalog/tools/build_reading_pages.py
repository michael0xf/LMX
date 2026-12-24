#!/usr/bin/env python3
"""Build the shared leaves of the LMX reference and curious-reading trees.

The JSON files under reading/ are the authored inputs. Existing reference
pages are changed only at their related-reading blocks, through reading_links.
No network access, source extraction, compiler invocation or commit is involved.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, urlunsplit
import xml.etree.ElementTree as ET

import reading_links
import reading_routes as routes
from reading_illustrations import render_figure
from reading_art_assets import get_collections
from reading_art_typography import BODY_SIZE, TITLE_SIZE, font_provenance
from reading_teasers import (TEASERS, PROTOTYPE_ROOT, image_name as teaser_name,
                            load_index_prototype, render_teaser)
from reading_examples import is_adapter_source_url, render_example, validate_examples


ROOT = Path(__file__).resolve().parents[3]
INPUT = Path('docs/core_catalog/reading')
CONTEXT = INPUT / 'reference_context.json.gz'
REPORT = INPUT / 'generation.json'
LICENSE = 'https://creativecommons.org/licenses/by-sa/4.0/'
INDEX_TITLES = {'ru': 'Занимательное чтение', 'en': 'Reading for the Curious'}
NAVIGATION_TITLES = 'html/reading-navigation-titles.mjs'


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def md_text(value):
    return re.sub(r'([\\`*_\[\]<>!])', r'\\\1', str(value))


def quotes_for(topic):
    return topic.get('quotes', [topic['quote']] if 'quote' in topic else [])


def validate_content(taxonomy, content, root=ROOT):
    expected = set(taxonomy['_leaves'])
    if set(content) != expected:
        raise ValueError('Content/topic mismatch: missing=' + str(sorted(expected-set(content)))
                         + ', extra=' + str(sorted(set(content)-expected)))
    exact_words = {}
    opening_label_words = {}
    for ident, topic in content.items():
        # A literal CR in explanatory text makes Markdown look binary to Git
        # and silently splits the line in readers. Display control spellings
        # such as \\r as text, never as the control byte itself.
        strings = [topic]
        while strings:
            value = strings.pop()
            if isinstance(value, dict):
                strings.extend(value.values())
            elif isinstance(value, list):
                strings.extend(value)
            elif isinstance(value, str) and any(ord(c) < 32 and c not in '\n\t' for c in value):
                raise ValueError('Use visible escapes for control characters in reading text: '+ident)
        section_count = len(topic.get('sections', ()))
        if section_count < 5 or len(topic.get('figures', ())) < 6:
            raise ValueError('A topic needs five connected sections and six diagrams: '+ident)
        validate_examples(topic, ident, Path(root))
        quotes = quotes_for(topic)
        if len(quotes) < 2:
            raise ValueError('A topic needs more than one substantial source passage: '+ident)
        for quote in quotes:
            for field in ('en','ru','source_url','title','license','checked_at'):
                if not isinstance(quote.get(field), str) or not quote[field].strip():
                    raise ValueError('Incomplete checked quotation: '+ident+' / '+field)
            if quote['license'] not in {'CC-BY-SA-4.0', 'CC0-1.0', 'public-domain', 'source-terms'}:
                raise ValueError('Review the new quotation licence before rendering: '+ident)
            if not quote['source_url'].startswith('https://'):
                raise ValueError('A quotation needs its checked source URL: '+ident)
            if 'note' in quote and (not isinstance(quote['note'], dict) or not all(
                    isinstance(quote['note'].get(lang), str) and quote['note'][lang].strip()
                    for lang in ('en', 'ru'))):
                raise ValueError('A quotation note needs both language editions: '+ident)
            label_words = quote.get('label_words', 8)
            if type(label_words) is not int or not 1 <= label_words <= 8:
                raise ValueError('A quotation label needs 1 to 8 opening words: '+ident)
            # Count distinct excerpts across topics. Preserve the previously
            # authored translation material; newly checked quotations declare
            # source_kind and count both language editions in the small-excerpt
            # budget. Longer teaching paragraphs are original explanation.
            key=quote['source_url'].split('#',1)[0].split('?',1)[0]
            exact_words.setdefault(key, set()).add(quote['en'])
            if quote.get('source_kind'):
                exact_words[key].add(quote['ru'])
            # Newly edited short passages can request compact opening labels.
            # These labels repeat source words immediately after the passage
            # and in the footer, so include both appearances in their budget.
            if 'label_words' in quote:
                repeated = 0
                for language in ('ru', 'en'):
                    paragraphs = quote[language].strip().split('\n\n')
                    repeated += sum(min(label_words, len(p.split())) for p in paragraphs)
                    repeated += min(label_words, len(quote[language].split()))
                opening_label_words[key] = opening_label_words.get(key, 0) + repeated
            if not 0 <= quote.get('after_section', min(len(quotes)-1,1)) < section_count:
                raise ValueError('Invalid quotation position: '+ident)
        for section in topic['sections']:
            for lang in ('ru','en'):
                if not section['heading'][lang].strip() or not section['body'][lang].strip():
                    raise ValueError('Empty reading section: '+ident)
        for number, figure in enumerate(topic['figures']):
            if not 0 <= figure.get('after_section', min(number, 2)) < section_count:
                raise ValueError('A diagram must accompany an explanation section: '+ident)
            for lang in ('ru','en'):
                ET.fromstring(render_figure(figure,lang))
    for source, excerpts in exact_words.items():
        count=sum(len(re.findall(r'\S+', text)) for text in excerpts)
        count += opening_label_words.get(source, 0)
        if count > 25:
            raise ValueError(f'Source quotation budget ({count}>25): '+source)


def source_url(quote):
    url=quote.get('revision_url') or quote['source_url']
    anchor=quote.get('section_anchor')
    if anchor:
        pieces=urlsplit(url)
        url=urlunsplit((pieces.scheme,pieces.netloc,pieces.path,pieces.query,anchor))
    return url


def passage_label(text, words=8):
    """Identify a passage by its opening words, in the displayed language."""
    return ' '.join(text.split()[:words]).rstrip('.,;:!?…') + '…'


def quote_block(quote, number, language):
    lines=['<a id="reading-quote-'+str(number)+'"></a>', '']
    context = quote.get(language + '_context', '').strip()
    if context:
        lines += [context, '']
    # Preserve paragraph boundaries. A source link follows every passage,
    # rather than making the reader look up its provenance in a distant list.
    for paragraph in quote[language].strip().split('\n\n'):
        lines += ['> '+line if line else '>' for line in paragraph.splitlines()]
        prefix='перевод ' if language=='ru' else ''
        lines += ['', prefix+'['+md_text(passage_label(paragraph, quote.get('label_words', 8)))+']('+source_url(quote)+').', '']
    if 'note' in quote:
        lines += [quote['note'][language].strip(), '']
    return '\n'.join(lines)


def reading_parent(leaf, language, taxonomy):
    sub=next(row for row in taxonomy['subcategories'] if row['id']==leaf['subcategory'])
    category=next(row for row in taxonomy['categories'] if row['id']==leaf['category'])
    return {'document':'html/reading/index.'+language+'.md',
            'anchor':'reading-'+leaf['category']+'-'+leaf['subcategory'],
            'label':category['title_'+language]+' / '+sub['title_'+language]}


def load_connections(root, taxonomy, content=None):
    document=json.loads((Path(root)/INPUT/'connections.json').read_bytes())
    if document.get('schema_version') != 1:
        raise ValueError('Unsupported reading-connections schema')
    seen=set()
    covered=set()
    edges=document['edges']
    for edge in edges:
        pair=frozenset((edge['a'],edge['b']))
        if len(pair)!=2 or pair in seen or not pair.issubset(taxonomy['_leaves']):
            raise ValueError('Invalid or repeated reading connection: '+repr(edge))
        seen.add(pair)
        covered.update(pair)
        for side in ('a','b'):
            section_count = len(content[edge[side]]['sections']) if content is not None else 5
            if not 0 <= edge[side+'_section'] < section_count:
                raise ValueError('Connection must belong to a specific explanation section')
            for language in ('ru','en'):
                if len(re.findall(r'\[[^\[\]]+\]',edge[side+'_note'][language]))!=1:
                    raise ValueError('A connection explanation needs one [link label]')
    if covered != set(taxonomy['_leaves']):
        raise ValueError('Reading topics without reciprocal connections: '+str(
            sorted(set(taxonomy['_leaves'])-covered)))
    return edges


def reading_parents(leaf, language, taxonomy, connections=()):
    result=[reading_parent(leaf,language,taxonomy)]
    for edge in connections:
        if leaf['id'] not in (edge['a'],edge['b']):
            continue
        other=edge['b'] if edge['a']==leaf['id'] else edge['a']
        result.append({'document':reading_links.topic_document(other,language),
                       'anchor':'reading-connection-'+leaf['id'],
                       'label':taxonomy['_leaves'][other]['title_'+language]})
    return result


def topic_connections(leaf, language, taxonomy, connections=()):
    result=[]
    for edge in connections:
        if leaf['id'] not in (edge['a'],edge['b']):
            continue
        side='a' if edge['a']==leaf['id'] else 'b'
        target=edge['b'] if side=='a' else edge['a']
        text=edge[side+'_note'][language]
        link=re.search(r'\[([^\[\]]+)\]',text)
        url=routes.reader_url(reading_links.topic_document(target,language),language,
                              'reading-content',from_document=reading_links.topic_document(leaf['id'],language))
        text=text[:link.start()]+'['+md_text(link[1])+']('+url+')'+text[link.end():]
        result.append({'target':target,'after_section':edge[side+'_section'],
                       'anchor':'reading-connection-'+target,'markdown':text})
    return result


def page_notice(language):
    if language=='ru':
        return ('текст, переводы и рисунки этой страницы созданы для проекта LMX '
                'и доступны по [CC BY-SA 4.0]('+LICENSE+'). При распространении '
                'указывайте эту страницу, лицензию и собственные изменения.')
    return ("This page's text, translations and illustrations were created for LMX "
            'and are available under [CC BY-SA 4.0]('+LICENSE+'). When redistributing, '
            'credit this page, link the licence and identify your changes.')


def collection_credits(language):
    """The collection bookmarks and their licences live at the index's end."""
    ru=language=='ru'
    names={
        'monster-builder': ('добрые инопланетные существа из оригинальных деталей', 'friendly alien creatures assembled from original parts'),
        'jumper-pack': ('маленькие летающие гости и другие фантастические персонажи', 'small flying visitors and other fantasy characters'),
        'planets': ('планеты и детали для новых маленьких миров', 'planets and layers for new small worlds'),
        'splat-pack': ('мягкие цветные пятна и фантастические формы', 'soft colourful splats and fantasy shapes'),
    }
    lines=[('Персонажи, планеты и маленькие детали на рисунках — из коллекций Kenney:' if ru else
            'Characters, planets and small details in the illustrations come from Kenney collections:'),'']
    for row in get_collections():
        description=names.get(row['id'], (row['name'], row['name']))[0 if ru else 1]
        lines += ['- ['+row['name']+']('+row['source_url']+') — '+description+'.']
    lines += ['', ('Другие бесплатные коллекции, сохранённые для следующих иллюстраций:' if ru else
                   'Other free collections kept here for future illustrations:'), '']
    bookmarks=json.loads((ROOT/INPUT/'collection-bookmarks.json').read_bytes())
    used_names = {row['name'] for row in get_collections()}
    for row in bookmarks['collections']:
        if row['name'] in used_names:
            continue
        lines += ['- ['+row['name']+']('+row['url']+') — '+row['author']+'; '+row[language]+'.']
    lines += ['', ('Все перечисленные коллекции опубликованы по [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). '
                   'Изображения уменьшены; существа и дополнительные миры собраны из исходных деталей, пятна перекрашены.' if ru else
                   'All listed collections are published under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). '
                   'The images have been reduced; creatures and additional worlds combine original parts, and splats are recoloured.'), '',
              ('Шрифты: ' if ru else 'Fonts: ')+'; '.join(
                  '['+row['name']+']('+row['source']+') — ['+row['license']+']('+row['license_url']+')'
                  for row in font_provenance())+'. '+
              ('Эти лицензии относятся к самим шрифтам; рисунки содержат необходимые наборы символов.' if ru else
               'These licences apply to the font software; each drawing embeds the characters it needs.'), '']
    return '\n'.join(lines)


def related_material_label(row):
    labels=[label.replace('Адаптер LMX:', 'LMX adapter:', 1)
            if label.startswith('Адаптер LMX:') else label for label in row['labels']]
    return ' / '.join(dict.fromkeys(labels))


def related_materials(context, language):
    """The same compact link list can appear at either end, without notices."""
    # Keep the complete source inventory in reference_context.json.gz. The
    # reading page shows articles, help and complete examples; adapter source
    # declarations remain available through the full reference.
    sources=[row for row in context['sources'][language]
             if not is_adapter_source_url(row['url'])]
    caption=(f'Связанные материалы ({len(sources)})' if language=='ru' else
             f'Related materials ({len(sources)})')
    lines=['<details>', '<summary>'+caption+'</summary>', '']
    for row in sources:
        label=related_material_label(row)
        lines.append('- ['+md_text(label)+']('+row['url']+')')
    lines += ['', '</details>', '']
    return '\n'.join(lines)


def source_credits(topic, language):
    """Keep article attribution after all reading and related-source links."""
    credits=[]
    for quote in quotes_for(topic):
        source=quote['source_url'].split('#',1)[0]
        if quote.get('source_kind', 'wikipedia') == 'wikipedia':
            parts=urlsplit(source)
            history=urlunsplit((parts.scheme,parts.netloc,parts.path,'action=history',''))
            label=quote['title']+(' — авторы и история изменений' if language=='ru' else
                                   ' — contributors and revision history')
            credit=('Wikipedia contributors: ['+md_text(label)+']('+history+'). '
                    '[CC BY-SA 4.0]('+LICENSE+').')
        else:
            credit=(md_text(quote.get('author', quote['title']))+': ['+
                    md_text(quote['title'])+']('+source+').')
            rights = quote.get('rights_url')
            if quote['license'] == 'CC0-1.0':
                credit += ' [CC0 1.0]('+(rights or 'https://creativecommons.org/publicdomain/zero/1.0/')+').'
            elif quote['license'] == 'public-domain':
                credit += (' Public domain.' if not rights else ' [Public domain]('+rights+').')
            elif rights:
                credit += ' ['+('Условия источника' if language=='ru' else 'Source terms')+']('+rights+').'
        if credit not in credits:
            credits.append(credit)
    return credits


def source_footer(ident, topic, context, language, *, include_heading=True,
                  include_attributions=True, include_notice=True):
    ru=language=='ru'
    lines=[routes.SOURCES_ANCHOR,'']
    if include_heading:
        lines += ['Источники, переводы и права' if ru else 'Sources, translations and rights','']
    quotes=quotes_for(topic)
    for number, quote in enumerate(quotes,1):
        lines += ['<a id="reading-source-'+str(number)+'"></a>', '']
        if ru:
            lines += [str(number)+'. '+md_text(quote['title'])+' — перевод '
                      '['+md_text(passage_label(quote['ru'], quote.get('label_words', 8)))+']('+source_url(quote)+').']
        else:
            lines += [str(number)+'. '+md_text(quote['title'])+' — '
                      '['+md_text(passage_label(quote['en'], quote.get('label_words', 8)))+']('+source_url(quote)+').']
        lines.append('')
    lines += [related_materials(context,language),'']
    if include_attributions:
        for credit in source_credits(topic,language):
            lines += [credit,'']
    if include_notice:
        lines += [page_notice(language),'']
    return '\n'.join(lines)


def render_topic(leaf, topic, context, taxonomy, language, connections=()):
    ident=leaf['id']
    document=reading_links.topic_document(ident,language)
    parents=reading_parents(leaf,language,taxonomy,connections)
    origins=context['origins'][language]
    nav=routes.render_parent_links(parents,origins,from_document=document,language=language)
    top_nav=routes.render_parent_links(parents,origins,from_document=document,language=language,
                                      include_documentation=False)
    lines=[related_materials(context,language),routes.TOP_ANCHOR,'',top_nav,'',routes.CONTENT_ANCHOR,'',
           '# '+leaf['title_'+language],'',topic['intro'][language].strip(),'']
    figures=topic['figures']
    quotes=quotes_for(topic)
    outputs={}

    def figure(number):
        spec=figures[number]
        name=f'{ident}-{number+1}.{language}.svg'
        # Six figures per topic distribute counts 2..7 evenly. Both language
        # editions share artwork and the same stable seed.
        leaf_number=next(index for index,row in enumerate(taxonomy['leaves']) if row['id']==ident)
        # Rotate additional figures across all six counts, preserving the
        # existing artwork (including the index miniatures) byte for byte.
        offset=leaf_number*3 if number<6 else leaf_number
        outputs['html/reading/images/'+name]=render_figure(
            spec,language,seed=f'{ident}:{number+1}',
            creature_count=2+(offset+number)%6).encode()
        return ['<a id="reading-figure-'+str(number+1)+'"></a>', '',
                '!['+md_text(spec['title'][language])+'](images/'+name+')','',
                spec['caption'][language].strip(),'']

    for index,section in enumerate(topic['sections']):
        lines += ['## '+section['heading'][language],'',section['body'][language].strip(),'']
        for connection in topic_connections(leaf,language,taxonomy,connections):
            if connection['after_section']==index:
                lines += ['<a id="'+connection['anchor']+'"></a>','',connection['markdown'],'']
        for number,spec in enumerate(figures):
            if not spec.get('example_id') and spec.get('after_section',min(number,2))==index:
                lines += figure(number)
        for quote_index,quote in enumerate(quotes):
            if quote.get('after_section',min(quote_index,2))==index:
                lines += [quote_block(quote,quote_index+1,language),'']
        for example in topic.get('examples', ()):
            if example['after_section'] == index:
                lines += render_example(example, document, language)
                for number, spec in enumerate(figures):
                    if spec.get('example_id') == example['id']:
                        lines += figure(number)
    lines += [routes.BOTTOM_ANCHOR,'',nav,'',source_footer(ident,topic,context,language)]
    markdown='\n'.join(lines)
    routes.validate_parent_links(markdown,parents,origins,from_document=document,language=language)
    outputs[document]=markdown.encode()
    return outputs


def render_index(taxonomy, language):
    document='html/reading/index.'+language+'.md'
    title=INDEX_TITLES[language]
    parents=[{'document':'html/introduction.'+language+'.md','anchor':'',
              'label':'Введение' if language=='ru' else 'Introduction'}]
    docs=[{'document':'html/operators.'+language+'.md','anchor':'reading-index-link',
           'label':'Операторы и полная справка' if language=='ru' else 'Operators and full reference'}]
    nav=routes.render_parent_links(parents,docs,from_document=document,language=language)
    top_nav=routes.render_parent_links(parents,docs,from_document=document,language=language,
                                      include_documentation=False)
    intro=('Начните с вопроса, который вам интересен: как программа хранит данные, разговаривает по сети '
           'или превращает числа в изображение. Выдержки из источников, пояснения, рисунки и короткие '
           'примеры LMX ведут от знакомой ситуации к её устройству. Связанные темы можно читать в любом порядке: '
           'новое понятие раскрывается на той странице, где оно понадобилось. Взаимные ссылки помогают продолжить '
           'мысль в соседней области. Сюда же ведёт полная справка — к тем же объяснениям из конкретных функций.'
           if language=='ru' else
           'Start with a question that interests you: how a program stores data, communicates over a network '
           'or turns numbers into an image. Source passages, explanations, diagrams and short LMX examples '
           'lead from a familiar situation to the mechanism behind it. Related topics can be read in any order: '
           'a new concept is explained on the page where it becomes useful. Reciprocal links continue the idea '
           'in a neighboring field. The full reference reaches these same explanations from specific functions.')
    lines=[routes.TOP_ANCHOR,'',top_nav,'',routes.CONTENT_ANCHOR,'','# '+title,'',intro,'']
    for category in taxonomy['categories']:
        lines += ['<a id="reading-'+category['id']+'"></a>','',
                  '## '+category['title_'+language],'']
        teaser=TEASERS.get(category['id'])
        if teaser and teaser['topic'] in taxonomy['_leaves']:
            lines += ['!['+md_text(teaser[language])+'](images/'+teaser_name(category['id'], language)+')','']
        for sub in taxonomy['subcategories']:
            leaves=[leaf for leaf in taxonomy['leaves']
                    if leaf['category']==category['id'] and leaf['subcategory']==sub['id']]
            if not leaves:
                continue
            lines += ['<a id="reading-'+category['id']+'-'+sub['id']+'"></a>','',
                      '### '+sub['title_'+language],'']
            for leaf in leaves:
                lines.append('- ['+md_text(leaf['title_'+language])+']('+routes.reader_url(
                    reading_links.topic_document(leaf['id'],language),language,from_document=document)+')')
            lines.append('')
    lines += [routes.BOTTOM_ANCHOR,'',nav,'',routes.SOURCES_ANCHOR,'',
              'Источники, переводы и права' if language=='ru' else 'Sources, translations and rights','',
              collection_credits(language),'',
              page_notice(language),'']
    result='\n'.join(lines)
    routes.validate_parent_links(result,parents,docs,from_document=document,language=language)
    return result.encode()


def entry_pages(root,language):
    intro_path='html/introduction.'+language+'.md'
    source=(root/intro_path).read_text()
    link=routes.reader_url('html/reading/index.'+language+'.md',language,from_document=intro_path)
    caption=INDEX_TITLES[language]
    explanation=(' — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.' if language=='ru'
                 else ' — concepts and mechanisms, with explanations, diagrams and source passages.')
    numbered=list(re.finditer(r'(?m)^\d+\. .+$',source))
    if not numbered:
        raise ValueError('Introduction has no numbered navigation: '+intro_path)
    old=next((match for match in numbered if 'html/reading/index.' in match[0]),None)
    # Refresh an existing link in place. Its neighbours belong to the introduction.
    entry='['+caption+']('+link+')'+explanation
    if old:
        source=source[:old.start()]+old[0].split('.',1)[0]+'. '+entry+source[old.end():]
    else:
        commander=next((i for i,m in enumerate(numbered) if 'doc=commander&' in m[0]),None)
        index=commander+1 if commander is not None else len(numbered)-1
        number=int(numbered[0][0].split('.',1)[0])+index
        for match in reversed(numbered[index:]):
            n=int(match[0].split('.',1)[0])
            source=source[:match.start()]+str(n+1)+'.'+match[0].split('.',1)[1]+source[match.end():]
        if commander is not None:
            pos=numbered[commander].end()
            source=source[:pos]+'\n'+str(number)+'. '+entry+source[pos:]
        else:
            pos=numbered[index].start()
            source=source[:pos]+str(number)+'. '+entry+'\n'+source[pos:]
    operator_path='html/operators.'+language+'.md'
    operators=(root/operator_path).read_text()
    marker='<a id="reading-index-link"></a>'
    operator_link='['+caption+']('+routes.reader_url('html/reading/index.'+language+'.md',language,
                                                 from_document=operator_path)+')'+explanation
    if marker in operators:
        operators=re.sub(re.escape(marker)+r'\n\n[^\n]+',marker+'\n\n'+operator_link,operators,count=1)
    else:
        first=operators.index('\n\n')
        operators=operators[:first+2]+marker+'\n\n'+operator_link+'\n\n'+operators[first+2:]
    return {intro_path:source.encode(),operator_path:operators.encode()}


def load_content(root):
    result={}
    for path in sorted((root / INPUT).glob('content_*.json')):
        name = path.name
        document=json.loads((root/INPUT/name).read_bytes())
        if document.get('schema_version') != 1:
            raise ValueError('Unsupported content schema: '+name)
        for ident,topic in document['topics'].items():
            if ident in result:
                raise ValueError('Repeated authored topic: '+ident)
            result[ident]=topic
    return result


def render_navigation_titles(taxonomy):
    """Resolve short reading URL aliases to the current authored page titles."""
    titles={}
    for language in ('en', 'ru'):
        titles['index.'+language]=INDEX_TITLES[language]
        for leaf in taxonomy['leaves']:
            titles[leaf['id']+'.'+language]=leaf['title_'+language]
    return ('// Generated by docs/core_catalog/tools/build_reading_pages.py.\n'
            '// Titles come from the current reading taxonomy; URL aliases stay stable.\n'
            'export const READING_NAVIGATION_TITLES = Object.freeze('
            +json.dumps(titles, ensure_ascii=False, sort_keys=True, indent=2)
            +');\n').encode()


def prepared_outputs(root):
    root=Path(root)
    taxonomy=reading_links.load_reading_topics(root/'docs/core_catalog')
    content_inputs=sorted(path.relative_to(root) for path in (root/INPUT).glob('content_*.json'))
    content=load_content(root)
    validate_content(taxonomy,content,root)
    connections=load_connections(root,taxonomy,content)
    records=reading_links.retained_reading_records(root,taxonomy)
    previous=reading_links._load_previous_context(root/'docs/core_catalog')
    previous_links=reading_links.previous_reading_links(root,previous)
    context=reading_links.collect_reading_contexts(root,records=records,taxonomy=taxonomy,
                                                  previous=previous,previous_links=previous_links)
    replacements={name:text.encode() for name,text in reading_links.prepare_reading_replacements(
        root,records=records,taxonomy=taxonomy,previous_links=previous_links).items()}
    outputs=dict(replacements)
    outputs[CONTEXT.as_posix()]=gzip.compress(json_bytes(context),mtime=0)
    outputs[NAVIGATION_TITLES]=render_navigation_titles(taxonomy)
    from reading_metadata import prepare_reading_metadata
    art_inputs=sorted(path.relative_to(root) for path in
                      (root/'docs/core_catalog/tools').glob('reading_art_*.py'))
    art_inputs += [Path('docs/core_catalog/tools/reading_teasers.py'),
                   Path('docs/core_catalog/tools/reading_examples.py'),
                   Path('docs/core_catalog/tools/package_notation.py'),
                   Path('docs/core_catalog/tools/rebuild_space_art.py'),
                   Path('docs/core_catalog/tools/requirements-reading-art.txt')]
    art_inputs += [INPUT/'collection-bookmarks.json']
    for directory in (INPUT/'art', PROTOTYPE_ROOT,
                      Path('docs/core_catalog/tools/reading_art_fonts')):
        art_inputs += sorted(path.relative_to(root) for path in (root/directory).rglob('*')
                             if path.is_file() and path.suffix!='.pyc')
    # Removed art is an explicit projection migration. Missing unrelated inputs
    # remain an error; only old bank files absent from this bank are retired.
    projection_receipt = root / 'docs/core_catalog/bindings/verification/reading_projection.json'
    prior_projection_inputs = (json.loads(projection_receipt.read_bytes()).get('inputs', {})
                               if projection_receipt.is_file() else {})
    current_art_names = {name.as_posix() for name in art_inputs}
    retired_art = sorted(name for name in prior_projection_inputs
                         if name.startswith((INPUT/'art').as_posix() + '/')
                         and name not in current_art_names and not (root/name).is_file())
    # Verify metadata before rendering the complete set of figures.
    outputs.update(prepare_reading_metadata(root,replacements,retired_inputs=retired_art,additional_inputs=(
        'docs/core_catalog/tools/build_reading_pages.py',
        'docs/core_catalog/tools/reading_illustrations.py',
        *(name.as_posix() for name in content_inputs),
        'docs/core_catalog/reading/connections.json',
        *(name.as_posix() for name in art_inputs))))
    for language in ('ru','en'):
        for leaf in taxonomy['leaves']:
            outputs.update(render_topic(leaf,content[leaf['id']],context['leaves'][leaf['id']],
                                        taxonomy,language,connections))
        for category in taxonomy['categories']:
            if category['id'] in TEASERS:
                outputs['html/reading/images/'+teaser_name(category['id'], language)] = render_teaser(
                    category['id'], language,
                    load_index_prototype(root, category['id'], language)).encode()
        outputs['html/reading/index.'+language+'.md']=render_index(taxonomy,language)
        outputs.update(entry_pages(root,language))
    inputs=[INPUT/'topics.json',INPUT/'connections.json',*content_inputs]
    inputs += [Path('docs/core_catalog/tools')/name for name in
               ('build_reading_pages.py','reading_links.py','reading_routes.py',
                'reading_illustrations.py','reading_metadata.py')]
    inputs += art_inputs
    report={'format':'lmx.reading-pages.v1','base_revision':taxonomy['base_revision'],
            'status':'COMPLETE_SHARED_READING_LEAVES','counts':context['counts'],
            'topics':len(content),'languages':['en','ru'],
            'diagrams':sum(len(topic['figures']) for topic in content.values())*2,
            'index_teasers':len([row for row in taxonomy['categories'] if row['id'] in TEASERS])*2,
            'index_teaser_scale': .5,
            'index_prototypes': PROTOTYPE_ROOT.as_posix(),
            'topic_lettering_px': {'body': BODY_SIZE, 'title': TITLE_SIZE},
            'topic_authored_scale': .75,
            'decoration_height_px': 30,
            'lmx_examples':sum(len(topic.get('examples', ())) for topic in content.values()),
            'creatures_per_diagram':[2,3,4,5,6,7],
            'creature_collections':len(get_collections()),
            'source_passages':sum(len(quotes_for(topic)) for topic in content.values()),
            'reciprocal_connections':len(connections),
            'reading_parent_link_sets_per_page':2,'documentation_parent_link_sets_per_page':1,
            'related_material_sets_per_topic':2,
            'dynamic_arrival_context':False,
            'inputs':{name.as_posix():digest((root/name).read_bytes()) for name in inputs},
            'outputs':{name:digest(data) for name,data in sorted(outputs.items())}}
    outputs[REPORT.as_posix()]=json_bytes(report)
    return outputs,report


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    mode.add_argument('--capture-context',action='store_true')
    args=parser.parse_args()
    root=args.root.resolve()
    if args.capture_context:
        context=reading_links.collect_reading_contexts(root)
        path=root/CONTEXT
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(gzip.compress(json_bytes(context),mtime=0))
        print(json.dumps(context['counts'],ensure_ascii=False))
        return
    outputs,report=prepared_outputs(root)
    changes=[]
    for name,data in outputs.items():
        path=root/name
        if path.is_file() and path.read_bytes()==data:
            continue
        changes.append(name)
        if args.write:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
    # The former language-neutral index drawings are replaced by exact,
    # localized copies of topic figures. Do not leave the old abstract assets
    # in html/, which the site publisher copies as a complete directory.
    for category in TEASERS:
        name = 'html/reading/images/index-' + category + '.svg'
        path = root/name
        if path.is_file():
            changes.append(name)
            if args.write:
                path.unlink()
    print(json.dumps({'changed_files':len(changes),'counts':report['counts'],
                      'topics':report['topics'],'diagrams':report['diagrams'],
                      'source_passages':report['source_passages']},ensure_ascii=False))
    if args.check and changes:
        raise SystemExit('Regeneration required: '+', '.join(changes[:12]))


if __name__=='__main__':
    main()
