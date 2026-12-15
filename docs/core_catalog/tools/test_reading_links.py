"""Check routing, complete source retention and repeatable reference conversion."""
import gzip
import hashlib
import json
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

import method_help
import reading_links as reading


def taxonomy():
    return reading.validate_reading_topics({
        "schema_version": 1,
        "leaves": [
            {"id": "memory", "title_ru": "Как программа выделяет память",
             "title_en": "How programs allocate memory"},
            {"id": "games", "title_ru": "Как игра строит карту из плиток",
             "title_en": "How a game builds a map from tiles"}],
        "source_topic_to_leaf": {"allocation": "memory", "tile_map": "games"},
        "component_to_leaf": {"demo:library": "memory"}})


def record(ident="allocate"):
    return {
        "id": "capi_" + ident, "component": "demo:library", "symbol": "demo\\" + ident,
        "help_file": "bindings/help/demo_library.md", "help_anchor": "method-capi_" + ident,
        "available": False, "sources": [], "external_references": [
            {"provider": "devdocs", "title": "C memory", "title_ru": "Память в C",
             "url": "https://devdocs.io/c/memory"},
            {"provider": "wikipedia", "topic": "allocation", "title": "Memory management",
             "title_ru": "Управление памятью", "url": "https://en.wikipedia.org/wiki/Memory_management",
             "url_ru": "https://ru.wikipedia.org/wiki/Управление_памятью"},
            {"provider": "upstream", "title": "Source [demo]", "title_ru": "Исходники [demo]",
             "url": "https://github.com/example/demo"}]}


class ReadingLinkTests(unittest.TestCase):
    def test_first_wikipedia_concept_wins_and_unknown_concepts_are_not_hidden(self):
        value = record()
        value["external_references"][1]["topic"] = "tile_map"
        value["external_references"].append({"provider": "wikipedia", "topic": "allocation"})
        self.assertEqual(reading.select_leaf(value, taxonomy())["id"], "games")
        value["external_references"][1]["topic"] = "unreviewed"
        with self.assertRaisesRegex(ValueError, "Unknown first Wikipedia.*unreviewed"):
            reading.select_leaf(value, taxonomy())
        value["external_references"] = []
        self.assertEqual(reading.select_leaf(value, taxonomy())["id"], "memory")
        value["component"] = "unreviewed:library"
        with self.assertRaisesRegex(ValueError, "Unknown reading component"):
            reading.select_leaf(value, taxonomy())

    def test_one_localized_topic_link_and_no_config_api_compatibility(self):
        original = record()
        projected = reading.attach_reading_topics({original["id"]: original}, taxonomy())[original["id"]]
        self.assertNotIn("reading_topic", original)
        for language in ("en", "ru"):
            for compact in (False, True):
                link = method_help.render_external_references(original["external_references"], language,
                                                              record=projected, compact=compact)
                self.assertEqual(link, reading.render_reading_link(projected, language, compact=compact))
                self.assertEqual(link.count("]("), 1)
                self.assertNotIn("https://", link)
                self.assertIn("memory." + language + ".md&lang=" + language, link)
                self.assertTrue(link.startswith("[По теме: " if language == "ru" else "[Explore: "))
            legacy = method_help.render_reference_sources(original["external_references"], language)
            self.assertEqual(method_help.render_external_references(original["external_references"], language), legacy)
            self.assertEqual(method_help.render_external_references(original["external_references"], language,
                                                                    record=original), legacy)
        self.assertEqual(reading.attach_reading_topics([original], None), [original])
        with tempfile.TemporaryDirectory() as directory:
            self.assertIsNone(reading.load_reading_topics(directory))

    def test_invalid_destination_fails_before_rendering(self):
        config = taxonomy()
        config["component_to_leaf"]["demo:library"] = "absent"
        with self.assertRaisesRegex(ValueError, "Unknown reading destination"):
            reading.validate_reading_topics(config)
        config = taxonomy()
        config["leaves"][0]["id"] = "../escape"
        with self.assertRaisesRegex(ValueError, "Invalid or duplicate"):
            reading.validate_reading_topics(config)


class ReadingCollectionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name)
        self.records = {value["id"]: value for value in (record(), record("release"))}
        self.taxonomy = taxonomy()
        for language in ("en", "ru"):
            document = method_help.reader_document(next(iter(self.records.values())), language, False)
            path = self.project / document
            path.parent.mkdir(parents=True, exist_ok=True)
            lines = ["# demo:library — " + ("справка по методам" if language == "ru" else "method reference"), "",
                     "```text", "**Further reading:** [literal example](https://example.test/code)", "```", ""]
            for value in self.records.values():
                lines += ['<a id="' + value["help_anchor"] + '"></a>', "## `" + value["symbol"] + "`", "",
                          "Keep this explanation unchanged.", "",
                          method_help.render_reference_sources(value["external_references"], language) +
                          " · [Original C entry](../../../../html/read.html?doc=vendor%2Fapi.h&lang=" +
                          language + "#line-7)", ""]
            path.write_text("\n".join(lines), encoding="utf-8")

    def collect(self, **options):
        return reading.collect_reading_contexts(self.project, records=self.records,
                                                taxonomy=self.taxonomy, **options)

    def published_history(self):
        """Two concepts used to share one leaf in both reference views."""
        self.records['capi_release']['external_references'][1]['topic'] = 'release'
        self.taxonomy['source_topic_to_leaf']['release'] = 'memory'
        for language in ('en', 'ru'):
            path = self.project / ('html/operators/demo.' + language + '.md')
            path.parent.mkdir(parents=True, exist_ok=True)
            lines = ['# Demo operators', '']
            for value in self.records.values():
                full = method_help.reader_document(value, language, False)
                label = 'Полная справка' if language == 'ru' else 'Full method reference'
                lines += ['- `' + value['symbol'] + '`', '',
                          '  [' + label + '](../../' + full + '#' + value['help_anchor'] + ').', '',
                          '  ' + method_help.render_reference_sources(value['external_references'], language), '']
            path.write_text('\n'.join(lines))
        before = self.collect()
        for name, text in reading.prepare_reading_replacements(
                self.project, records=self.records, taxonomy=self.taxonomy).items():
            (self.project / name).write_text(text)
        outputs = {}
        for leaf in self.taxonomy['leaves']:
            for language in ('en', 'ru'):
                name = reading.topic_document(leaf['id'], language)
                path = self.project / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('# ' + leaf['title_' + language] + '\n\n```text\n# A literal, not a title\n```\n')
                outputs[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        receipt = self.project / 'docs/core_catalog/reading/generation.json'
        receipt.parent.mkdir(parents=True, exist_ok=True)
        receipt.write_text(json.dumps({'outputs': outputs}))
        self.taxonomy['leaves'][0]['title_en'] = 'How storage grows'
        self.taxonomy['leaves'][0]['title_ru'] = 'Как растёт хранилище'
        self.taxonomy['source_topic_to_leaf']['release'] = 'games'
        self.taxonomy = reading.validate_reading_topics(self.taxonomy)
        return before

    def test_renamed_and_split_topics_migrate_only_through_recorded_origins(self):
        before = self.published_history()
        with self.assertRaisesRegex(ValueError, 'differs from the taxonomy'):
            self.collect(previous=before)
        allowed = reading.previous_reading_links(self.project, before)
        self.assertEqual(len(allowed), 8)
        # A partially updated tree accepts current rows and exact prior rows.
        projected = reading.attach_reading_topics(self.records, self.taxonomy)
        old = allowed[('en', 'docs/core_catalog/bindings/help/demo_library.md', 'method-capi_allocate')]
        path = self.project / 'docs/core_catalog/bindings/help/demo_library.md'
        path.write_text(path.read_text().replace(old, reading.render_reading_link(projected['capi_allocate']), 1))
        after = self.collect(previous=before, previous_links=allowed)
        for language in ('en', 'ru'):
            for leaf, name in [('memory', 'allocate'), ('games', 'release')]:
                origins = after['leaves'][leaf]['origins'][language]
                self.assertEqual(len(origins), 2)
                self.assertEqual({row['label'] for row in origins}, {'demo\\' + name})
            self.assertEqual(after['leaves']['memory']['sources'][language],
                             before['leaves']['memory']['sources'][language])
        replacements = reading.prepare_reading_replacements(
            self.project, records=self.records, taxonomy=self.taxonomy, previous_links=allowed)
        for name, text in replacements.items():
            (self.project / name).write_text(text)
            if name.startswith('html/operators/'):
                self.assertIn('  <a id="reading-method-capi_release"></a>\n\n  [', text)
        self.assertEqual(self.collect(previous=after), after)
        self.assertEqual(reading.prepare_reading_replacements(
            self.project, records=self.records, taxonomy=self.taxonomy), replacements)

    def test_prior_permission_does_not_cover_another_origin_or_a_changed_link(self):
        before = self.published_history()
        allowed = reading.previous_reading_links(self.project, before)
        key = ('en', 'docs/core_catalog/bindings/help/demo_library.md', 'method-capi_allocate')
        path = self.project / key[1]
        original = path.read_text()
        old = allowed[key]
        variants = [old.replace('How programs', 'Why programs'),
                    old.replace('memory.en.md', 'games.en.md'),
                    old.replace('lang=en', 'lang=ru'),
                    old[:-1] + '#unreviewed)', old[:-1] + '&extra=yes)']
        for changed in variants:
            path.write_text(original.replace(old, changed, 1))
            with self.assertRaisesRegex(ValueError, 'differs from the taxonomy'):
                self.collect(previous=before, previous_links=allowed)
        path.write_text(original)
        del allowed[key]
        with self.assertRaisesRegex(ValueError, 'differs from the taxonomy'):
            self.collect(previous=before, previous_links=allowed)

    def test_prior_titles_are_unambiguous_and_legacy_pages_are_pinned(self):
        before = self.published_history()
        expected = reading.previous_reading_links(self.project, before)
        changed = deepcopy(before)
        changed['leaves']['games']['origins']['en'].append(changed['leaves']['memory']['origins']['en'][0])
        with self.assertRaisesRegex(ValueError, 'Duplicate retained reading origin'):
            reading.previous_reading_links(self.project, changed)
        changed = deepcopy(before)
        changed['leaves']['memory']['reading_topic']['id'] = 'games'
        with self.assertRaisesRegex(ValueError, 'Invalid retained reading-topic snapshot'):
            reading.previous_reading_links(self.project, changed)
        legacy = deepcopy(before)
        for leaf in legacy['leaves'].values():
            leaf.pop('reading_topic')
        self.assertEqual(reading.previous_reading_links(self.project, legacy), expected)
        page = self.project / 'html/reading/memory.en.md'
        page.write_text(page.read_text().replace('How programs', 'Manually changed'))
        self.assertEqual(reading.previous_reading_links(self.project, before), expected)
        with self.assertRaisesRegex(ValueError, 'generation receipt'):
            reading.previous_reading_links(self.project, legacy)
        page.write_text(page.read_text() + '\n# An ambiguous second title\n')
        receipt = self.project / 'docs/core_catalog/reading/generation.json'
        data = json.loads(receipt.read_text())
        data['outputs']['html/reading/memory.en.md'] = hashlib.sha256(page.read_bytes()).hexdigest()
        receipt.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'unambiguous H1'):
            reading.previous_reading_links(self.project, legacy)

    def test_all_origins_sources_and_labels_survive_the_conversion_round_trip(self):
        before = self.collect()
        self.assertEqual(before["counts"]["blocks"], 4)
        self.assertEqual(before["counts"]["unresolved"], 0)
        for language in ("en", "ru"):
            leaf = before["leaves"]["memory"]
            origins = leaf["origins"][language]
            self.assertEqual([origin["label"] for origin in origins], ["demo\\allocate", "demo\\release"])
            self.assertEqual(len({origin["anchor"] for origin in origins}), 2)
            self.assertTrue(all("demo:library" in origin["document_label"] for origin in origins))
            sources = {entry["url"]: entry["labels"] for entry in leaf["sources"][language]}
            self.assertIn("../read.html?doc=vendor%2Fapi.h&lang=" + language + "#line-7", sources)
            self.assertIn("https://github.com/example/demo", sources)
            self.assertIn("Исходники [demo]" if language == "ru" else "Source [demo]",
                          " ".join(sources["https://github.com/example/demo"]))
            self.assertNotIn("https://example.test/code", sources)
        replacements = reading.prepare_reading_replacements(self.project, records=self.records,
                                                             taxonomy=self.taxonomy)
        self.assertEqual(len(replacements), 2)
        for document, text in replacements.items():
            self.assertEqual(text.count("Keep this explanation unchanged."), 2)
            self.assertIn("[literal example](https://example.test/code)", text)
            self.assertNotIn("**По теме:**", text)
            self.assertEqual(text.count("[Explore: ") + text.count("[По теме: "), 2)
            (self.project / document).write_text(text, encoding="utf-8")
        self.assertEqual(self.collect(previous=before), before)
        # A saved manifest keeps the first displayed source labels even after
        # all old lists have gone; records still supply future source changes.
        manifest = self.project / "docs/core_catalog" / reading.CONTEXT_PATH
        manifest.parent.mkdir(parents=True, exist_ok=True)
        manifest.write_bytes(gzip.compress(json.dumps(before, ensure_ascii=False).encode(), mtime=0))
        self.assertEqual(self.collect(), before)
        self.assertEqual(reading.prepare_reading_replacements(self.project, records=self.records,
                                                              taxonomy=self.taxonomy), replacements)

    def test_missing_duplicate_or_misdirected_block_is_not_silently_skipped(self):
        path = self.project / "docs/core_catalog/bindings/help/demo_library.md"
        original = path.read_text()
        marker = next(line for line in original.splitlines() if line.startswith("**Further reading:** [DevDocs"))
        path.write_text(original.replace(marker, "", 1))
        with self.assertRaisesRegex(ValueError, "Missing reading blocks"):
            self.collect()
        path.write_text(original.replace(marker, marker + "\n" + marker, 1))
        with self.assertRaisesRegex(ValueError, "Duplicate reading block"):
            self.collect()
        path.write_text(original.replace(marker, "[Explore: wrong](read.html?doc=wrong.md)", 1))
        with self.assertRaisesRegex(ValueError, "differs from the taxonomy"):
            self.collect()

    def test_every_distinct_original_label_is_retained(self):
        path = self.project / "docs/core_catalog/bindings/help/demo_library.md"
        text = path.read_text()
        text = text.replace("Repository: Source \\[demo\\]", "A clearer source label", 1)
        path.write_text(text)
        context = self.collect()
        source = next(row for row in context["leaves"]["memory"]["sources"]["en"]
                      if row["url"] == "https://github.com/example/demo")
        self.assertEqual(set(source["labels"]), {"A clearer source label", "Repository: Source [demo]"})

    def test_legacy_alias_does_not_hide_the_current_method_anchor(self):
        value = self.records["capi_allocate"]
        value["legacy_help_anchors"] = ["method-capi_retired"]
        for language in ("en", "ru"):
            path = self.project / method_help.reader_document(value, language, False)
            marker = '<a id="' + value["help_anchor"] + '"></a>'
            path.write_text(path.read_text().replace(marker, marker + '\n<a id="method-capi_retired"></a>'))
        context = self.collect()
        for language in ("en", "ru"):
            self.assertEqual(context["leaves"]["memory"]["origins"][language][0]["anchor"],
                             "method-capi_allocate")
        self.assertEqual(context["counts"]["blocks"], 4)

    def test_indented_compact_cards_have_exact_permanent_backlinks_at_both_languages(self):
        for language in ("en", "ru"):
            path = self.project / ("html/operators/demo." + language + ".md")
            path.parent.mkdir(parents=True, exist_ok=True)
            lines = ["# Demo operators", ""]
            for value in self.records.values():
                full = method_help.reader_document(value, language, False)
                label = "Полная справка" if language == "ru" else "Full method reference"
                lines += ["- `" + value["symbol"] + "`", "",
                          "  [" + label + "](../../" + full + "#" + value["help_anchor"] + ").", "",
                          "  " + method_help.render_reference_sources(value["external_references"], language), ""]
            path.write_text("\n".join(lines))
        before = self.collect()
        self.assertEqual(before["counts"]["full_help_blocks"], 4)
        self.assertEqual(before["counts"]["compact_blocks"], 4)
        self.assertEqual(before["counts"]["blocks"], 8)
        for language in ("en", "ru"):
            origins = before["leaves"]["memory"]["origins"][language]
            self.assertEqual(len(origins), 4)
            compact = [origin for origin in origins if origin["document"].startswith("html/operators/")]
            self.assertEqual([origin["anchor"] for origin in compact],
                             ["reading-method-capi_allocate", "reading-method-capi_release"])
        outputs = reading.prepare_reading_replacements(self.project, records=self.records, taxonomy=self.taxonomy)
        for name, text in outputs.items():
            if name.startswith("html/operators/"):
                self.assertIn('  <a id="reading-method-capi_allocate"></a>\n\n  [', text)
                self.assertNotIn("  **По теме:**", text)
                self.assertNotIn("  **Further reading:**", text)
            (self.project / name).write_text(text)
        self.assertEqual(self.collect(previous=before), before)
        self.assertEqual(reading.prepare_reading_replacements(self.project, records=self.records,
                                                              taxonomy=self.taxonomy), outputs)


class ReadingBuildIntegrationTests(unittest.TestCase):
    def test_normal_help_generation_consumes_taxonomy_and_pins_it_as_an_input(self):
        from test_build_method_help import MethodHelpBuildTests
        import build_method_help as build

        fixture = MethodHelpBuildTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        config = fixture.write_reference_fixture()
        reading_config = taxonomy()
        reading_config.pop("_leaves")
        reading_config["source_topic_to_leaf"] = {key: "memory" for key in config["topics"]}
        reading_config["component_to_leaf"] = {"test:lib": "memory"}
        fixture.write(reading.TOPICS_PATH, build.json_bytes(reading_config))
        report, _ = build.run(fixture.root, generate=True)
        self.assertIn(reading.TOPICS_PATH.as_posix(), report["inputs"])
        for language, suffix in (("en", ""), ("ru", ".ru")):
            text = (fixture.root / ("bindings/help/test_lib" + suffix + ".md")).read_text()
            self.assertIn("[По теме: " if language == "ru" else "[Explore: ", text)
            self.assertNotIn("**Further reading:**", text)
            self.assertNotIn("**По теме:**", text)
            self.assertNotIn("https://en.wikipedia.org/wiki/Exact_topic", text)
        projected = method_help.enrich_binding_contracts(fixture.help_index["entries"], fixture.binding)
        value = reading.attach_reading_topics(projected, reading_config)["capi_test"]
        value["external_references"] = [{"provider": "devdocs", "url": "https://devdocs.io/c/memory",
                                        "title": "C memory"}]
        compact = method_help.render_markdown(value, compact=True)
        self.assertIn('<a id="reading-method-capi_test"></a>\n\n[Explore: ', compact)
        # The same retained inputs produce exactly the same generation report.
        report_again, changed = build.run(fixture.root, generate=False)
        self.assertEqual(changed, 0)
        self.assertEqual(report_again, report)


if __name__ == "__main__":
    unittest.main()
