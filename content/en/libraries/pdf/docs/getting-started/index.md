---
title: PDF: First PDF document
description: Create and inspect a PDF file using the published PDF package.
route: /libraries/pdf/docs/getting-started/
---
# First PDF document {#first-pdf-document}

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
        std::cerr << saved.error().message() << '\n';
        return 1;
    }
    std::cout << "Saved hello.pdf\n";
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
