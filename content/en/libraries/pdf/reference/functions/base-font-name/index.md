---
title: rix::pdf::base_font_name
description: Declarations and use of rix::pdf::base_font_name in PDF 0.1.0.
route: /libraries/pdf/reference/functions/base-font-name/
---
# rix::pdf::base_font_name {#api-rix-pdf-base-font-name}

Return the PDF BaseFont name for a standard font.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto name = rix::pdf::base_font_name(rix::pdf::Font::HelveticaBold);
```

## Declarations {#declarations}

### `base_font_name` {#base-font-name}

```cpp
std::string_view base_font_name(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L95).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
