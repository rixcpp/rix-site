---
title: rix::pdf::is_monospaced
description: Declarations and use of rix::pdf::is_monospaced in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-monospaced/
---
# rix::pdf::is_monospaced {#api-rix-pdf-is-monospaced}

Return true when the font is monospaced.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool monospaced = rix::pdf::is_monospaced(rix::pdf::Font::Courier);
```

## Declarations {#declarations}

### `is_monospaced` {#is-monospaced}

```cpp
bool is_monospaced(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L143).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
