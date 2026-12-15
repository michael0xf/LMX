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


ROOT = Path(__file__).resolve().parents[3]
INPUT = Path('docs/core_catalog/reading')
CONTEXT = INPUT / 'reference_context.json.gz'
REPORT = INPUT / 'generation.json'
LICENSE = 'https://creativecommons.org/licenses/by-sa/4.0/'


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def digest(value):
    return hashlib.sha256(value if isinstance(value, bytes) else value.encode()).hexdigest()


def md_text(value):
    return re.sub(r'([\\`*_\[\]<>!])', r'\\\1', str(value))


def quotes_for(topic):
    return topic.get('quotes', [topic['quote']] if 'quote' in topic else [])


def validate_content(taxonomy, content):
    expected = set(taxonomy['_leaves'])
    if set(content) != expected:
        raise ValueError('Content/topic mismatch: missing=' + str(sorted(expected-set(content)))
                         + ', extra=' + str(sorted(set(content)-expected)))
    exact_words = {}
    for ident, topic in content.items():
        if len(topic.get('sections', ())) != 3 or len(topic.get('figures', ())) < 2:
            raise ValueError('A topic needs three connected sections and two diagrams: '+ident)
        quotes = quotes_for(topic)
        if len(quotes) < 2:
            raise ValueError('A topic needs more than one substantial source passage: '+ident)
        for quote in quotes:
            for field in ('en','ru','source_url','title','license','checked_at'):
                if not isinstance(quote.get(field), str) or not quote[field].strip():
                    raise ValueError('Incomplete checked quotation: '+ident+' / '+field)
            if quote['license'] != 'CC-BY-SA-4.0':
                raise ValueError('Review the new quotation licence before rendering: '+ident)
            if not quote['source_url'].startswith('https://'):
                raise ValueError('A quotation needs its checked source URL: '+ident)
            # Count each different English excerpt once per source, including
            # excerpts used by more than one topic. Russian is a translation.
            key=quote['source_url'].split('#',1)[0].split('?',1)[0]
            exact_words.setdefault(key, set()).add(quote['en'])
            if not 0 <= quote.get('after_section', min(len(quotes)-1,1)) <= 2:
                raise ValueError('Invalid quotation position: '+ident)
        for section in topic['sections']:
            for lang in ('ru','en'):
                if not section['heading'][lang].strip() or not section['body'][lang].strip():
                    raise ValueError('Empty reading section: '+ident)
        for figure in topic['figures']:
            for lang in ('ru','en'):
                ET.fromstring(render_figure(figure,lang))
    for source, excerpts in exact_words.items():
        count=sum(len(re.findall(r'\S+', text)) for text in excerpts)
        if count > 25:
            raise ValueError(f'English source quotation budget ({count}>25): '+source)


def source_url(quote):
    url=quote.get('revision_url') or quote['source_url']
    anchor=quote.get('section_anchor')
    if anchor:
        pieces=urlsplit(url)
        url=urlunsplit((pieces.scheme,pieces.netloc,pieces.path,pieces.query,anchor))
    return url


def quote_block(quote, number, language):
    lines=['<a id="reading-quote-'+str(number)+'"></a>', '']
    if language=='en' and quote.get('en_context'):
        lines += [quote['en_context'].strip(), '']
    label=(('Источник: ' if language=='ru' else 'Source: ')+quote['title'])
    if quote.get('section_title'):
        label+=' — '+quote['section_title']
    # Preserve paragraph boundaries. A source link follows every passage,
    # rather than making the reader look up its provenance in a distant list.
    for paragraph in quote[language].strip().split('\n\n'):
        lines += ['> '+line if line else '>' for line in paragraph.splitlines()]
        lines += ['', '['+md_text(label)+']('+source_url(quote)+').', '']
    return '\n'.join(lines)


def reading_parent(leaf, language, taxonomy):
    sub=next(row for row in taxonomy['subcategories'] if row['id']==leaf['subcategory'])
    category=next(row for row in taxonomy['categories'] if row['id']==leaf['category'])
    return {'document':'html/reading/index.'+language+'.md',
            'anchor':'reading-'+leaf['category']+'-'+leaf['subcategory'],
            'label':category['title_'+language]+' / '+sub['title_'+language]}


def load_connections(root, taxonomy):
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
            if edge[side+'_section'] not in (0,1,2):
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


def source_footer(ident, topic, context, language):
    ru=language=='ru'
    lines=[routes.SOURCES_ANCHOR,'',
           '## Источники, переводы и права' if ru else '## Sources, translations and rights','']
    quotes=quotes_for(topic)
    for number, quote in enumerate(quotes,1):
        source=quote['source_url'].split('#',1)[0]
        parts=urlsplit(source)
        history=urlunsplit((parts.scheme,parts.netloc,parts.path,'action=history',''))
        lines += ['<a id="reading-source-'+str(number)+'"></a>', '']
        if ru:
            lines += [str(number)+'. **'+md_text(quote['title'])+'** — '
                      '[выбранное место статьи]('+source_url(quote)+'), '
                      '[авторы и история изменений]('+history+'). '
                      'Wikipedia contributors; [CC BY-SA 4.0]('+LICENSE+'). '
                      'Выдержка переведена с английского для LMX; технические термины сохранены. '
                      'Английский оригинал доступен по ссылке на выбранное место статьи.']
        else:
            lines += [str(number)+'. **'+md_text(quote['title'])+'** — '
                      '[cited passage]('+source_url(quote)+'), '
                      '[contributors and revision history]('+history+'). '
                      'Wikipedia contributors; [CC BY-SA 4.0]('+LICENSE+'). '
                      'Block quotations reproduce the indicated short excerpt; '
                      'the surrounding explanation is newly written.']
        lines.append('')
    if ru:
        lines += ['Новые пояснения, переводы и SVG-рисунки этой страницы подготовлены для проекта LMX '
                  'и доступны по [CC BY-SA 4.0]('+LICENSE+'). При распространении указывайте '
                  'эту страницу, перечисленные источники, лицензию и собственные изменения. '
                  'Все рисунки здесь созданы заново; изображения из чужих статей не копировались.', '']
    else:
        lines += ['The new explanations, translations and SVG illustrations on this page were created '
                  'for LMX and are available under [CC BY-SA 4.0]('+LICENSE+'). '
                  'When redistributing, credit this page and the listed sources, link the licence, '
                  'and identify your changes. All diagrams are original; no third-party images were copied.', '']
    sources=context['sources'][language]
    caption=(f'Все связанные материалы из справки ({len(sources)})' if ru else
             f'All related material retained from the reference ({len(sources)})')
    lines += ['<details>', '<summary>'+caption+'</summary>', '']
    if ru:
        lines += ['Внешние руководства, DevDocs, исходники и репозитории сохраняют собственные лицензии. '
                  'DevDocs объединяет документацию разных проектов: её условия следует смотреть '
                  'у соответствующего upstream. Приведённые ниже ссылки не переносят чужую '
                  'документацию или код под лицензию этой страницы.', '']
    else:
        lines += ['External manuals, DevDocs entries, source files and repositories retain their own '
                  'licences. DevDocs combines documentation from different projects: consult the '
                  'corresponding upstream terms. Listing a resource here does not relicense its '
                  'documentation or code.', '']
    for row in sources:
        label=' / '.join(row['labels'])
        lines.append('- ['+md_text(label)+']('+row['url']+')')
    lines += ['', '</details>', '']
    return '\n'.join(lines)


def render_topic(leaf, topic, context, taxonomy, language, connections=()):
    ident=leaf['id']
    document=reading_links.topic_document(ident,language)
    parents=reading_parents(leaf,language,taxonomy,connections)
    origins=context['origins'][language]
    nav=routes.render_parent_links(parents,origins,from_document=document,language=language)
    lines=[routes.TOP_ANCHOR,'',nav,'',routes.CONTENT_ANCHOR,'',
           '# '+leaf['title_'+language],'',topic['intro'][language].strip(),'']
    figures=topic['figures']
    quotes=quotes_for(topic)
    outputs={}

    def figure(number):
        spec=figures[number]
        name=f'{ident}-{number+1}.{language}.svg'
        outputs['html/reading/images/'+name]=render_figure(spec,language).encode()
        return ['!['+md_text(spec['title'][language])+'](images/'+name+')','',
                spec['caption'][language].strip(),'']

    for index,section in enumerate(topic['sections']):
        lines += ['## '+section['heading'][language],'',section['body'][language].strip(),'']
        for connection in topic_connections(leaf,language,taxonomy,connections):
            if connection['after_section']==index:
                lines += ['<a id="'+connection['anchor']+'"></a>','',connection['markdown'],'']
        if index < len(figures):
            lines += figure(index)
        for quote_index,quote in enumerate(quotes):
            if quote.get('after_section',min(quote_index,2))==index:
                lines += [quote_block(quote,quote_index+1,language),'']
    for number in range(3,len(figures)):
        lines += figure(number)
    lines += [source_footer(ident,topic,context,language),routes.BOTTOM_ANCHOR,'',nav,'']
    markdown='\n'.join(lines)
    routes.validate_parent_links(markdown,parents,origins,from_document=document,language=language)
    outputs[document]=markdown.encode()
    return outputs


def render_index(taxonomy, language):
    document='html/reading/index.'+language+'.md'
    title='Занимательное чтение' if language=='ru' else 'Reading for the Curious'
    parents=[{'document':'html/introduction.'+language+'.md','anchor':'',
              'label':'Введение' if language=='ru' else 'Introduction'}]
    docs=[{'document':'html/operators.'+language+'.md','anchor':'reading-index-link',
           'label':'Операторы и полная справка' if language=='ru' else 'Operators and full reference'}]
    nav=routes.render_parent_links(parents,docs,from_document=document,language=language)
    intro=('Начните с интересной задачи или выберите знакомое понятие. В каждой теме есть объяснения, '
           'рисунки и выдержки из источников. Сюда же ведут ссылки из полной справки: это одни и те же '
           'страницы, которые связывают общий рассказ с конкретными функциями.' if language=='ru' else
           'Start with an interesting problem or a familiar concept. Each topic combines explanations, '
           'diagrams and source passages. The full reference links to these very same pages, joining '
           'the broader account to specific functions.')
    lines=[routes.TOP_ANCHOR,'',nav,'',routes.CONTENT_ANCHOR,'','# '+title,'',intro,'']
    for category in taxonomy['categories']:
        lines += ['<a id="reading-'+category['id']+'"></a>','',
                  '## '+category['title_'+language],'']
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
    lines += [routes.SOURCES_ANCHOR,'',
              '## Источники и права' if language=='ru' else '## Sources and rights','',
              ('Источники, авторы и условия использования приведены в конце каждой тематической страницы. '
               'Новая структура раздела и её пояснения доступны по ' if language=='ru' else
               'Sources, contributors and reuse terms appear at the end of each topic. '
               'The new organisation and explanations of this index are available under ')
              +'[CC BY-SA 4.0]('+LICENSE+').','',routes.BOTTOM_ANCHOR,'',nav,'']
    result='\n'.join(lines)
    routes.validate_parent_links(result,parents,docs,from_document=document,language=language)
    return result.encode()


def entry_pages(root,language):
    intro_path='html/introduction.'+language+'.md'
    source=(root/intro_path).read_text()
    link=routes.reader_url('html/reading/index.'+language+'.md',language,from_document=intro_path)
    caption='Занимательное чтение' if language=='ru' else 'Reading for the Curious'
    explanation=(' — понятия и механизмы: от задачи к объяснениям, рисункам и источникам.' if language=='ru'
                 else ' — concepts and mechanisms, with explanations, diagrams and source passages.')
    numbered=list(re.finditer(r'(?m)^\d+\. .+$',source))
    if not numbered:
        raise ValueError('Introduction has no numbered navigation: '+intro_path)
    old=next((match for match in numbered if 'html/reading/index.' in match[0]),None)
    if old:
        source=source[:old.start()]+source[old.end()+1:]
    numbered=list(re.finditer(r'(?m)^\d+\. .+$',source))
    last=numbered[-1]
    number=int(last[0].split('.',1)[0])
    replacement=(str(number)+'. ['+caption+']('+link+')'+explanation+'\n'
                 +str(number+1)+'.'+last[0].split('.',1)[1])
    if old:
        # The author item was already shifted by a previous generation.
        number-=1
        replacement=(str(number)+'. ['+caption+']('+link+')'+explanation+'\n'
                     +str(number+1)+'.'+last[0].split('.',1)[1])
    source=source[:last.start()]+replacement+source[last.end():]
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
    for name in ('content_a.json','content_b.json'):
        document=json.loads((root/INPUT/name).read_bytes())
        if document.get('schema_version') != 1:
            raise ValueError('Unsupported content schema: '+name)
        for ident,topic in document['topics'].items():
            if ident in result:
                raise ValueError('Repeated authored topic: '+ident)
            result[ident]=topic
    return result


def prepared_outputs(root):
    root=Path(root)
    taxonomy=reading_links.load_reading_topics(root/'docs/core_catalog')
    content=load_content(root)
    validate_content(taxonomy,content)
    connections=load_connections(root,taxonomy)
    records=reading_links.retained_reading_records(root,taxonomy)
    context=reading_links.collect_reading_contexts(root,records=records,taxonomy=taxonomy)
    replacements={name:text.encode() for name,text in reading_links.prepare_reading_replacements(
        root,records=records,taxonomy=taxonomy).items()}
    outputs=dict(replacements)
    outputs[CONTEXT.as_posix()]=gzip.compress(json_bytes(context),mtime=0)
    for language in ('ru','en'):
        for leaf in taxonomy['leaves']:
            outputs.update(render_topic(leaf,content[leaf['id']],context['leaves'][leaf['id']],
                                        taxonomy,language,connections))
        outputs['html/reading/index.'+language+'.md']=render_index(taxonomy,language)
        outputs.update(entry_pages(root,language))
    from reading_metadata import prepare_reading_metadata
    outputs.update(prepare_reading_metadata(root,replacements,additional_inputs=(
        'docs/core_catalog/tools/build_reading_pages.py',
        'docs/core_catalog/tools/reading_illustrations.py',
        'docs/core_catalog/reading/content_a.json',
        'docs/core_catalog/reading/content_b.json',
        'docs/core_catalog/reading/connections.json')))
    inputs=[INPUT/name for name in ('topics.json','content_a.json','content_b.json','connections.json')]
    inputs += [Path('docs/core_catalog/tools')/name for name in
               ('build_reading_pages.py','reading_links.py','reading_routes.py',
                'reading_illustrations.py','reading_metadata.py')]
    report={'format':'lmx.reading-pages.v1','base_revision':taxonomy['base_revision'],
            'status':'COMPLETE_SHARED_READING_LEAVES','counts':context['counts'],
            'topics':len(content),'languages':['en','ru'],
            'diagrams':sum(len(topic['figures']) for topic in content.values())*2,
            'source_passages':sum(len(quotes_for(topic)) for topic in content.values()),
            'reciprocal_connections':len(connections),
            'parent_link_sets_per_page':2,'dynamic_arrival_context':False,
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
    print(json.dumps({'changed_files':len(changes),'counts':report['counts'],
                      'topics':report['topics'],'diagrams':report['diagrams'],
                      'source_passages':report['source_passages']},ensure_ascii=False))
    if args.check and changes:
        raise SystemExit('Regeneration required: '+', '.join(changes[:12]))


if __name__=='__main__':
    main()
