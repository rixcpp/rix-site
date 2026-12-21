---
title: pdf::TableStyle
description: Declarations and use of pdf::TableStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-tablestyle/
---
# pdf::TableStyle {#api-pdf-tablestyle}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#tablestyle}

```cpp
struct TableStyle
{
public:
    Font font = Font::Helvetica;

    float font_size = 10.f;

    Font header_font = Font::HelveticaBold;

    float header_size = 10.f;

    float row_height = 20.f;

    float cell_padding = 4.f;

    BorderStyle border;

    Color stripe_color = Color::from_hex(0xF2F2F2);

    bool stripe_rows = true;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L452).

## Members {#members}

### `font` {#font}

```cpp
Font font = Font::Helvetica;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L454).

### `font_size` {#font-size}

```cpp
float font_size = 10.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L455).

### `header_font` {#header-font}

```cpp
Font header_font = Font::HelveticaBold;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L456).

### `header_size` {#header-size}

```cpp
float header_size = 10.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L457).

### `row_height` {#row-height}

```cpp
float row_height = 20.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L458).

### `cell_padding` {#cell-padding}

```cpp
float cell_padding = 4.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L459).

### `border` {#border}

```cpp
BorderStyle border;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L460).

### `stripe_color` {#stripe-color}

```cpp
Color stripe_color = Color::from_hex(0xF2F2F2);
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L461).

### `stripe_rows` {#stripe-rows}

```cpp
bool stripe_rows = true;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L462).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
