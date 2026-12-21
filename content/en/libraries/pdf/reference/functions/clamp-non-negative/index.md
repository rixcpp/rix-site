---
title: rix::pdf::clamp_non_negative
description: Declarations and use of rix::pdf::clamp_non_negative in PDF 0.1.0.
route: /libraries/pdf/reference/functions/clamp-non-negative/
---
# rix::pdf::clamp_non_negative {#api-rix-pdf-clamp-non-negative}

Clamp a point value to zero when it is negative.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::Point width = rix::pdf::clamp_non_negative(-1.0F);
```

## Declarations {#declarations}

### `clamp_non_negative` {#clamp-non-negative}

```cpp
constexpr Point clamp_non_negative(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L134).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
