---
title: PDF: Coordinates and units
description: Use PDF points, margins and the page coordinate system.
route: /libraries/pdf/docs/coordinates-and-units/
---
# Coordinates and units {#coordinates-and-units}

Coordinates are PDF points: 72 points equal one inch. `rix::pdf::Point` is a `float`. Helpers include `inches`, `millimeters` and `centimeters`, with inverse conversion functions. The page drawing interface uses an origin at the lower-left of the page; positive X goes right and positive Y goes up. `y_top()` returns the upper content edge after subtracting the top margin.

```cpp
auto &page = document.add_page();
const auto x = page.x_left();
const auto y = page.y_top();
page.line(x, y, x + rix::pdf::inches(2.0F), y);
```

The unit helpers convert numbers; they do not enforce that a coordinate lies on the page. For right and bottom edges use the corresponding page accessors and check dimensions before drawing. [Page reference](/libraries/pdf/reference/types/page/) lists the drawing operations.
