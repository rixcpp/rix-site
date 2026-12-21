---
title: rix::pdf::is_bold
description: Declarations and use of rix::pdf::is_bold in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-bold/
---
# rix::pdf::is_bold {#api-rix-pdf-is-bold}

Return true when the font is bold.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool bold = rix::pdf::is_bold(rix::pdf::Font::HelveticaBold);
```

## Declarations {#declarations}

### `is_bold` {#is-bold}

```cpp
bool is_bold(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L127).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
