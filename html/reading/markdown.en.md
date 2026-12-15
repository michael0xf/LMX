<details>
<summary>Related materials (8)</summary>

- [LMX adapter: document.lm2:68090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68090)
- [LMX adapter: document.lm2:68111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68111)
- [C source: md4c-html.h:59 (md4c: md\_html)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c-html.h&lang=en#line-59)
- [C source: md4c.h:488 (md4c: md\_parse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmd4c%2Fsrc%2Fmd4c.h&lang=en#line-488)
- [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte)
- [Wikipedia: Markdown](https://en.wikipedia.org/wiki/Markdown)
- [Repository: md4c: md\_html](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c-html.h#L59)
- [Repository: md4c: md\_parse](https://github.com/mity/md4c/blob/7fc1815a5eeba2af7d6120a76202bf59f3b6e6e4/src/md4c.h#L488)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing) · [How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en#reading-connection-markdown) · [How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en#reading-connection-markdown)

<a id="reading-content"></a>

# How lightweight markup helps write connected documents

A draft should remain readable both in an editor and on its finished page. Markdown uses familiar marks to support both ways of reading.

## Structure before decoration

Headings divide a text into meaningful parts, lists collect parallel items, and links connect documents. These marks are converted into a representation a site can display. A good source exposes the reasoning without requiring rendering first. Heading levels should reflect the topic hierarchy rather than merely the desired size of the letters.

<a id="reading-figure-1"></a>

![One source, a finished page](images/markdown-1.en.svg)

Structural marks become a displayable document structure.

<a id="reading-quote-1"></a>

Markdown aims to preserve readability in its unrendered source, not only in the published output.

> the language be readable as-is

[the language be readable as-is…](https://en.wikipedia.org/wiki/Markdown#:~:text=Another%20key%20design%20goal%20was%20readability).


## One text, several dialects

Tables, notes and special blocks are not supported identically everywhere. Check the document with the processor actually used for publication. Code fragments are separated from prose so their punctuation does not become markup. Relative links are convenient in a repository, but resolving them depends on file location and the site’s build rules.

<a id="reading-connection-html-dom"></a>

After Markdown conversion, the browser works with [HTML and the DOM](../read.html?doc=html/reading/html-dom.en.md&lang=en#reading-content), not the original asterisks and indentation.

<a id="reading-figure-3"></a>

![One source can render differently](images/markdown-3.en.svg)

Illustrative processor A supports the table extension, while processor B leaves the notation as plain text. Check publication with the processor that actually builds the site: identical source does not guarantee identical extension support.

<a id="reading-quote-2"></a>

Extensions explain why different processors may support different document features despite sharing the Markdown name.

> many Markdown implementations appeared

[many Markdown implementations appeared…](https://en.wikipedia.org/wiki/Markdown#:~:text=As%20Markdown%27s%20popularity%20grew%20rapidly).


## Navigation makes writing connected

A link that describes its subject helps readers choose a next step more effectively than “here”. Illustrations need captions and alternative descriptions. When several sections lead to one article, preserve routes back to their contexts. The reference becomes a network of explanations while each text remains readable in its own sequence.

<a id="reading-connection-pdf-print"></a>

Printing adds another transformation: [PDF](../read.html?doc=html/reading/pdf-print.en.md&lang=en#reading-content) fixes the document's arrangement on pages.

<a id="reading-figure-2"></a>

![Several paths to one explanation](images/markdown-2.en.svg)

A shared article avoids copying the explanation; explicit return links preserve the reader’s context.

## The same marks change role with context

Inline parsing recognizes emphasis, links and code spans within a text block. Block parsing first identifies headings, lists, paragraphs and code blocks. Backticks can therefore turn asterisks into literal content. This sequence explains more than symbol-replacement tricks: structure comes first, followed by the marks’ roles within it. When changing dialects, check representative fragments, particularly lists and embedded HTML. [CommonMark](https://spec.commonmark.org/0.31.2/#characters-and-lines).

<a id="reading-quote-3"></a>

> Any sequence of characters is a valid CommonMark document.

[Any sequence of characters is a valid CommonMark…](https://spec.commonmark.org/0.31.2/#characters-and-lines).


<a id="reading-example-markdown-emphasis"></a>

### Render emphasis

source contains the six bytes *moon*; output_callback receives output chunks, and userdata is its live context.

```lmx
document\markup\md4c\md_html(source 6 output_callback userdata 0 0)
```

MD4C emits HTML with em inside a paragraph. Output may arrive in multiple chunks; the callback uses their lengths rather than assuming one NUL-terminated string.

Example and operations: [document\\markup\\md4c\\md\_html](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68106).

<a id="reading-figure-4"></a>

![Asterisks become emphasis](images/markdown-4.en.svg)

The reader sees emphasized moon rather than the delimiters.

<a id="reading-example-markdown-literal"></a>

### Display asterisks literally

source contains the eight bytes `*moon*`, including two backticks; callback and userdata are configured as above.

```lmx
document\markup\md4c\md_html(source 8 output_callback userdata 0 0)
```

Now *moon* belongs to a code span, an inline-code fragment. Its asterisks remain visible instead of marking emphasis.

Example and operations: [document\\markup\\md4c\\md\_html](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68106).

<a id="reading-figure-5"></a>

![Backticks preserve the asterisks](images/markdown-5.en.svg)

A code span changes the role of the marks inside it.

## One Markdown source can feed different tools

A renderer converts parsed structure to HTML or another format. The same parser can instead collect a navigation tree, headings and nested sections, or inspect links. There is no need to emit HTML only to parse it again for that information. Reproducible documents fix the dialect, parser options and heading-anchor rules because those rules determine whether internal links survive the next build.

<a id="reading-example-markdown-events"></a>

### Parse structure without rendering HTML

source contains Markdown and source_size is its length. parser is an MD_PARSER with block, span and text callbacks; userdata holds traversal state.

```lmx
document\markup\md4c\md_parse(source source_size parser userdata)
```

This can collect headings without extracting them from HTML with a regex. Parser events describe structure; the application chooses what result to build.

Example and operations: [document\\markup\\md4c\\md\_parse](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68126).

<a id="reading-figure-6"></a>

![One structure, two results](images/markdown-6.en.svg)

Callbacks let an application choose the result without intermediate HTML.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Text, documents and formats / Documents for people](../read.html?doc=html/reading/index.en.md&lang=en#reading-text-publishing) · [How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en#reading-connection-markdown) · [How PDF preserves the arrangement of text and pictures on a page](../read.html?doc=html/reading/pdf-print.en.md&lang=en#reading-connection-markdown)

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
<summary>Related materials (8)</summary>

- [LMX adapter: document.lm2:68090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68090)
- [LMX adapter: document.lm2:68111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-68111)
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
