---
title: rix::pdf::is_solid
description: Declarations and use of rix::pdf::is_solid in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-solid/
---
# rix::pdf::is_solid {#api-rix-pdf-is-solid}

Return true when the line style is solid.

Declared in `<rix/pdf/core/LineStyle.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool solid = rix::pdf::is_solid(rix::pdf::LineStyle::Solid);
```

## Declarations {#declarations}

### `is_solid` {#is-solid}

```cpp
constexpr bool is_solid(LineStyle style) noexcept;
```

Parameters: `style` (`LineStyle`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L62).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
