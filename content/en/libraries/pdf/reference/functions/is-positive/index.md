---
title: rix::pdf::is_positive
description: Declarations and use of rix::pdf::is_positive in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-positive/
---
# rix::pdf::is_positive {#api-rix-pdf-is-positive}

Return true when a point value is positive.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool positive = rix::pdf::is_positive(1.0F);
```

## Declarations {#declarations}

### `is_positive` {#is-positive}

```cpp
constexpr bool is_positive(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L112).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
