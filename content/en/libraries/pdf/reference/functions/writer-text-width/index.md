---
title: rix::pdf::writer::text_width
description: Declarations and use of rix::pdf::writer::text_width in PDF 0.1.0.
route: /libraries/pdf/reference/functions/writer-text-width/
---
# rix::pdf::writer::text_width {#api-rix-pdf-writer-text-width}

Compute the width of text in PDF points.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/FontMetrics.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `text_width` {#text-width}

```cpp
Point text_width(
      std::string_view text,
      Font font,
      Point size) noexcept;
```

Parameters: `text` (`std::string_view`), `font` (`Font`), `size` (`Point`).

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontMetrics.hpp#L63).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
