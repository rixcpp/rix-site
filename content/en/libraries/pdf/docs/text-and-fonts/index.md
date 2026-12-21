---
title: PDF: Text and fonts
description: Place and measure PDF text with the built-in fonts.
route: /libraries/pdf/docs/text-and-fonts/
---
# Text and fonts {#text-and-fonts}

`Page::text` places one line. `text_aligned` positions text within a width using [`Align`](/libraries/pdf/reference/types/align/). `paragraph` wraps text within a width and returns the next Y position. `heading` draws a level-based heading and returns the next Y position. These methods record commands on the page; they do not paginate a document automatically.

[`TextStyle`](/libraries/pdf/reference/types/textstyle/) controls font, size, color and line height. The public `Font` enumeration includes Helvetica, Times and Courier variants, plus Symbol and ZapfDingbats. [Font helpers](/libraries/pdf/reference/types/font/) select and name them. Text metrics use the built-in font data; check a rendered document for visual fit when layout is important.

```cpp
auto &page = document.add_page();
auto style = rix::pdf::TextStyle::heading();
page.text(page.x_left(), page.y_top(), "Overview", style);
```

The writer escapes PDF syntax characters in text. Its text encoding is WinAnsi; arbitrary UTF-8 and full Unicode shaping are not established. Validate or convert application text for the supported encoding before generation. The library does not embed arbitrary fonts or provide complex script shaping.
