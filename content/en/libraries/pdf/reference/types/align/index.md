---
title: rix::pdf::Align
description: Declarations and use of rix::pdf::Align in PDF 0.1.0.
route: /libraries/pdf/reference/types/align/
---
# rix::pdf::Align {#api-rix-pdf-align}

Selects alignment for positioned text and table cells.

Declared in `<rix/pdf/core/Align.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#align}

```cpp
enum class Align : std::uint8_t
{
    Left,
    Center,
    Right,
    Justify
};
```

Horizontal alignment mode for text and table cells.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L28).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto alignment = rix::pdf::Align::Center;
page.text_aligned(72.0F, 700.0F, 200.0F, "Centered", alignment);
```

## Members {#members}

### `Left` {#left}

```cpp
Left
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L30).

### `Center` {#center}

```cpp
Center
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L31).

### `Right` {#right}

```cpp
Right
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L32).

### `Justify` {#justify}

```cpp
Justify
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L33).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
