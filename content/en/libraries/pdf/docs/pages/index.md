---
title: PDF: Pages and page sizes
description: Create PDF pages with standard or custom dimensions and margins.
route: /libraries/pdf/docs/pages/
---
# Pages and page sizes {#pages-and-page-sizes}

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
