---
title: rix::pdf::font_style
description: Declarations and use of rix::pdf::font_style in PDF 0.1.0.
route: /libraries/pdf/reference/functions/font-style/
---
# rix::pdf::font_style {#api-rix-pdf-font-style}

Return the style of a standard font.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto style = rix::pdf::font_style(rix::pdf::Font::TimesBold);
```

## Declarations {#declarations}

### `font_style` {#font-style}

```cpp
FontStyle font_style(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `FontStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L119).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
