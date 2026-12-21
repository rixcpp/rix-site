---
title: rix::pdf::POINTS_PER_INCH
description: Declarations and use of rix::pdf::POINTS_PER_INCH in PDF 0.1.0.
route: /libraries/pdf/reference/constants/points-per-inch/
---
# rix::pdf::POINTS_PER_INCH {#api-rix-pdf-points-per-inch}

Number of PDF points per inch.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::Point inches_in_points = rix::pdf::POINTS_PER_INCH;
```

## Declarations {#declarations}

### `POINTS_PER_INCH` {#points-per-inch}

```cpp
inline constexpr Point POINTS_PER_INCH = 72.0F;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L33).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
