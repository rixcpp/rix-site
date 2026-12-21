---
title: rix::pdf::LineStyle
description: Declarations and use of rix::pdf::LineStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/linestyle/
---
# rix::pdf::LineStyle {#api-rix-pdf-linestyle}

Stroke pattern used when drawing lines and borders.

Declared in `<rix/pdf/core/LineStyle.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#linestyle}

```cpp
enum class LineStyle : std::uint8_t
{
    Solid,
    Dashed,
    Dotted
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L28).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
page.line(72.0F, 700.0F, 240.0F, 700.0F, 1.0F,
          rix::pdf::Color::black(), rix::pdf::LineStyle::Dashed);
```

## Members {#members}

### `Solid` {#solid}

```cpp
Solid
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L30).

### `Dashed` {#dashed}

```cpp
Dashed
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L31).

### `Dotted` {#dotted}

```cpp
Dotted
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L32).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
