---
title: pdf::TextStyle
description: Declarations and use of pdf::TextStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-textstyle/
---
# pdf::TextStyle {#api-pdf-textstyle}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#textstyle}

```cpp
struct TextStyle
{
public:
    Font font = Font::Helvetica;

    float size = 12.f;

    Color color = Color::black();

    float line_height = 1.2f;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L131).

## Members {#members}

### `font` {#font}

```cpp
Font font = Font::Helvetica;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L133).

### `size` {#size}

```cpp
float size = 12.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L134).

### `color` {#color}

```cpp
Color color = Color::black();
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L135).

### `line_height` {#line-height}

```cpp
float line_height = 1.2f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L136).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
