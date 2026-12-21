---
title: pdf::TableCell
description: Declarations and use of pdf::TableCell in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-tablecell/
---
# pdf::TableCell {#api-pdf-tablecell}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#tablecell}

```cpp
struct TableCell
{
public:
    std::string text;

    Align align = Align::Left;

    Color text_color = Color::black();

    Color bg_color = Color::white();

    bool has_bg = false;

    int colspan = 1;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L433).

## Members {#members}

### `text` {#text}

```cpp
std::string text;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L435).

### `align` {#align}

```cpp
Align align = Align::Left;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L436).

### `text_color` {#text-color}

```cpp
Color text_color = Color::black();
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L437).

### `bg_color` {#bg-color}

```cpp
Color bg_color = Color::white();
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L438).

### `has_bg` {#has-bg}

```cpp
bool has_bg = false;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L439).

### `colspan` {#colspan}

```cpp
int colspan = 1;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L440).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
