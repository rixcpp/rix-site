---
title: rix::pdf::to_string
description: Declarations and use of rix::pdf::to_string in PDF 0.1.0.
route: /libraries/pdf/reference/functions/to-string/
---
# rix::pdf::to_string {#api-rix-pdf-to-string}

Convert an alignment value to a stable string.

Declared in `<rix/pdf/core/Align.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto label = rix::pdf::to_string(rix::pdf::Align::Left);
```

## Declarations {#declarations}

### `to_string` {#to-string}

```cpp
constexpr std::string_view to_string(Align align) noexcept;
```

Parameters: `align` (`Align`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Align.hpp#L42).

### `to_string` {#to-string-2}

```cpp
std::string_view to_string(PdfErrorCode code) noexcept;
```

Convert a PDF error code to a stable string.

Parameters: `code` (`PdfErrorCode`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L124).

### `to_string` {#to-string-3}

```cpp
constexpr std::string_view to_string(LineStyle style) noexcept;
```

Convert a line style to a stable string.

Parameters: `style` (`LineStyle`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/LineStyle.hpp#L41).

### `to_string` {#to-string-4}

```cpp
std::string_view to_string(ImageFormat format) noexcept;
```

Convert an image format to a stable string.

Parameters: `format` (`ImageFormat`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L201).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
