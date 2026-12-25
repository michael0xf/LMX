#!/usr/bin/env python3
"""Validate the published shared reading tree and every incoming method link."""
from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import gzip
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import parse_qs, unquote, urlsplit
import xml.etree.ElementTree as ET

import build_reading_pages as build
import reading_links
import reading_routes as routes
from reading_teasers import (TEASERS, PROTOTYPE_ROOT, image_name as teaser_name,
                            source_name as teaser_source, load_index_prototype, validate_teaser)


ROOT = Path(__file__).resolve().parents[3]
_READER_LINK = re.compile(r"(?<!!)\[(?:\\.|[^\]\\])*\]\(([^\s()]*[?&]doc=[^\s()]*)\)")
_IMAGE = re.compile(r"!\[(?:\\.|[^\]\\])*\]\(([^\s()]+\.svg)\)")


@lru_cache(maxsize=1)
def _art_items():
    manifest = json.loads((ROOT / build.INPUT / 'art/manifest.json').read_bytes())
    return {row['id']: row for row in manifest['creatures']}


def _navigation_regions(markdown):
    positions = [markdown.index(marker) for marker in (
        routes.TOP_ANCHOR, routes.CONTENT_ANCHOR, routes.BOTTOM_ANCHOR, routes.SOURCES_ANCHOR)]
    if positions != sorted(positions):
        raise ValueError("Reading content, notices and navigation are out of order")
    return (markdown[positions[1] + len(routes.CONTENT_ANCHOR):positions[2]],
            markdown[positions[3] + len(routes.SOURCES_ANCHOR):])


def validate_quote_paragraphs(markdown, topic, language):
    """Check the actual output rather than repeating the quote renderer."""
    body, _footer = _navigation_regions(markdown)
    checked = 0
    for number, quote in enumerate(build.quotes_for(topic), 1):
        marker = '<a id="reading-quote-' + str(number) + '"></a>'
        if body.count(marker) != 1:
            raise ValueError("Missing or duplicated quotation anchor: " + marker)
        remaining=body.split(marker, 1)[1].strip().split('\n\n')
        explanation=quote.get('explanation')
        if not explanation and quote.get(language+'_context'):
            context=quote[language+'_context'].strip().split('\n\n')
            if remaining[:len(context)] != context:
                raise ValueError('Source context has changed: '+str(number))
            remaining=remaining[len(context):]
        passage=explanation[language] if explanation else quote[language]
        for expected in passage.strip().split('\n\n'):
            block=remaining.pop(0) if remaining else ''
            if not explanation:
                if not all(line.startswith('> ') for line in block.splitlines()):
                    raise ValueError('Missing quotation markup: '+str(number))
                block='\n'.join(line[2:] for line in block.splitlines())
            match=re.match(r'^\[([^\]\n]+)\]\('+re.escape(build.source_url(quote))+r'\)', block)
            if not match:
                raise ValueError('Passage lacks its immediate source link: '+str(number))
            if match[1]+block[match.end():] != expected:
                raise ValueError('Inline link changed the source passage: '+str(number))
            checked += 1
    return checked


def validate_source_footer(markdown, context, language):
    """Every displayed source URL and all its labels remain in the footer."""
    body, footer = _navigation_regions(markdown)
    if build.LICENSE in body or "Wikipedia contributors:" in body:
        raise ValueError("Licensing notices escaped the source footer")
    if build.LICENSE not in footer:
        raise ValueError("Reading page lacks its reuse notice in the footer")
    footer_lines = set(footer.splitlines())
    visible_sources=[source for source in context["sources"][language]
                     if not build.is_adapter_source_url(source["url"])]
    for source in visible_sources:
        label = build.md_text(build.related_material_label(source))
        if "- [" + label + "](" + source["url"] + ")" not in footer_lines:
            raise ValueError("Retained source URL or label is missing from the footer: " + source["url"])
    related=build.related_materials(context,language)
    if not markdown.startswith(related) or markdown.count(related)!=2:
        raise ValueError("Related materials must appear in full at both ends")
    if footer.index(build.LICENSE) < footer.rindex('</details>'):
        raise ValueError("Rights notices must follow all related-material links")
    if markdown.count(build.page_notice(language))!=1 or not markdown.rstrip().endswith(build.page_notice(language)):
        raise ValueError("The single page notice must follow the complete source list")
    for href in re.findall(r"(?<!!)\[[^\n]*?\]\(([^\s()]+)\)", markdown):
        if build.is_adapter_source_url(href):
            raise ValueError("Adapter source link escaped into a reading page: " + href)
    return len(visible_sources)


def reader_targets(markdown, document):
    """Check language routing and return Markdown targets for one batched check."""
    targets = []
    for href in sorted(set(_READER_LINK.findall(markdown))):
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc:
            continue
        route = posixpath.normpath(posixpath.join(posixpath.dirname(document), parsed.path))
        if route != "html/read.html":
            raise ValueError("Reading link misses the canonical reader: " + document + " -> " + href)
        query = parse_qs(parsed.query)
        if len(query.get("doc", [])) != 1 or query.get("lang") not in (["ru"], ["en"]):
            raise ValueError("Reading link has ambiguous document or language: " + href)
        target, language = query["doc"][0], query["lang"][0]
        # reader.js documentUrl retains old html-relative bookmarks. They
        # occur in the pre-existing introduction, alongside the new canonical
        # repository paths, and must not be mistaken for broken root paths.
        if target.startswith(("./", "../")):
            target = posixpath.normpath(posixpath.join("html", target))
        elif "ref" not in query and (target.startswith("operators/") or re.fullmatch(
                r"(?:index|language|commander|agents|microservice|introduction|catalog|patterns|examples|operators|LMX_semantics|LMX_grammar|LMX_semantics_guide)\.(?:en|ru)\.md",
                target, re.I)):
            target = "html/" + target
        if not target.endswith(".md"):
            continue  # Preserved C/LMX source-viewer links keep their existing contract.
        routes.repository_document(target)
        if target.endswith((".ru.md", ".en.md")) and not target.endswith("." + language + ".md"):
            raise ValueError("Reading link points to the wrong language edition: " + href)
        targets.append({"document": target, "anchor": unquote(parsed.fragment), "label": target})
    return targets


def validate_introduction(markdown, language):
    items = re.findall(r"(?m)^([0-9]+)\. (.+)$", markdown)
    selected = [index for index, (_number, text) in enumerate(items)
                if "html/reading/index." in text]
    expected = next((i + 1 for i, (_, text) in enumerate(items) if "](operators.html?" in text),
                    len(items) - 2)
    if selected != [expected]:
        raise ValueError("Expected one reading link immediately after the language operators")
    link = routes.reader_url("html/reading/index." + language + ".md", language,
                             from_document="html/index." + language + ".md")
    if "](" + link + ")" not in items[expected][1]:
        raise ValueError("Project index reading link uses the wrong language or document")
    numbers = [int(number) for number, _text in items]
    if numbers != list(range(numbers[0], numbers[0] + len(numbers))):
        raise ValueError("Project index navigation numbering has gaps or duplicates")
    return 1


def validate_art_svg(svg, name, *, teaser=False, index_prototype=False):
    """Inspect the saved SVG's actual text and image attributes, offline."""
    namespace = "{http://www.w3.org/2000/svg}"
    width, height = float(svg.get('width')), float(svg.get('height'))
    if list(map(float, svg.get('viewBox').split())) != [0, 0, width, height]:
        raise ValueError('SVG display size scales its native lettering: '+name)
    background=svg.find(namespace+'rect')
    if background is None or background.get('fill')!='#7ca5ca':
        raise ValueError('Illustration does not use the approved canvas colour: '+name)
    creatures=[]
    creature_boxes=[]
    for node in svg.iter(namespace+'image'):
        ident, collection=node.get('data-creature-id'),node.get('data-collection')
        if not ident or not collection or not node.get('href','').startswith('data:image/png;base64,'):
            raise ValueError('Illustration has an unaccounted or remote image: '+name)
        x,y,w,h=(float(node.get(key)) for key in ('x','y','width','height'))
        if x<0 or y<0 or x+w>width+.01 or y+h>height+.01 or not 20<=h<=36:
            raise ValueError('Creature is clipped or no longer small: '+name)
        creatures.append((ident,collection))
        creature_boxes.append((x,y,x+w,y+h))
    collection_counts=Counter(collection for _,collection in creatures)
    if (not 2<=len(creatures)<=7 or len({ident for ident,_ in creatures})!=len(creatures)
            or len(collection_counts)<2):
        raise ValueError('Art selection repeats an item or does not mix collections: '+name)
    if any(collection=='animal-pack-redux' or re.search(r'(?:bunny|rabbit|animal)', ident)
           for ident,collection in creatures):
        raise ValueError('An animal remains in the space-themed artwork: '+name)
    bank = _art_items()
    if any(ident not in bank or bank[ident]['collection'] != collection for ident,collection in creatures):
        raise ValueError('An illustration uses an unknown or misattributed decoration: '+name)
    if sum(bank[ident]['kind'] in {'alien', 'visitor', 'slime'} for ident,_ in creatures) < 2:
        raise ValueError('An illustration needs at least two small characters among its planets: '+name)

    def overlaps(a,b):
        return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]

    if any(overlaps(a,b) for i,a in enumerate(creature_boxes) for b in creature_boxes[i+1:]):
        raise ValueError('Creatures overlap each other: '+name)
    text_nodes=list(svg.iter(namespace+'text'))
    if teaser:
        if text_nodes:
            raise ValueError('Index teaser has a visible caption: '+name)
        return {'creatures':creatures,'width':width,'height':height}
    meta=svg.find(namespace+"metadata[@id='reading-art-layout']")
    provenance=svg.find(namespace+"metadata[@id='reading-art-provenance']")
    if meta is None or provenance is None:
        raise ValueError('Illustration lacks its layout or font provenance: '+name)
    report=json.loads(meta.text)
    rights=json.loads(provenance.text)
    body_size, title_size = (28, 36) if index_prototype else (21, 27)
    specimen_minimum = 42 if index_prototype else 31.5
    if not index_prototype and (report.get('schema') != 2
            or report.get('style') != 'cartoon-fixed-type-v2'
            or svg.get('data-reading-style') != 'cartoon-fixed-type-v2'
            or report.get('authored_scale') != .75
            or report.get('body_size') != body_size or report.get('title_size') != title_size):
        raise ValueError('Topic illustration lacks its compact layout contract: '+name)
    if report['clipped'] or report['overlaps'] or report['text_scale']!=1:
        raise ValueError('Illustration reports clipped, overlapping or scaled labels: '+name)
    if (report['creature_count']!=len(creatures)
            or [(row['id'],row['collection']) for row in report['creatures']]!=creatures):
        raise ValueError('Creature metadata differs from the actual drawing: '+name)
    labels={row['id']:row for row in report['labels']}
    panels = {}
    panel_colors = {}
    for node in svg.iter():
        ident = node.get('data-shape-id')
        if not ident:
            continue
        if node.tag == namespace+'rect':
            x, y, w, h = (float(node.get(key)) for key in ('x', 'y', 'width', 'height'))
            panels[ident] = ('rect', (x, y, x+w, y+h))
            panel_colors[ident] = node.get('fill')
        elif node.tag == namespace+'circle':
            x, y, radius = (float(node.get(key)) for key in ('cx', 'cy', 'r'))
            panels[ident] = ('circle', (x-radius, y-radius, x+radius, y+radius))
    actual_sizes={float(node.get('font-size')) for node in text_nodes}
    if len(text_nodes)!=len(labels) or actual_sizes!=set(report['text_sizes']):
        raise ValueError('Illustration lettering disagrees with its size record: '+name)
    label_boxes=[]
    for node in text_nodes:
        box=tuple(map(float,node.get('data-box').split(',')))
        label=labels[node.get('data-label-id')]
        role=node.get('data-text-role')
        size=float(node.get('font-size'))
        if (role!=label.get('role') or size!=label['size']
                or role not in ('title','body','specimen','annotation')
                or (role=='title' and size!=title_size)
                or (role in ('body','annotation') and size!=body_size)
                or (role=='specimen' and size<specimen_minimum)):
            raise ValueError('Title, body label or teaching specimen has the wrong fixed size: '+name)
        if (box[0]<-.01 or box[1]<-.01 or box[2]>width+.01 or box[3]>height+.01
                or node.get('fill')!=label['color']
                or node.get('data-background')!=label['background']):
            raise ValueError('A text label is clipped or disagrees with its colour record: '+name)
        if any(overlaps(box,creature_box) for creature_box in creature_boxes):
            raise ValueError('A creature covers a label: '+name)
        if not index_prototype and label.get('container') is not None:
            container = tuple(label['container_box'])
            actual_container = tuple(map(float, node.get('data-container-box', '').split(',')))
            panel = panels.get(str(label['container']))
            if (len(container) != 4 or len(actual_container) != 4 or panel is None
                    or any(abs(a-b) > .02 for a,b in zip(actual_container, container))
                    or any(abs(a-b) > .02 for a,b in zip(actual_container, panel[1]))
                    or node.get('data-container-type') != panel[0]
                    or label.get('container_type') != panel[0]
                    or node.get('data-container-id') != str(label['container'])
                    or box[0] < container[0]-.01 or box[1] < container[1]-.01
                    or box[2] > container[2]+.01 or box[3] > container[3]+.01):
                raise ValueError('A complete label spills out of its panel: '+name)
        if role == 'annotation':
            ids = node.get('data-annotation-shapes', '').split()
            reason = node.get('data-annotation-reason')
            if (len(ids) < 2 or len(ids) != len(set(ids))
                    or ids != label.get('annotation_shapes')
                    or not reason or reason != label.get('annotation_reason')
                    or any(ident not in panels or panels[ident][0] != 'rect' for ident in ids)
                    or any(panel_colors.get(ident) != label['background'] for ident in ids)):
                raise ValueError('A wide annotation lacks its actual highlighted cells: '+name)
            cells = sorted((panels[ident][1] for ident in ids), key=lambda value: value[0])
            band = (cells[0][0], cells[0][1], cells[-1][2], cells[0][3])
            if (any(abs(cell[1]-band[1]) > .02 or abs(cell[3]-band[3]) > .02 for cell in cells)
                    or any(right[0]-left[2] > min(left[2]-left[0], right[2]-right[0])*.25
                           for left,right in zip(cells,cells[1:]))
                    or box[0] < band[0]-.02 or box[1] < band[1]-.02
                    or box[2] > band[2]+.02 or box[3] > band[3]+.02):
                raise ValueError('A wide annotation spills out of its highlighted band: '+name)
        label_boxes.append(box)
    if any(overlaps(a,b) for i,a in enumerate(label_boxes) for b in label_boxes[i+1:]):
        raise ValueError('Two labels overlap: '+name)
    if not rights.get('fonts') or any(not row.get('license_text') for row in rights['fonts']):
        raise ValueError('Standalone font subsets lack their licence text: '+name)
    from reading_art_typography import font_provenance
    styles = '\n'.join(node.text or '' for node in svg.iter(namespace+'style'))
    embedded_fonts = tuple(key for key, family in (('cartoon', 'LMXCartoon-'), ('symbols', 'LMXSymbols-'))
                           if '@font-face{font-family:"'+family in styles)
    if rights['fonts'] != font_provenance(embedded_fonts):
        raise ValueError('Font licences differ from the subsets actually embedded: '+name)
    if not any('data:font/woff;base64,' in (node.text or '') for node in svg.iter(namespace+'style')):
        raise ValueError('Illustration depends on a viewer-installed font: '+name)
    return {'creatures':creatures,'width':width,'height':height,'labels':len(labels)}


def _svg(project, document, topic, *, art_reports=None):
    source = (project / document).read_text(encoding="utf-8")
    paths = []
    for href in _IMAGE.findall(source):
        name = posixpath.normpath(posixpath.join(posixpath.dirname(document), href))
        if not name.startswith("html/reading/images/"):
            raise ValueError("Reading diagram points outside its image directory: " + href)
        svg = ET.fromstring((project / name).read_bytes())
        namespace = "{http://www.w3.org/2000/svg}"
        if svg.tag != namespace + "svg" or not svg.get("viewBox"):
            raise ValueError("Reading diagram is not a standalone SVG: " + name)
        if not svg.findtext(namespace + "title") or not svg.findtext(namespace + "desc"):
            raise ValueError("Reading diagram lacks a title or text description: " + name)
        report=validate_art_svg(svg,name)
        if art_reports is not None:
            art_reports[name]=report
        paths.append(name)
    if len(paths) != len(topic["figures"]) or len(paths) != len(set(paths)):
        raise ValueError("Reading page lost or duplicated a teaching diagram: " + document)
    return paths


def validate_reading_pages(project_root, *, expected_topics=71, expected_origins=133024):
    """Prove that both documentation views and the hierarchy share the leaves."""
    project = Path(project_root).resolve()
    taxonomy = reading_links.load_reading_topics(project / "docs/core_catalog")
    if taxonomy is None or len(taxonomy["_leaves"]) != expected_topics:
        raise ValueError("Unexpected number of reading topics")
    if (project / build.NAVIGATION_TITLES).read_bytes() != build.render_navigation_titles(taxonomy):
        raise ValueError("Reader navigation aliases do not resolve to the current reading titles")
    content = build.load_content(project)
    build.validate_content(taxonomy, content, project)
    connections = build.load_connections(project, taxonomy, content)
    context = json.loads(gzip.decompress((project / build.CONTEXT).read_bytes()))
    if context.get("format") != reading_links.CONTEXT_FORMAT or set(context["leaves"]) != set(taxonomy["_leaves"]):
        raise ValueError("Reading context does not cover the complete taxonomy")

    # Use the retained method identities to verify every actual block, including
    # indented compact cards and their canonical/legacy method-anchor aliases.
    records = reading_links.retained_reading_records(project, taxonomy)
    _pages, rows = reading_links._reading_rows(project, records)
    incoming = {}
    origins = []
    for ident, leaf_context in context["leaves"].items():
        for language in ("en", "ru"):
            for origin in leaf_context["origins"][language]:
                key = (language, origin["document"], origin["anchor"])
                if key in incoming:
                    raise ValueError("A documentation origin is duplicated across reading leaves: " + repr(key))
                incoming[key] = (ident, origin)
                origins.append(origin)
    actual = set()
    for row in rows:
        if row["text"].startswith(reading_links._OLD_PREFIXES):
            raise ValueError("A former external reading block remains: " + row["document"] + "#" + row["anchor"])
        key = (row["language"], row["document"], row["anchor"])
        if key not in incoming:
            raise ValueError("An incoming reading link has no static backlink: " + repr(key))
        ident, origin = incoming[key]
        if ident != row["record"]["reading_topic"]["id"] or origin["label"] != row["record"]["symbol"]:
            raise ValueError("An incoming method belongs to a different reading leaf: " + repr(key))
        actual.add(key)
    if actual != set(incoming) or len(actual) != expected_origins:
        raise ValueError("Reading origins do not match all published incoming blocks")
    if context["counts"]["blocks"] != len(rows) or context["counts"]["unresolved"] != 0:
        raise ValueError("Reading context counts disagree with the actual documentation")

    checked = Counter(documentation_origins=len(actual), full_help_blocks=sum(not row["compact"] for row in rows),
                      compact_blocks=sum(row["compact"] for row in rows))
    targets = list(origins)
    all_images = set()
    art_reports = {}
    teaser_paths = set()
    directed_edges = set()
    for language in ("en", "ru"):
        index_document = "html/reading/index." + language + ".md"
        index = (project / index_document).read_text(encoding="utf-8")
        index_parents = [{"document": "html/index." + language + ".md", "anchor": "",
                          "label": "Документы проекта LMX" if language == "ru" else "Project documents LMX"}]
        index_docs = [{"document": "html/operators." + language + ".md", "anchor": "reading-index-link",
                       "label": "Операторы и полная справка" if language == "ru" else "Operators and full reference"}]
        routes.validate_parent_links(index, index_parents, index_docs, from_document=index_document, language=language)
        targets += index_parents + index_docs + reader_targets(index, index_document)
        index_body, index_footer = _navigation_regions(index)
        if build.LICENSE in index_body or build.LICENSE not in index_footer:
            raise ValueError("Hierarchy licensing notices are not confined to its footer")
        if build.collection_credits(language) not in index_footer:
            raise ValueError('Collection bookmarks or font licences are missing from the final footer')
        if not index.rstrip().endswith(build.page_notice(language)):
            raise ValueError('The index has content after its final rights notice')
        expected_teasers=['images/'+teaser_name(row['id'],language) for row in taxonomy['categories']
                         if row['id'] in TEASERS]
        if _IMAGE.findall(index_body)!=expected_teasers:
            raise ValueError('The reading index lost or repeated a category teaser')
        for category in taxonomy['categories']:
            if category['id'] not in TEASERS:
                continue
            href = 'images/' + teaser_name(category['id'], language)
            name='html/reading/'+href
            if name not in teaser_paths:
                source=(PROTOTYPE_ROOT/teaser_source(category['id'], language)).as_posix()
                original=load_index_prototype(project,category['id'],language)
                exact=validate_teaser((project/name).read_bytes(),original,category['id'],language)
                report=validate_art_svg(ET.fromstring(original),source,index_prototype=True)
                art_reports[name]={**report,**exact,'labels':0}
                teaser_paths.add(name)
        hierarchy = []
        for href in _READER_LINK.findall(index_body):
            query = parse_qs(urlsplit(href).query)
            target = query.get("doc", [""])[0]
            if target.startswith("html/reading/") and target != index_document:
                hierarchy.append(target)
        wanted = [reading_links.topic_document(ident, language) for ident in taxonomy["_leaves"]]
        if Counter(hierarchy) != Counter(wanted):
            raise ValueError("Reading hierarchy does not link once to every shared leaf: " + language)
        checked["hierarchy_leaf_links"] += len(hierarchy)

        intro_document = "html/index." + language + ".md"
        intro = (project / intro_document).read_text(encoding="utf-8")
        checked["reading_introduction_items"] += validate_introduction(intro, language)
        targets += reader_targets(intro, intro_document)
        operator_document = "html/operators." + language + ".md"
        operator_index = (project / operator_document).read_text(encoding="utf-8")
        if operator_index.count('<a id="reading-index-link"></a>') != 1:
            raise ValueError("Operator reference index lacks its reading entry anchor")
        operator_entry = operator_index.split('<a id="reading-index-link"></a>', 1)[1].lstrip().splitlines()[0]
        index_url = routes.reader_url(index_document, language, from_document=operator_document)
        if "](" + index_url + ")" not in operator_entry:
            raise ValueError("Operator reference index does not lead to its localized reading hierarchy")
        targets += reader_targets(operator_index, operator_document)

        for ident, leaf in taxonomy["_leaves"].items():
            document = reading_links.topic_document(ident, language)
            markdown = (project / document).read_text(encoding="utf-8")
            leaf_context = context["leaves"][ident]
            parents = build.reading_parents(leaf, language, taxonomy, connections)
            result = routes.validate_parent_links(markdown, parents, leaf_context["origins"][language],
                                                   from_document=document, language=language)
            targets += parents + reader_targets(markdown, document)
            checked["leaf_pages"] += 1
            checked["reading_navigation_copies"] += result["reading_copies"]
            checked["documentation_navigation_copies"] += result["documentation_copies"]
            checked["documentation_backlinks"] += result["documentation_parents"] * result["documentation_copies"]
            checked["reading_backlinks"] += result["reading_parents"] * result["reading_copies"]
            displayed = validate_source_footer(markdown, leaf_context, language)
            retained = len(leaf_context["sources"][language])
            checked["displayed_related_source_urls"] += displayed
            checked["retained_source_urls"] += retained
            checked["hidden_adapter_source_urls"] += retained - displayed
            checked["quote_paragraphs_with_immediate_sources"] += validate_quote_paragraphs(markdown, content[ident], language)
            for example in content[ident].get('examples', ()):
                marker='<a id="reading-example-'+example['id']+'"></a>'
                if markdown.count(marker)!=1 or '\n```lmx\n'+example['code'].strip('\n')+'\n```' not in markdown:
                    raise ValueError('A short LMX example is missing or altered: '+document)
                checked['lmx_example_blocks'] += 1
            images = _svg(project, document, content[ident], art_reports=art_reports)
            if all_images.intersection(images):
                raise ValueError("Different leaf editions unexpectedly share an image path")
            all_images.update(images)
            body, _footer = _navigation_regions(markdown)
            for connection in build.topic_connections(leaf, language, taxonomy, connections):
                marker = '<a id="' + connection["anchor"] + '"></a>'
                if body.count(marker) != 1:
                    raise ValueError("Missing or duplicated peer connection anchor: " + document + "#" + connection["anchor"])
                expected = routes.reader_url(reading_links.topic_document(connection["target"], language),
                                              language, "reading-content", from_document=document)
                after = body[body.index(marker) + len(marker):].lstrip().splitlines()[0]
                if "](" + expected + ")" not in after:
                    raise ValueError("Peer connection does not lead directly to its reciprocal topic: " + document)
                section = content[ident]["sections"][connection["after_section"]]["heading"][language]
                start = body.index("## " + section + "\n")
                end = body.find("\n## ", start + 4)
                if end < 0:
                    end = len(body)
                if not start < body.index(marker) < end:
                    raise ValueError("Peer connection is detached from its explanation section: " + document)
                directed_edges.add((language, ident, connection["target"]))
    expected_edges = {(language, source, target) for edge in connections for language in ("en", "ru")
                      for source, target in ((edge["a"], edge["b"]), (edge["b"], edge["a"]))}
    if directed_edges != expected_edges:
        raise ValueError("Reading peer connections are not reciprocal in both languages")
    checked["reciprocal_connections"] = len(connections)
    checked["directed_peer_links"] = len(directed_edges)
    checked["cross_category_connections"] = sum(
        taxonomy["_leaves"][edge["a"]]["category"] != taxonomy["_leaves"][edge["b"]]["category"]
        for edge in connections)
    if len(taxonomy["categories"]) > 1 and not checked["cross_category_connections"]:
        raise ValueError("The reading tree has no connection between subject categories")
    checked["svg_diagrams"] = len(all_images)
    checked['index_teasers']=len(teaser_paths)
    checked['exact_half_size_topic_previews']=len(teaser_paths)
    checked['small_creatures']=sum(len(row['creatures']) for row in art_reports.values())
    checked['fixed_size_text_labels']=sum(row.get('labels',0) for row in art_reports.values())
    for name in all_images:
        if name.endswith('.ru.svg'):
            other=name[:-7]+'.en.svg'
            if art_reports[name]['creatures']!=art_reports[other]['creatures']:
                raise ValueError('The two language editions use different creatures: '+name)
    for ident in taxonomy['_leaves']:
        used = [creature for number in range(1, len(content[ident]['figures'])+1)
                for creature,_collection in art_reports[f'html/reading/images/{ident}-{number}.en.svg']['creatures']]
        if len(used) != len(set(used)):
            raise ValueError('A small character repeats within one reading topic: '+ident)
    individual_uses = Counter(creature for name in all_images if name.endswith('.en.svg')
                              for creature,_collection in art_reports[name]['creatures'])
    if set(individual_uses) != set(_art_items()):
        raise ValueError('The reading pages do not use the complete space-art bank')
    checked['distinct_space_decorations'] = len(individual_uses)
    checked['minimum_uses_per_decoration'] = min(individual_uses.values())
    checked['maximum_uses_per_decoration'] = max(individual_uses.values())
    counts=Counter(len(art_reports[name]['creatures']) for name in all_images)
    if set(counts)!={2,3,4,5,6,7} or max(counts.values())-min(counts.values())>2:
        raise ValueError('Creature counts are not distributed evenly across the topic diagrams')
    # This is intentionally one global call. It caches each large reference
    # page once while checking all 133,024 direct parents plus peer targets.
    checked["unique_target_anchors_checked"] = routes.validate_origin_targets(project, targets)
    return {"status": "SHARED_READING_TREE_PASS", **dict(checked), "topics": len(taxonomy["_leaves"]),
            "languages": ["en", "ru"], "origin_target_validation_passes": 1,
            "missing_origins": 0, "missing_sources": 0}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    print(json.dumps(validate_reading_pages(args.root), ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
