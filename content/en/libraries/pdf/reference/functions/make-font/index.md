---
title: rix::pdf::make_font
description: Declarations and use of rix::pdf::make_font in PDF 0.1.0.
route: /libraries/pdf/reference/functions/make-font/
---
# rix::pdf::make_font {#api-rix-pdf-make-font}

Return a standard font from a family and style.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto font = rix::pdf::make_font(rix::pdf::FontFamily::Helvetica, rix::pdf::FontStyle::Bold);
```

## Declarations {#declarations}

### `make_font` {#make-font}

```cpp
Font make_font(
      FontFamily family,
      FontStyle style = FontStyle::Regular) noexcept;
```

Parameters: `family` (`FontFamily`), `style` (`FontStyle`).

Returns `Font`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L85).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
