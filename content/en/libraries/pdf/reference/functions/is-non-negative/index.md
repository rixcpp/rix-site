---
title: rix::pdf::is_non_negative
description: Declarations and use of rix::pdf::is_non_negative in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-non-negative/
---
# rix::pdf::is_non_negative {#api-rix-pdf-is-non-negative}

Return true when a point value is zero or positive.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool allowed = rix::pdf::is_non_negative(0.0F);
```

## Declarations {#declarations}

### `is_non_negative` {#is-non-negative}

```cpp
constexpr bool is_non_negative(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L123).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
