---
title: pdf::BorderStyle
description: Declarations and use of pdf::BorderStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-borderstyle/
---
# pdf::BorderStyle {#api-pdf-borderstyle}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#borderstyle}

```cpp
struct BorderStyle
{
public:
    bool top = true;

    bool bottom = true;

    bool left = true;

    bool right = true;

    float width = 0.5f;

    Color color = Color::black();
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L139).

## Members {#members}

### `top` {#top}

```cpp
bool top = true;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L141).

### `bottom` {#bottom}

```cpp
bool bottom = true;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L142).

### `left` {#left}

```cpp
bool left = true;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L143).

### `right` {#right}

```cpp
bool right = true;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L144).

### `width` {#width}

```cpp
float width = 0.5f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L145).

### `color` {#color}

```cpp
Color color = Color::black();
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L146).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
