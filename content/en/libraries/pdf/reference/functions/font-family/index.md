---
title: rix::pdf::font_family
description: Declarations and use of rix::pdf::font_family in PDF 0.1.0.
route: /libraries/pdf/reference/functions/font-family/
---
# rix::pdf::font_family {#api-rix-pdf-font-family}

Return the family of a standard font.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto family = rix::pdf::font_family(rix::pdf::Font::TimesBold);
```

## Declarations {#declarations}

### `font_family` {#font-family}

```cpp
FontFamily font_family(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `FontFamily`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L111).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
