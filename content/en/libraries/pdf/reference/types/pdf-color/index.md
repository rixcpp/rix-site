---
title: pdf::Color
description: Declarations and use of pdf::Color in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-color/
---
# pdf::Color {#api-pdf-color}

RGB color (components 0.0–1.0)

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#color}

```cpp
struct Color
{
public:
    float r = 0.f, g = 0.f, b = 0.f;

    float r = 0.f, g = 0.f;

    float r = 0.f;

    static constexpr Color black();

    static constexpr Color white();

    static constexpr Color red();

    static constexpr Color green();

    static constexpr Color blue();

    static constexpr Color gray();

    static constexpr Color lightgray();

    static constexpr Color from_hex(uint32_t hex);
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L89).

## Members {#members}

### `b` {#b}

```cpp
float r = 0.f, g = 0.f, b = 0.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L91).

### `g` {#g}

```cpp
float r = 0.f, g = 0.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L91).

### `r` {#r}

```cpp
float r = 0.f;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L91).

### `black` {#black}

```cpp
static constexpr Color black();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L93).

### `white` {#white}

```cpp
static constexpr Color white();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L94).

### `red` {#red}

```cpp
static constexpr Color red();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L95).

### `green` {#green}

```cpp
static constexpr Color green();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L96).

### `blue` {#blue}

```cpp
static constexpr Color blue();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L97).

### `gray` {#gray}

```cpp
static constexpr Color gray();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L98).

### `lightgray` {#lightgray}

```cpp
static constexpr Color lightgray();
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L99).

### `from_hex` {#from-hex}

```cpp
static constexpr Color from_hex(uint32_t hex);
```

Parameters: `hex` (`uint32_t`).

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L100).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
