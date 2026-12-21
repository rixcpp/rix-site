---
title: PDF: Drawing and colors
description: Draw lines, rectangles and circles on a PDF page.
route: /libraries/pdf/docs/drawing/
---
# Drawing and colors {#drawing-and-colors}

`Page` records lines, stroked or filled rectangles, circles and horizontal rules. Positions and dimensions are in points. [`Color`](/libraries/pdf/reference/types/color/) stores RGB components and provides named colors and `from_hex`. [`LineStyle`](/libraries/pdf/reference/types/linestyle/) selects solid, dashed or dotted strokes where supported.

```cpp
auto &page = document.add_page();
page.line(72.0F, 700.0F, 240.0F, 700.0F);
page.fill_rect(72.0F, 640.0F, 80.0F, 30.0F,
               rix::pdf::Color::from_hex(0x215A93));
page.circle(210.0F, 655.0F, 15.0F);
```

`rect` strokes a rectangle; `fill_rect` fills it; `fill_stroke_rect` does both. `hrule` can use page content edges when its optional X arguments are omitted. Drawing operations do not form a general graphics or clipping engine. Check input geometry and rendered output for your layout. See [coordinates and units](/libraries/pdf/docs/coordinates-and-units/).
