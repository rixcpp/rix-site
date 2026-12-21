---
title: rix::pdf::points_to_inches
description: Declarations and use of rix::pdf::points_to_inches in PDF 0.1.0.
route: /libraries/pdf/reference/functions/points-to-inches/
---
# rix::pdf::points_to_inches {#api-rix-pdf-points-to-inches}

Convert PDF points to inches.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
float inches = rix::pdf::points_to_inches(144.0F);
```

## Declarations {#declarations}

### `points_to_inches` {#points-to-inches}

```cpp
constexpr float points_to_inches(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L79).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
