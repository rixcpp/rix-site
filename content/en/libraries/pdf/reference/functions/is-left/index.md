---
title: rix::pdf::is_left
description: Declarations and use of rix::pdf::is_left in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-left/
---
# rix::pdf::is_left {#api-rix-pdf-is-left}

Return true when the alignment is left.

Declared in `<rix/pdf/core/Align.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool left = rix::pdf::is_left(rix::pdf::Align::Left);
```

## Declarations {#declarations}

### `is_left` {#is-left}

```cpp
constexpr bool is_left(Align align) noexcept;
```

Parameters: `align` (`Align`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L65).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
