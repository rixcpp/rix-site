---
title: rix::pdf::family_name
description: Declarations and use of rix::pdf::family_name in PDF 0.1.0.
route: /libraries/pdf/reference/functions/family-name/
---
# rix::pdf::family_name {#api-rix-pdf-family-name}

Return the public family name for a standard font.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto name = rix::pdf::family_name(rix::pdf::Font::Courier);
```

## Declarations {#declarations}

### `family_name` {#family-name}

```cpp
std::string_view family_name(Font font) noexcept;
```

Parameters: `font` (`Font`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L103).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
