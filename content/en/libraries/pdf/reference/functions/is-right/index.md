---
title: rix::pdf::is_right
description: Declarations and use of rix::pdf::is_right in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-right/
---
# rix::pdf::is_right {#api-rix-pdf-is-right}

Return true when the alignment is right.

Declared in `<rix/pdf/core/Align.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool right = rix::pdf::is_right(rix::pdf::Align::Right);
```

## Declarations {#declarations}

### `is_right` {#is-right}

```cpp
constexpr bool is_right(Align align) noexcept;
```

Parameters: `align` (`Align`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L87).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
