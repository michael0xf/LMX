<details>
<summary>Related materials (6)</summary>

- [C source: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59)
- [C source: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-488)
- [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte)
- [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown)
- [Repository: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Repository: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing) · [How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en#reading-connection-markdown) · [How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en#reading-connection-markdown) · [How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en#reading-connection-markdown) · [Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-connection-markdown) · [How configuration files stay readable to people and programs](../read.html?doc=html/reading/configuration.en.md&lang=en#reading-connection-markdown)

<a id="reading-content"></a>

# How lightweight markup helps write connected documents

A draft should remain understandable both in an editor and on its published page. Markdown represents document structure with familiar text marks, keeping the content readable before publication. The marks help reveal the argument rather than merely decorate the result.

## Structure is visible in the source

A heading introduces a section, a list groups comparable items, and a link leads elsewhere. Markdown marks these without many explicit markup tags like those in HTML. Rendering turns the source into a displayable representation, but a coherent document should already read well before that step. Heading levels reflect topic nesting. Readability here concerns the source text itself.

<a id="reading-connection-unicode-text"></a>

Markdown source remains [Unicode text](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-content), text represented by numeric character codes. A visible sign, a code point—one such numeric code—and a byte position can therefore differ even before markup parsing.

<a id="reading-figure-1"></a>

![One source, a finished page](images/markdown-1.en.svg)

Structural marks become a displayable document structure.

<a id="reading-quote-1"></a>

Markdown aims to preserve readability in its unrendered source, not only in the published output.

> the language be readable as-is

[the language be readable as-is…](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).

Look for the markers at the start of a heading in a Markdown file. When the file is converted into [HTML](html-dom.en.md#reading-content), the heading becomes a document element.


## The dialect determines the features

A dialect is a particular set of Markdown rules. CommonMark provides a detailed specification of such rules. An extension adds features, such as tables or footnotes. A parser reads the source, the input text, using those rules; a renderer turns the result into HTML or another format. The diagram’s processor is a tool performing that processing. A pleasing preview in one editor therefore does not promise an identical website page. Check with the same parser and options used for publication, especially for lists, tables and embedded HTML blocks.

<a id="reading-connection-html-dom"></a>

After conversion, a browser uses [HTML and the DOM](../read.html?doc=html/reading/html-dom.en.md&lang=en#reading-content), the page markup and object tree, rather than Markdown’s original asterisks.

<a id="reading-connection-configuration"></a>

Choosing a dialect resembles choosing a [configuration format](../read.html?doc=html/reading/configuration.en.md&lang=en#reading-content): identical visible marks do not guarantee the same parsing rules or resulting types.

<a id="reading-figure-3"></a>

![One source can render differently](images/markdown-3.en.svg)

Illustrative processor A supports the table extension, while processor B leaves the notation as plain text. Check publication with the processor that actually builds the site: identical source does not guarantee identical extension support.

<a id="reading-quote-2"></a>

Extensions explain why different processors may support different document features despite sharing the Markdown name.

> many Markdown implementations appeared

[many Markdown implementations appeared…](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).

To test moving a document, open a small table in both programs. If one displays lines of text with vertical bars, check whether it supports tables and whether that extension is enabled.


## Links continue the argument

An anchor identifies a specific place within a document, such as a heading. A relative link gives a path from the current file; publication may change the path rules. Naming the explanation awaiting the reader is more useful than “here.” When several topics lead to one article, return links retain those relationships without duplicating text. An illustration needs an explanation and alt text, a textual alternative when it cannot be seen. Navigation then supports both sequential reading and useful detours.

<a id="reading-connection-pdf-print"></a>

For printing, [PDF](../read.html?doc=html/reading/pdf-print.en.md&lang=en#reading-content) fixes layout, the placement of a document on pages. Moving from Markdown structure to that arrangement requires another step.

<a id="reading-figure-2"></a>

![Several paths to one explanation](images/markdown-2.en.svg)

A shared article avoids copying the explanation; explicit return links preserve the reader’s context.

## Context changes the role of marks

Block parsing first identifies paragraphs, headings, lists and code blocks. Inline parsing then recognizes emphasis, links and code spans, short fragments of code within those blocks. Backticks make asterisks literal contents of a code span. In the MD4C examples, output arrives through a callback, a function supplied to the library; output chunks are portions of the result, and userdata is application state passed to the callback. Lengths are explicit: an individual chunk need not be a string ending with NUL, a zero byte.

<a id="reading-connection-patterns-parsing"></a>

Separating blocks and inline parts is a concrete case of [grammar-based parsing](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en#reading-content): context determines which rule applies to the next mark.

<a id="reading-quote-3"></a>

> Any sequence of characters is a valid CommonMark document.

[Any sequence of characters is a valid CommonMark…](https://spec.commonmark.org/0.31.2/#characters-and-lines).

Compare `# Moon` with `#Moon`. A space follows the hash in the first case and CommonMark recognizes a heading. The second gives an ordinary paragraph. If a line is missing from a table of contents, inspect the [markup node](../read.html?doc=html/operators/document-markup.en.md&lang=en#purpose-nodes) produced by the parser.


<a id="reading-example-markdown-emphasis"></a>

### Render emphasis

source contains the six bytes *moon*; output_callback receives output chunks, and userdata is its live context.

```lmx
source :[]char "*moon*\0"
Md4cNative.OutputBuffer: output
document.markup\md4c\md_html(@source[0] 6 Md4cNative.outputCallback() @output 0 0)
```

MD4C emits HTML with em inside a paragraph. Output may arrive in multiple chunks; the callback uses their lengths rather than assuming one NUL-terminated string.

<a id="reading-figure-4"></a>

![Asterisks become emphasis](images/markdown-4.en.svg)

The reader sees emphasized moon rather than the delimiters.

<a id="reading-example-markdown-literal"></a>

### Display asterisks literally

source contains the eight bytes `*moon*`, including two backticks; callback and userdata are configured as above.

```lmx
source :[]char "`*moon*`\0"
Md4cNative.OutputBuffer: output
document.markup\md4c\md_html(@source[0] 8 Md4cNative.outputCallback() @output 0 0)
```

Now *moon* belongs to a code span, an inline-code fragment. Its asterisks remain visible instead of marking emphasis.

<a id="reading-figure-5"></a>

![Backticks preserve the asterisks](images/markdown-5.en.svg)

A code span changes the role of the marks inside it.

## One tree can produce different results

CommonMark permits parsing any character sequence, but this does not guarantee the author’s intention: an unsupported table may remain an ordinary paragraph. The resulting structure serves more than rendering. Parser events, reports of recognized parts, can build a navigation tree of headings and nested sections or check links before HTML is emitted. Stable links need a fixed dialect, options and anchor-generation rules. One source document can then feed several coordinated tools.

<a id="reading-example-markdown-events"></a>

### Parse structure without rendering HTML

The fragment passes the Markdown `*moon*` with length 6. parser is an MD_PARSER with callbacks; userdata here is 0.

```lmx
source :[]char "*moon*"
parser :document.markup\md4c\MD_PARSER
document.markup\md4c\md_parse(@source[0] 6 @parser 0)
```

This can collect headings without extracting them from HTML with a regex. Parser events describe structure; the application chooses what result to build.

<a id="reading-figure-6"></a>

![One structure, two results](images/markdown-6.en.svg)

Callbacks let an application choose the result without intermediate HTML.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing) · [How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en#reading-connection-markdown) · [How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en#reading-connection-markdown) · [How text patterns and parsers recognise structure](../read.html?doc=html/reading/patterns-parsing.en.md&lang=en#reading-connection-markdown) · [Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-connection-markdown) · [How configuration files stay readable to people and programs](../read.html?doc=html/reading/configuration.en.md&lang=en#reading-connection-markdown)

**Back to the full reference:** [md\_html](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.md&lang=en#method-capi_cc00007eea7cd145) · [md\_parse](../read.html?doc=docs/core_catalog/bindings/help/documents_md4c.md&lang=en#method-capi_30bf1b1fd3228f1f) · [md\_parse](../read.html?doc=html/operators/document-markup.en.md&lang=en#reading-method-capi_30bf1b1fd3228f1f) · [md\_html](../read.html?doc=html/operators/document-markup.en.md&lang=en#reading-method-capi_cc00007eea7cd145)

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. Markdown — [the language be readable as-is…](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).

<a id="reading-source-2"></a>

2. Markdown — [many Markdown implementations appeared…](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).

<a id="reading-source-3"></a>

3. CommonMark 0.31.2 — Characters and lines — [Any sequence of characters is a valid CommonMark…](https://spec.commonmark.org/0.31.2/#characters-and-lines).

<details>
<summary>Related materials (6)</summary>

- [C source: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59)
- [C source: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-488)
- [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte)
- [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown)
- [Repository: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Repository: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)

</details>


Wikipedia contributors: [Markdown — contributors and revision history](https://en.wikipedia.org/wiki/Markdown?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

John MacFarlane and CommonMark contributors: [CommonMark 0.31.2 — Characters and lines](https://spec.commonmark.org/0.31.2/). [Source terms](https://creativecommons.org/licenses/by-sa/4.0/).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
