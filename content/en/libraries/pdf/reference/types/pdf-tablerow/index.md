---
title: pdf::TableRow
description: Declarations and use of pdf::TableRow in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-tablerow/
---
# pdf::TableRow {#api-pdf-tablerow}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#tablerow}

```cpp
struct TableRow
{
public:
    std::vector<TableCell> cells;

    bool is_header = false;

    Color header_bg = Color::from_hex(0x2c3e50);

    Color header_fg = Color::white();

    float height = 0.f;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L443).

## Members {#members}

### `cells` {#cells}

```cpp
std::vector<TableCell> cells;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L445).

### `is_header` {#is-header}

```cpp
bool is_header = false;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L446).

### `header_bg` {#header-bg}

```cpp
Color header_bg = Color::from_hex(0x2c3e50);
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L447).

### `header_fg` {#header-fg}

```cpp
Color header_fg = Color::white();
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L448).

### `height` {#height}

```cpp
float height = 0.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L449).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
