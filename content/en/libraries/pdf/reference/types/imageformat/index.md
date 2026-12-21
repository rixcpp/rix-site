---
title: rix::pdf::ImageFormat
description: Declarations and use of rix::pdf::ImageFormat in PDF 0.1.0.
route: /libraries/pdf/reference/types/imageformat/
---
# rix::pdf::ImageFormat {#api-rix-pdf-imageformat}

Supported image format.

Declared in `<rix/pdf/document/Image.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#imageformat}

```cpp
enum class ImageFormat : std::uint8_t
{
    Jpeg
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L34).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
if (image.format() == rix::pdf::ImageFormat::Jpeg)
{
    // Image contains JPEG data.
}
```

## Members {#members}

### `Jpeg` {#jpeg}

```cpp
Jpeg
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L36).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
