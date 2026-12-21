---
title: rix::pdf::is_standard_font
description: Declarations and use of rix::pdf::is_standard_font in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-standard-font/
---
# rix::pdf::is_standard_font {#api-rix-pdf-is-standard-font}

Return true when the font belongs to the 14 standard PDF fonts.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool standard = rix::pdf::is_standard_font(rix::pdf::Font::Helvetica);
```

## Declarations {#declarations}

### `is_standard_font` {#is-standard-font}

```cpp
bool is_standard_font(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L151).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
