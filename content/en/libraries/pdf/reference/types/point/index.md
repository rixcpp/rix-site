---
title: rix::pdf::Point
description: Declarations and use of rix::pdf::Point in PDF 0.1.0.
route: /libraries/pdf/reference/types/point/
---
# rix::pdf::Point {#api-rix-pdf-point}

A float representing PDF points. One point is 1/72 inch.

Declared in `<rix/pdf/core/Units.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#point}

```cpp
using Point = float;
```

PDF point value.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Units.hpp#L28).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::Point width = rix::pdf::inches(2.0F);
```

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
