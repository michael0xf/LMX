"""Check the reading tree's entry points, source proximity and static parents."""
from pathlib import Path
import re
import tempfile
import unittest

import build_reading_pages as build
import reading_links
import reading_routes as routes
import validate_reading_pages as validation


def checked_quote():
    return {
        "en": "First exact excerpt.\n\nSecond exact excerpt.",
        "ru": "Первый переведённый абзац о memory.\n\nВторой переведённый абзац о memory.",
        "source_url": "https://en.wikipedia.org/wiki/Memory_management#Allocation",
        "revision_url": "https://en.wikipedia.org/w/index.php?title=Memory_management&oldid=123",
        "section_anchor": "Allocation",
        "section_title": "Allocation",
        "title": "Memory management",
        "license": "CC-BY-SA-4.0",
        "checked_at": "2026-12-15",
        "after_section": 0,
    }


def small_tree():
    taxonomy = reading_links.validate_reading_topics({
        "schema_version": 1,
        "categories": [{"id": "systems", "title_en": "Systems", "title_ru": "Программы"}],
        "subcategories": [{"id": "runtime", "title_en": "Execution", "title_ru": "Исполнение"}],
        "leaves": [{"id": "memory", "title_en": "How memory is allocated", "title_ru": "Как выделяется memory",
                    "category": "systems", "subcategory": "runtime"}],
        "source_topic_to_leaf": {"memory": "memory"}, "component_to_leaf": {"demo:library": "memory"},
    })
    figure = {"kind": "pipeline", "variant": "allocation", "title": {"en": "Allocation", "ru": "Allocation"},
              "labels": {"en": ["Request", "Block"], "ru": ["Запрос", "Блок"]},
              "caption": {"en": "A request receives a block.", "ru": "Запрос получает блок."}}
    topic = {"intro": {"en": "A simple memory explanation.", "ru": "Короткое объяснение memory."},
             "sections": [{"heading": {"en": "Part " + str(n), "ru": "Часть " + str(n)},
                           "body": {"en": "Connected explanation.", "ru": "Связное объяснение."}}
                          for n in (1, 2, 3)],
             "figures": [figure, {**figure, "variant": "release"}], "quotes": [checked_quote()]}
    context = {"origins": {}, "sources": {}}
    for language in ("en", "ru"):
        suffix = ".ru" if language == "ru" else ""
        context["origins"][language] = [
            {"document": "docs/core_catalog/bindings/help/demo" + suffix + ".md",
             "anchor": "method-capi_" + str(n), "label": "method_" + str(n),
             "document_label": "demo — reference"} for n in range(8)]
        context["sources"][language] = [
            {"url": "https://devdocs.io/c/memory", "labels": ["C memory", "Memory reference"]},
            {"url": "../read.html?doc=vendor%2Fmemory.h&lang=" + language + "#line-7",
             "labels": ["Original C source"]}]
    return taxonomy, topic, context


class ReadingEntryTests(unittest.TestCase):
    def test_reading_is_penultimate_in_each_introduction_and_regeneration_is_idempotent(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "html").mkdir()
            for language in ("en", "ru"):
                introduction = root / ("html/index." + language + ".md")
                operators = root / ("html/operators." + language + ".md")
                introduction.write_text("Opening prose stays unchanged.\n\n"
                                        "1. [Language](language.md)\n"
                                        "2. [Reference](operators.md)\n"
                                        "3. [Author](author.md)\n\nClosing prose.\n")
                operators.write_text("# Operators\n\nOriginal operator explanation.\n")
                first = build.entry_pages(root, language)
                text = first[introduction.relative_to(root).as_posix()].decode()
                numbered = re.findall(r"(?m)^([0-9]+)\. (.+)$", text)
                self.assertEqual([number for number, _ in numbered], ["1", "2", "3", "4"])
                self.assertIn("html/reading/index." + language + ".md&lang=" + language, numbered[-2][1])
                self.assertEqual(numbered[-1][1], "[Author](author.md)")
                self.assertEqual(text.count("html/reading/index."), 1)
                self.assertTrue(text.startswith("Opening prose stays unchanged."))
                self.assertTrue(text.endswith("Closing prose.\n"))
                self.assertIn("Занимательное чтение" if language == "ru" else "Reading for the Curious", text)
                operator_text = first[operators.relative_to(root).as_posix()].decode()
                self.assertEqual(operator_text.count('<a id="reading-index-link"></a>'), 1)
                self.assertIn("Original operator explanation.", operator_text)
                for name, data in first.items():
                    (root / name).write_bytes(data)
                self.assertEqual(build.entry_pages(root, language), first)

    def test_reading_follows_operators_with_commander_higher_in_the_list(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "html").mkdir()
            for lang in ("en", "ru"):
                intro = f"html/index.{lang}.md"
                (root / intro).write_text(f"1. [LMX Commander](read.html?doc=commander&lang={lang})\n"
                                          f"2. [API](read.html?doc=agents&lang={lang})\n"
                                          f"3. [Service](read.html?doc=microservice&lang={lang})\n"
                                          f"4. [Operators](operators.html?lang={lang})\n"
                                          "5. Book\n6. Author\n7. Repository\n")
                (root / f"html/operators.{lang}.md").write_text("# Operators\n\nOverview.\n")
                first = build.entry_pages(root, lang)[intro].decode()
                self.assertEqual(validation.validate_introduction(first, lang), 1)
                self.assertIn("\n6. Book\n7. Author\n8. Repository\n", first)
                (root / intro).write_text(first)
                self.assertEqual(build.entry_pages(root, lang)[intro].decode(), first)
                with self.assertRaises(ValueError):
                    validation.validate_introduction(first + first, lang)

    def test_local_context_precedes_quote_and_stays_outside_the_source(self):
        quote = checked_quote()
        quote.update(ru_context="О каких данных идёт речь?", en_context="Which data?")
        for language, other in (("ru", "en"), ("en", "ru")):
            text = build.quote_block(quote, 1, language)
            context = quote[language + "_context"]
            self.assertIn(context + "\n\n> [" + quote[language].split()[0], text)
            self.assertNotIn(quote[other + "_context"], text)
            self.assertEqual(text.count(context), 1)

    def test_author_note_follows_the_last_source_and_is_not_quoted(self):
        quote = checked_quote()
        quote["note"] = {"en": "A worked example.", "ru": "Разберём пример."}
        for lang, note in quote["note"].items():
            text = build.quote_block(quote, 1, lang)
            self.assertTrue(text.endswith("\n\n" + note + "\n"))
            self.assertLess(text.rindex(build.source_url(quote)), text.index(note))
            self.assertEqual(text.count(note), 1)

    def test_each_quote_paragraph_has_its_own_immediate_revision_and_section_link(self):
        quote = checked_quote()
        for language in ("en", "ru"):
            text = build.quote_block(quote, 1, language)
            url = build.source_url(quote)
            self.assertEqual(text.count("](" + url + ")"), 2)
            self.assertEqual(text.count('<a id="reading-quote-1"></a>'), 1)
            self.assertIn("oldid=123#Allocation", url)
            self.assertNotIn("перевод [", text)
            self.assertNotIn("…", text)
            for paragraph in quote[language].split("\n\n"):
                linked = "> [" + paragraph[:-1] + "](" + url + ")."
                self.assertIn(linked, text)
            self.assertNotIn("CC BY-SA", text)
            self.assertNotIn("contributors and revision history", text)

    def test_explanation_links_the_sentence_and_keeps_the_note_outside_it(self):
        quote=checked_quote()
        quote['explanation']={'ru':'В каждом кадре есть номер и адрес.', 'en':'Each frame has a number and an address.'}
        quote['note']={'ru':'Возьмём кадр 7.', 'en':'Take frame 7.'}
        text=build.quote_block(quote, 1, 'ru')
        self.assertIn('[В каждом кадре есть номер]('+build.source_url(quote)+') и адрес.', text)
        self.assertNotIn('> ', text)
        self.assertNotIn('…', text)
        self.assertNotIn(quote['ru'], text)
        self.assertTrue(text.endswith('\n\nВозьмём кадр 7.\n'))

    def test_leaf_keeps_reading_parents_twice_reference_parents_below_and_sources_at_both_ends(self):
        taxonomy, topic, context = small_tree()
        leaf = taxonomy["leaves"][0]
        for language in ("en", "ru"):
            outputs = build.render_topic(leaf, topic, context, taxonomy, language)
            document = reading_links.topic_document("memory", language)
            markdown = outputs[document].decode()
            parents = build.reading_parents(leaf, language, taxonomy)
            checked = routes.validate_parent_links(markdown, parents, context["origins"][language],
                                                   from_document=document, language=language)
            self.assertEqual(checked["documentation_parents"], 8)
            self.assertEqual(checked["reading_copies"], 2)
            self.assertEqual(checked["documentation_copies"], 1)
            self.assertEqual(markdown.count("<details>"), 3)  # One long parent set and two source lists.
            self.assertEqual(validation.validate_quote_paragraphs(markdown, topic, language), 2)
            self.assertEqual(validation.validate_source_footer(markdown, context, language), 2)
            self.assertEqual(sum(name.endswith(".svg") for name in outputs), 2)
            content = markdown.index(routes.CONTENT_ANCHOR)
            notices = markdown.index(routes.SOURCES_ANCHOR)
            footer = markdown.index(routes.BOTTOM_ANCHOR)
            self.assertLess(content, markdown.index('reading-quote-1'))
            self.assertLess(markdown.index('reading-quote-1'), footer)
            self.assertLess(footer, notices)
            self.assertLess(notices, markdown.index(build.LICENSE))
            self.assertEqual(markdown.count(build.page_notice(language)), 1)
            self.assertTrue(markdown.rstrip().endswith(build.page_notice(language)))
            self.assertTrue(markdown.startswith(build.related_materials(context, language)))
            caption = "Связанные материалы (2)" if language == "ru" else "Related materials (2)"
            self.assertEqual(markdown.count("<summary>" + caption + "</summary>"), 2)
            for origin in context["origins"][language]:
                url = routes.reader_url(origin["document"], language, origin["anchor"], from_document=document)
                self.assertEqual(markdown.count("](" + url + ")"), 1)
            self.assertEqual(build.render_topic(leaf, topic, context, taxonomy, language), outputs)

    def test_hierarchy_links_to_the_same_localized_leaf_as_the_reference(self):
        taxonomy, _topic, _context = small_tree()
        for language in ("en", "ru"):
            index = "html/reading/index." + language + ".md"
            text = build.render_index(taxonomy, language).decode()
            leaf = reading_links.topic_document("memory", language)
            self.assertEqual(text.count("](" + routes.reader_url(leaf, language, from_document=index) + ")"), 1)
            self.assertIn('<a id="reading-systems-runtime"></a>', text)
            targets = validation.reader_targets(text, index)
            self.assertIn({"document": leaf, "anchor": "", "label": leaf}, targets)
            with self.assertRaisesRegex(ValueError, "wrong language edition"):
                validation.reader_targets(text.replace(leaf + "&lang=" + language,
                                                       leaf + "&lang=" + ("ru" if language == "en" else "en")), index)

    def test_reading_hides_adapter_sources_but_preserves_articles_and_provenance(self):
        taxonomy, topic, context = small_tree()
        for language in ("en", "ru"):
            adapter = ("../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2"
                       "&lang=" + language + "#line-7")
            article = "https://wiki.libsdl.org/SDL3/SDL_GetGPUDeviceDriver"
            context["sources"][language] += [
                {"url": adapter, "labels": ["LMX adapter: crypto.monocypher"]},
                {"url": article, "labels": ["GPU adapter selection"]}]
            document = reading_links.topic_document("memory", language)
            markdown = build.render_topic(taxonomy["leaves"][0], topic, context,
                                          taxonomy, language)[document].decode()
            self.assertNotIn(adapter, markdown)
            self.assertEqual(markdown.count("](" + article + ")"), 2)
            self.assertEqual(validation.validate_source_footer(markdown, context, language), 3)
            self.assertEqual(len(context["sources"][language]), 4)
            leaked = markdown.replace(routes.BOTTOM_ANCHOR,
                                      "[Declaration](" + adapter + ")\n\n" + routes.BOTTOM_ANCHOR)
            with self.assertRaisesRegex(ValueError, "Adapter source link escaped"):
                validation.validate_source_footer(leaked, context, language)

    def test_existing_html_relative_reader_bookmarks_keep_their_actual_targets(self):
        text = "[Types](read.html?doc=operators%2Ftypes.en.md&lang=en)"
        self.assertEqual(validation.reader_targets(text, "html/index.en.md"), [
            {"document": "html/operators/types.en.md", "anchor": "", "label": "html/operators/types.en.md"}])
        text = "[Types](read.html?doc=operators%2Ftypes.en.md&lang=en&ref=pinned)"
        self.assertEqual(validation.reader_targets(text, "html/index.en.md")[0]["document"],
                         "operators/types.en.md")

    def test_peer_connections_are_reciprocal_and_both_parent_sets_include_the_exact_source_anchor(self):
        taxonomy, topic, context = small_tree()
        taxonomy["leaves"].append({"id": "hashing", "title_en": "How hashing groups values",
                                   "title_ru": "Как hashing группирует значения", "category": "systems",
                                   "subcategory": "runtime"})
        taxonomy = reading_links.validate_reading_topics(taxonomy)
        edge = {"a": "memory", "b": "hashing", "a_section": 0, "b_section": 2,
                "a_note": {"en": "An address may select a [hash bucket].", "ru": "Адрес помогает выбрать [hash bucket]."},
                "b_note": {"en": "A bucket requires [memory allocation].", "ru": "Для bucket нужна [memory allocation]."}}
        for language in ("en", "ru"):
            for source, target in (("memory", "hashing"), ("hashing", "memory")):
                leaf = taxonomy["_leaves"][source]
                document = reading_links.topic_document(source, language)
                markdown = build.render_topic(leaf, topic, context, taxonomy, language, [edge])[document].decode()
                link = routes.reader_url(reading_links.topic_document(target, language), language, "reading-content",
                                         from_document=document)
                marker = '<a id="reading-connection-' + target + '"></a>'
                self.assertEqual(markdown.count(marker), 1)
                self.assertIn("](" + link + ")", markdown)
                peer = {"document": reading_links.topic_document(target, language),
                        "anchor": "reading-connection-" + source,
                        "label": taxonomy["_leaves"][target]["title_" + language]}
                parents = build.reading_parents(leaf, language, taxonomy, [edge])
                self.assertIn(peer, parents)
                routes.validate_parent_links(markdown, parents, context["origins"][language],
                                               from_document=document, language=language)
                backlink = routes.reader_url(peer["document"], language, peer["anchor"], from_document=document)
                self.assertEqual(markdown.count("](" + backlink + ")"), 2)
                body, _footer = validation._navigation_regions(markdown)
                part = edge["a_section"] if source == edge["a"] else edge["b_section"]
                heading = "## " + topic["sections"][part]["heading"][language]
                self.assertLess(body.index(heading), body.index(marker))

    def test_validator_detects_a_lost_footer_source_and_a_moved_paragraph_citation(self):
        taxonomy, topic, context = small_tree()
        document = reading_links.topic_document("memory", "ru")
        markdown = build.render_topic(taxonomy["leaves"][0], topic, context, taxonomy, "ru")[document].decode()
        missing_source = markdown.replace("https://devdocs.io/c/memory", "https://example.test/different")
        with self.assertRaisesRegex(ValueError, "missing from the footer"):
            validation.validate_source_footer(missing_source, context, "ru")
        moved = markdown.replace("> [", "> Unrelated words [", 1)
        with self.assertRaisesRegex(ValueError, "immediate source link"):
            validation.validate_quote_paragraphs(moved, topic, "ru")


if __name__ == "__main__":
    unittest.main()
