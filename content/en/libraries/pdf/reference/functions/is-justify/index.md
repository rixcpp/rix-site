---
title: rix::pdf::is_justify
description: Declarations and use of rix::pdf::is_justify in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-justify/
---
# rix::pdf::is_justify {#api-rix-pdf-is-justify}

Return true when the alignment is justified.

Declared in `<rix/pdf/core/Align.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool justify = rix::pdf::is_justify(rix::pdf::Align::Justify);
```

## Declarations {#declarations}

### `is_justify` {#is-justify}

```cpp
constexpr bool is_justify(Align align) noexcept;
```

Parameters: `align` (`Align`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L98).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
