---
title: pdf::PageSize
description: Declarations and use of pdf::PageSize in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-pagesize/
---
# pdf::PageSize {#api-pdf-pagesize}

Page size in points (1 pt = 1/72 inch)

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pagesize}

```cpp
struct PageSize
{
public:
    float width;

    float height;

    static constexpr PageSize A4();

    static constexpr PageSize A3();

    static constexpr PageSize Letter();

    static constexpr PageSize Legal();

    static constexpr PageSize custom(float w, float h);
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L111).

## Members {#members}

### `width` {#width}

```cpp
float width;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L113).

### `height` {#height}

```cpp
float height;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L114).

### `A4` {#a4}

```cpp
static constexpr PageSize A4();
```

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L116).

### `A3` {#a3}

```cpp
static constexpr PageSize A3();
```

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L117).

### `Letter` {#letter}

```cpp
static constexpr PageSize Letter();
```

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L118).

### `Legal` {#legal}

```cpp
static constexpr PageSize Legal();
```

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L119).

### `custom` {#custom}

```cpp
static constexpr PageSize custom(float w, float h);
```

Parameters: `w` (`float`), `h` (`float`).

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L120).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
