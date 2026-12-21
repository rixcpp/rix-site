---
title: rix::pdf::pdf_color_space_name
description: Declarations and use of rix::pdf::pdf_color_space_name in PDF 0.1.0.
route: /libraries/pdf/reference/functions/pdf-color-space-name/
---
# rix::pdf::pdf_color_space_name {#api-rix-pdf-pdf-color-space-name}

Convert an image color space to a PDF color space name.

Declared in `<rix/pdf/document/Image.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto name = rix::pdf::pdf_color_space_name(rix::pdf::ImageColorSpace::DeviceRGB);
```

## Declarations {#declarations}

### `pdf_color_space_name` {#pdf-color-space-name}

```cpp
std::string_view pdf_color_space_name(
      ImageColorSpace color_space) noexcept;
```

Parameters: `color_space` (`ImageColorSpace`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L209).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
