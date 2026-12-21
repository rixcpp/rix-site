---
title: PDF library
description: Generate PDF 1.4 documents in C++ with pages, text, drawing, tables, JPEG images and metadata.
route: /libraries/pdf/
---
# PDF

`rixcpp/pdf` is a C++20 library for generating PDF documents. Build pages from text, drawing primitives, tables and JPEG images, then serialize the document or save it to a file. It is a standalone library and does not require Rix Framework.

[PDF documentation](/libraries/pdf/docs/) · [API reference](/libraries/pdf/reference/) · [Source](https://github.com/rixcpp/pdf) · [Registry package](https://registry.vixcpp.com/rixcpp/pdf)

## A first document

Install the published `rixcpp/pdf` package in a native Vix project:

```terminal
$ vix new pdf-example
$ cd pdf-example
$ vix add rixcpp/pdf
```

Replace `src/main.cpp` with:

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
        std::cerr << saved.error().message() << '\n';
        return 1;
    }
    std::cout << "Saved hello.pdf\n";
    return 0;
}
```

```terminal
$ vix run pdf-example
Saved hello.pdf
```

## Capabilities and boundaries

The document model supports multiple pages, standard page sizes and custom sizes, text with built-in PDF fonts, drawing shapes, tables, JPEG images and metadata. `write()` returns the PDF bytes in a string; `save()` writes them to a file. Both use the library's `PdfResult` or `PdfStatus` error model.

The writer emits PDF 1.4. It is not a PDF reader or editor. It does not establish arbitrary font embedding or full Unicode text support. Serialization constructs the complete output in memory. Keep an image object alive while a page refers to it.

The published Registry package is labeled **0.1.0** and exports `pdf`. It requires C++20 and is MIT licensed. [Read the API overview](/libraries/pdf/reference/) for the current public entry points.
