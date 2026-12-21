---
title: rix::pdf::is_dashed
description: Declarations and use of rix::pdf::is_dashed in PDF 0.1.0.
route: /libraries/pdf/reference/functions/is-dashed/
---
# rix::pdf::is_dashed {#api-rix-pdf-is-dashed}

Return true when the line style is dashed.

Declared in `<rix/pdf/core/LineStyle.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool dashed = rix::pdf::is_dashed(rix::pdf::LineStyle::Dashed);
```

## Declarations {#declarations}

### `is_dashed` {#is-dashed}

```cpp
constexpr bool is_dashed(LineStyle style) noexcept;
```

Parameters: `style` (`LineStyle`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L73).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
