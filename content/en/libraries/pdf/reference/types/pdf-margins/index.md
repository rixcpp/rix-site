---
title: pdf::Margins
description: Declarations and use of pdf::Margins in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-margins/
---
# pdf::Margins {#api-pdf-margins}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#margins}

```cpp
struct Margins
{
public:
    float top = 72.f;

    float bottom = 72.f;

    float left = 72.f;

    float right = 72.f;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L123).

## Members {#members}

### `top` {#top}

```cpp
float top = 72.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L125).

### `bottom` {#bottom}

```cpp
float bottom = 72.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L126).

### `left` {#left}

```cpp
float left = 72.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L127).

### `right` {#right}

```cpp
float right = 72.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L128).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
