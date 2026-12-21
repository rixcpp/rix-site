---
title: rix::pdf::millimeters
description: Declarations and use of rix::pdf::millimeters in PDF 0.1.0.
route: /libraries/pdf/reference/functions/millimeters/
---
# rix::pdf::millimeters {#api-rix-pdf-millimeters}

Convert millimeters to PDF points.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::Point width = rix::pdf::millimeters(25.0F);
```

## Declarations {#declarations}

### `millimeters` {#millimeters}

```cpp
constexpr Point millimeters(float value) noexcept;
```

Parameters: `value` (`float`).

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L57).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
