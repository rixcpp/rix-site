---
title: rix::pdf::FontStyle
description: Declarations and use of rix::pdf::FontStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/fontstyle/
---
# rix::pdf::FontStyle {#api-rix-pdf-fontstyle}

Standard PDF font style.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#fontstyle}

```cpp
enum class FontStyle : std::uint8_t
{
    Regular,
    Bold,
    Italic,
    BoldItalic
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L40).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto font = rix::pdf::make_font(rix::pdf::FontFamily::Courier, rix::pdf::FontStyle::Italic);
```

## Members {#members}

### `Regular` {#regular}

```cpp
Regular
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L42).

### `Bold` {#bold}

```cpp
Bold
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L43).

### `Italic` {#italic}

```cpp
Italic
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L44).

### `BoldItalic` {#bolditalic}

```cpp
BoldItalic
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L45).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
