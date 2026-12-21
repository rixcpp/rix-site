---
title: rix::pdf::writer::wrap_text
description: Declarations and use of rix::pdf::writer::wrap_text in PDF 0.1.0.
route: /libraries/pdf/reference/functions/writer-wrap-text/
---
# rix::pdf::writer::wrap_text {#api-rix-pdf-writer-wrap-text}

Wrap text to fit inside a maximum width.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/FontMetrics.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `wrap_text` {#wrap-text}

```cpp
std::vector<WrappedLine> wrap_text(
      std::string_view text,
      Font font,
      Point size,
      Point max_width);
```

Parameters: `text` (`std::string_view`), `font` (`Font`), `size` (`Point`), `max_width` (`Point`).

Returns `std::vector<WrappedLine>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontMetrics.hpp#L79).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
