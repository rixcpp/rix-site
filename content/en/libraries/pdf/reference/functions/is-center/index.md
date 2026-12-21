---
title: rix::pdf::is_center
description: Declarations and use of rix::pdf::is_center in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-center/
---
# rix::pdf::is_center {#api-rix-pdf-is-center}

Return true when the alignment is centered.

Declared in `<rix/pdf/core/Align.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool center = rix::pdf::is_center(rix::pdf::Align::Center);
```

## Declarations {#declarations}

### `is_center` {#is-center}

```cpp
constexpr bool is_center(Align align) noexcept;
```

Parameters: `align` (`Align`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L76).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
