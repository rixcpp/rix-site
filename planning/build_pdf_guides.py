"""Maintain the authored English PDF guides."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1] / "content/en/libraries/pdf/docs"
pages = {
"installation": ("Install PDF", "Install the independent PDF 0.1.0 package in a C++20 Vix project.", """
# Install PDF

`rixcpp/pdf` is a C++20 static library distributed through the [Vix Registry](https://registry.vixcpp.com/rixcpp/pdf). It does not depend on Rix Framework, Vix Standard, Network, HTTP or TLS. The published package exports the `pdf` target and is MIT licensed.

Install the [Vix Toolchain](https://www.vixcpp.com/downloads/) first. A C++20 compiler supported by that toolchain is required. This documentation covers a Linux x86-64 build with Clang 17; other platform combinations require separate validation.

```terminal
$ vix new pdf-example
$ cd pdf-example
$ vix add rixcpp/pdf --version exact=0.1.0
$ vix build
```

The command adds a package use for target `pdf` to `vix.toml`. Keep `vix.lock` with an application to preserve the resolved artifact. The package version is 0.1.0; a repository checkout or tag alone does not identify the bytes resolved by the Registry. See the [Vix project documentation](https://www.vixcpp.com/docs/) for manifest and lockfile details.

Include `<rix/pdf.hpp>` in application code. The [first document](/libraries/pdf/docs/getting-started/) shows a complete program. Standard C++ consumers may link the native target through their build system, but the tested acquisition workflow here is Vix.
"""),
"getting-started": ("First PDF document", "Create and inspect a PDF file using the published PDF package.", """
# First PDF document

Create a native project and [install PDF](/libraries/pdf/docs/installation/). Replace `src/main.cpp` with this complete program:

```cpp
#include <rix/pdf.hpp>
#include <iostream>

int main()
{
    auto pdf = rix::pdf::module();
    auto document = pdf.document();
    auto &page = document.add_page();
    page.text(page.x_left(), page.y_top(), "Hello from Rix PDF");

    auto saved = pdf.save(document, "hello.pdf");
    if (saved.failed())
    {
        std::cerr << saved.error().message() << '\\n';
        return 1;
    }
    std::cout << "Saved hello.pdf\\n";
    return 0;
}
```

Run `vix run` from the project directory. The program prints:

```terminal
Saved hello.pdf
```

The program writes `hello.pdf` to its current working directory. `save` returning success means the library completed its file operation; it is not a durable-storage or atomic-replacement guarantee. Check the result before reporting success.

The document starts empty. `add_page` appends a page with the document's default A4 size and margins. `x_left()` and `y_top()` give the upper-left content position in PDF points. The writer emits PDF 1.4. A PDF inspection or rendering tool can inspect the generated file.

Continue with [documents](/libraries/pdf/docs/documents/), [text and fonts](/libraries/pdf/docs/text-and-fonts/) and [errors](/libraries/pdf/docs/error-handling/).
"""),
"documents": ("Documents and metadata", "Understand PDF document ownership, pages, defaults and metadata.", """
# Documents and metadata

[`rix::pdf::Document`](/libraries/pdf/reference/types/document/) owns a vector of [pages](/libraries/pdf/docs/pages/) and a [`Metadata`](/libraries/pdf/reference/types/metadata/) value. A default-constructed document uses A4 and default margins for pages added without explicit settings. `set_default_page_size` and `set_default_margins` affect later pages; they do not resize existing pages.

`add_page()`, `add_page(PageSize)` and `add_page(PageSize, Margins)` return a reference to the new page. `page(index)` accesses an existing page by zero-based index; check `page_count()` before using an untrusted index. `pages()` exposes the vector. Adding or removing pages can invalidate page references and pointers. Avoid retaining them across mutations to the document's page collection.

```cpp
rix::pdf::Document document;
document.set_title("Report");
document.set_author("Example application");
document.add_page();
```

Metadata is optional and stored with the document. Set it through the document convenience setters or `metadata()`. Check the [metadata guide](/libraries/pdf/docs/metadata/) before inserting externally supplied values.

An empty document is accepted by the writer, which serializes a copy with one blank page. The original `Document` remains empty. Code that requires a deliberate page count should create pages explicitly. Serialization does not mutate the original document.
"""),
"pages": ("Pages and page sizes", "Create PDF pages with standard or custom dimensions and margins.", """
# Pages and page sizes

Each [`Page`](/libraries/pdf/reference/types/page/) records its size, margins and drawing commands. [`PageSize`](/libraries/pdf/reference/types/pagesize/) provides `A4()`, `A3()`, `Letter()`, `Legal()`, `custom()` and conversion helpers. Sizes are measured in PDF points. [`Margins`](/libraries/pdf/reference/types/margins/) stores top, bottom, left and right values.

```cpp
rix::pdf::Document document;
auto &page = document.add_page(
    rix::pdf::PageSize::Letter(),
    rix::pdf::Margins::one_inch());
page.text(page.x_left(), page.y_top(), "Letter page");
```

`Page::width()` and `height()` return full dimensions. `content_width()` and `content_height()` subtract margins. `x_left()`, `x_right()`, `y_top()` and `y_bottom()` locate content edges. Dimensions and margins are library values, not automatic clipping rules for every drawing call. Check coordinates and available space in application layout code.

Keep references returned by `add_page` only while the page vector remains unchanged. Adding another page can reallocate it. See [resource ownership](/libraries/pdf/docs/resource-ownership/).
"""),
"coordinates-and-units": ("Coordinates and units", "Use PDF points, margins and the page coordinate system.", """
# Coordinates and units

Coordinates are PDF points: 72 points equal one inch. `rix::pdf::Point` is a `float`. Helpers include `inches`, `millimeters` and `centimeters`, with inverse conversion functions. The page drawing interface uses an origin at the lower-left of the page; positive X goes right and positive Y goes up. `y_top()` returns the upper content edge after subtracting the top margin.

```cpp
auto &page = document.add_page();
const auto x = page.x_left();
const auto y = page.y_top();
page.line(x, y, x + rix::pdf::inches(2.0F), y);
```

The unit helpers convert numbers; they do not enforce that a coordinate lies on the page. For right and bottom edges use the corresponding page accessors and check dimensions before drawing. [Page reference](/libraries/pdf/reference/types/page/) lists the drawing operations.
"""),
"text-and-fonts": ("Text and fonts", "Place and measure PDF text with the built-in fonts.", """
# Text and fonts

`Page::text` places one line. `text_aligned` positions text within a width using [`Align`](/libraries/pdf/reference/types/align/). `paragraph` wraps text within a width and returns the next Y position. `heading` draws a level-based heading and returns the next Y position. These methods record commands on the page; they do not paginate a document automatically.

[`TextStyle`](/libraries/pdf/reference/types/textstyle/) controls font, size, color and line height. The public `Font` enumeration includes Helvetica, Times and Courier variants, plus Symbol and ZapfDingbats. [Font helpers](/libraries/pdf/reference/types/font/) select and name them. Text metrics use the built-in font data; check a rendered document for visual fit when layout is important.

```cpp
auto &page = document.add_page();
auto style = rix::pdf::TextStyle::heading();
page.text(page.x_left(), page.y_top(), "Overview", style);
```

The writer escapes PDF syntax characters in text. Its text encoding is WinAnsi; arbitrary UTF-8 and full Unicode shaping are not established. Validate or convert application text for the supported encoding before generation. The library does not embed arbitrary fonts or provide complex script shaping.
"""),
"drawing": ("Drawing and colors", "Draw lines, rectangles and circles on a PDF page.", """
# Drawing and colors

`Page` records lines, stroked or filled rectangles, circles and horizontal rules. Positions and dimensions are in points. [`Color`](/libraries/pdf/reference/types/color/) stores RGB components and provides named colors and `from_hex`. [`LineStyle`](/libraries/pdf/reference/types/linestyle/) selects solid, dashed or dotted strokes where supported.

```cpp
auto &page = document.add_page();
page.line(72.0F, 700.0F, 240.0F, 700.0F);
page.fill_rect(72.0F, 640.0F, 80.0F, 30.0F,
               rix::pdf::Color::from_hex(0x215A93));
page.circle(210.0F, 655.0F, 15.0F);
```

`rect` strokes a rectangle; `fill_rect` fills it; `fill_stroke_rect` does both. `hrule` can use page content edges when its optional X arguments are omitted. Drawing operations do not form a general graphics or clipping engine. Check input geometry and rendered output for your layout. See [coordinates and units](/libraries/pdf/docs/coordinates-and-units/).
"""),
"tables": ("Tables", "Construct and place tabular content in a PDF document.", """
# Tables

[`Table`](/libraries/pdf/reference/types/table/) owns rows, column widths and a [`TableStyle`](/libraries/pdf/reference/types/tablestyle/). `add_header` creates a header row; `add_row` accepts text values or a [`TableRow`](/libraries/pdf/reference/types/tablerow/) with [`TableCell`](/libraries/pdf/reference/types/tablecell/) values. Styles cover fonts, padding, row height, borders and alternating row color.

```cpp
rix::pdf::Table table;
table.set_column_widths({120.0F, 120.0F});
table.add_header({"Name", "Value"});
table.add_row({"A", "1"});
auto next_y = page.table(page.x_left(), page.y_top(), table);
```

`Page::table` draws at the supplied position and returns a Y position below the table. It does not insert a page break or guarantee that long content stays within page bounds. Choose widths and row heights for your content, inspect the result, and split a table across pages in application code when needed. Empty and uneven rows require explicit layout decisions. The library's table model is for drawing, not spreadsheet computation.
"""),
"images": ("JPEG images", "Load and place JPEG images with correct lifetime handling.", """
# JPEG images

[`Image::load_jpeg`](/libraries/pdf/reference/types/image/#load-jpeg) reads a JPEG file. `from_jpeg_bytes` takes encoded bytes. Both return `PdfResult<Image>`; check failure before using the value. `Image` owns encoded bytes and reports dimensions, component count and color space. The published writer supports JPEG embedding; PNG and general image decoding are outside this interface.

`Page::image` places an image at explicit dimensions. `image_fit` scales it to fit a box while preserving aspect ratio. The page records a **borrowed pointer** to the `Image`. Keep the object alive at a stable address until `write` or `save` completes. Moving or destroying it earlier leaves an invalid pointer. A vector that reallocates its elements is not a stable storage location for images referenced by pages.

```cpp
auto loaded = rix::pdf::Image::load_jpeg("photo.jpg");
if (loaded.failed())
{
    // Report loaded.error() and stop this document operation.
}
// Keep the resulting Image alive until serialization finishes.
```

Image parsing validates representative JPEG structure and dimensions, but this is not a guarantee for every malformed image or every PDF viewer. Limit input size and test unusual JPEG characteristics in your deployment. See [resource ownership](/libraries/pdf/docs/resource-ownership/) and [security](/libraries/pdf/docs/security/).
"""),
"metadata": ("Document metadata", "Set PDF title, author, subject, creator and keywords.", """
# Document metadata

[`Metadata`](/libraries/pdf/reference/types/metadata/) stores title, author, subject, creator and keywords as strings. A [`Document`](/libraries/pdf/reference/types/document/) owns its metadata and exposes setters for common fields.

```cpp
document.set_title("Quarterly report");
document.set_author("Example application");
document.set_subject("Summary");
```

The writer emits metadata in the generated PDF. The library does not verify authorship, authenticate the creator or sign the file. Treat metadata from remote users as untrusted text and check the resulting document in the viewers important to your application. [Serialization](/libraries/pdf/docs/serialization/) explains when metadata is written.
"""),
"serialization": ("Serialization and file output", "Understand PDF byte generation, saving and failure boundaries.", """
# Serialization and file output

`PdfModule::write(document)` returns `PdfResult<std::string>` containing complete PDF bytes on success. `PdfModule::save(document, path)` returns `PdfStatus` and writes those bytes to a file. The [writer facade](/libraries/pdf/reference/types/pdfwritermodule/) exposes the same operations. The writer emits PDF 1.4 objects and a cross-reference table.

Serialization copies the document and constructs the complete output in memory. Saving then opens the destination and writes the materialized bytes. It is not a streaming PDF writer. Peak memory can substantially exceed final file size because the document, its copy, encoded images and output string coexist.

```cpp
auto result = rix::pdf::module().write(document);
if (result.failed())
{
    // Handle result.error().
}
// On success, result.value() contains the complete PDF byte string.
```

`save` can replace an existing file. It does not promise atomic replacement, synchronization to durable storage or cleanup of partial output after a write failure. Choose output paths and file permissions in application code. A successful serialization is distinct from a successful file operation. See [errors](/libraries/pdf/docs/error-handling/) and [memory](/libraries/pdf/docs/memory/).
"""),
"error-handling": ("Errors and results", "Handle PDF library results, statuses, exceptions and file failures.", """
# Errors and results

Expected failures use [`PdfResult<T>`](/libraries/pdf/reference/types/pdfresult/), [`PdfStatus`](/libraries/pdf/reference/types/pdfstatus/) and [`PdfError`](/libraries/pdf/reference/types/pdferror/). Check `ok()` or `failed()` before reading a result value. `PdfError::code()` returns a [`PdfErrorCode`](/libraries/pdf/reference/types/pdferrorcode/); `message()` supplies context.

```cpp
auto result = rix::pdf::Image::load_jpeg("input.jpg");
if (result.failed())
{
    std::cerr << result.error().message() << '\\n';
    return 1;
}
```

The result model covers expected library errors such as invalid data or file operations. It is not a universal no-throw contract. Allocation failures and standard C++ exceptions can still propagate. The separate legacy `<rix/pdf/pdf.hpp>` surface includes exception-based paths; it is not included by `<rix/pdf.hpp>`.

Do not infer that successful `write` implies file output or that successful `save` implies a durable, atomic update. Preserve the error code and message when reporting a failure.
"""),
"resource-ownership": ("Resource ownership", "Keep PDF pages and borrowed images valid throughout serialization.", """
# Resource ownership

`Document` owns its pages and metadata. A reference returned from `add_page` or `page` is valid only while the underlying page vector retains its storage. Adding pages may reallocate the vector. Obtain a fresh reference by index after mutations.

`Image` owns JPEG bytes. `Page::image` and `image_fit` store pointers to the supplied image object, not copies of its bytes. The image must outlive serialization and remain at a stable address. Moving an image after placement is unsafe even if its byte buffer survives the move.

`Table` owns rows and style. `Page::table` records drawing commands at invocation; the table itself is not retained by the page. `PdfModule::write` and `save` take a const reference to a document for the duration of the call. Do not mutate the document or borrowed images concurrently with serialization.

The library uses C++ values and standard containers. No general thread-safety or concurrent mutation contract is published for document objects. Give each independent generation operation its own objects or synchronize shared access.
"""),
"memory": ("Memory behavior", "Plan for PDF document copies, images and full output materialization.", """
# Memory behavior

Pages retain drawing commands and references to placed images. `Image` owns its encoded JPEG data. Tables own rows and strings. During serialization the writer copies the document, builds PDF objects and returns a complete string. `save` uses that same in-memory serialization before writing to disk.

This design does not provide a fixed memory bound or incremental PDF output. Large documents, large images, long text and multiple concurrent generations can raise peak memory well beyond final file size. Set application-specific limits on input and output size, and measure representative workloads under your deployment conditions.

No universal throughput or memory figure is promised. [Serialization](/libraries/pdf/docs/serialization/) describes the output path; [security](/libraries/pdf/docs/security/) covers untrusted input.
"""),
"security": ("PDF security", "Handle untrusted text, JPEG bytes and output paths in PDF generation.", """
# PDF security

Treat text, metadata, image bytes and file paths supplied by users as untrusted. The writer escapes PDF syntax for its supported text encoding, but it does not validate application meaning, enforce a document-size budget or make every byte sequence safe for every viewer.

Validate text encoding before generation. Limit JPEG byte size and dimensions before accepting untrusted images. A successful JPEG parse does not certify an image as harmless in every downstream renderer. Keep images alive through serialization.

Choose output destinations in application code. Restrict writable directories, apply appropriate filesystem permissions and avoid deriving a path directly from user input. `save` may overwrite an existing file and can leave partial output after a failure. Use an application-controlled temporary-file and rename workflow when atomic replacement is required by your environment.

This library does not provide PDF encryption, digital signatures, access control or a security certification.
"""),
"guarantees-and-limitations": ("PDF compatibility and limitations", "Version-scoped capabilities and boundaries of PDF 0.1.0.", """
# PDF compatibility and limitations

The published Registry package is `rixcpp/pdf` 0.1.0, exports target `pdf` and requires C++20. It is an MIT-licensed static library with no Rix Framework or Vix Standard dependency. The package's public source is available from the [PDF repository](https://github.com/rixcpp/pdf). No formal source or binary compatibility policy has been established for later versions.

The current version generates PDF 1.4 with pages, built-in-font text, basic drawing, tables, JPEG images and metadata. It provides complete in-memory serialization and file saving. Current documentation describes this version; it is not a permanent guarantee that internal representation or every behavior will remain unchanged.

PDF reading and editing, PDF/A, PDF/UA, forms, encryption, signing, arbitrary embedded fonts, full Unicode typography, general image decoding and incremental output are outside the described API. Automatic table pagination and a hard memory cap are not established. Compatibility with every PDF viewer is not guaranteed.

Applications must choose input limits, output destinations and filesystem policy. They must keep placed images alive and stable through serialization. This documentation covers Linux x86-64 with Clang 17; other platform combinations need their own validation.
"""),
}

for slug, (title, description, body) in pages.items():
    route = "/libraries/pdf/docs/" + slug + "/"
    path = root / slug / "index.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    content=body.strip()
    content=re.sub(r"(?m)^(#+) (.+)$",lambda m:m.group(0)+" {#"+re.sub(r"[^a-z0-9]+","-",m.group(2).lower()).strip("-")+"}",content)
    path.write_text("---\ntitle: PDF: " + title + "\ndescription: " + description + "\nroute: " + route + "\n---\n" + content + "\n")

links = "\n".join("- [" + title + "](/libraries/pdf/docs/" + slug + "/)" for slug,(title,_,_) in pages.items())
(root.parent.parent.parent / "pdf-docs.md").write_text(
    "---\ntitle: PDF documentation\ndescription: Generate PDF documents with the independent C++20 PDF library.\nroute: /libraries/pdf/docs/\n---\n"
    "# PDF documentation {#pdf-documentation}\n\n`rixcpp/pdf` generates PDF 1.4 documents from C++20. It is independent of Rix Framework. Start with [installation](/libraries/pdf/docs/installation/) and the [first document](/libraries/pdf/docs/getting-started/).\n\n"
    "## Guides {#guides}\n\n" + links + "\n\n[Complete API reference](/libraries/pdf/reference/) · [Package page](https://registry.vixcpp.com/rixcpp/pdf)\n")
