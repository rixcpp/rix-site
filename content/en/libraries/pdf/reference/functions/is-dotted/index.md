---
title: rix::pdf::is_dotted
description: Declarations and use of rix::pdf::is_dotted in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-dotted/
---
# rix::pdf::is_dotted {#api-rix-pdf-is-dotted}

Return true when the line style is dotted.

Declared in `<rix/pdf/core/LineStyle.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool dotted = rix::pdf::is_dotted(rix::pdf::LineStyle::Dotted);
```

## Declarations {#declarations}

### `is_dotted` {#is-dotted}

```cpp
constexpr bool is_dotted(LineStyle style) noexcept;
```

Parameters: `style` (`LineStyle`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L84).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
