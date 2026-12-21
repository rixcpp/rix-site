---
title: rix::pdf::ImageColorSpace
description: Declarations and use of rix::pdf::ImageColorSpace in PDF 0.1.0.
route: /libraries/pdf/reference/types/imagecolorspace/
---
# rix::pdf::ImageColorSpace {#api-rix-pdf-imagecolorspace}

PDF image color space.

Declared in `<rix/pdf/document/Image.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#imagecolorspace}

```cpp
enum class ImageColorSpace : std::uint8_t
{
    DeviceGray,
    DeviceRGB,
    DeviceCMYK
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L42).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto space = image.color_space();
if (space == rix::pdf::ImageColorSpace::DeviceRGB)
{
    // RGB JPEG image.
}
```

## Members {#members}

### `DeviceGray` {#devicegray}

```cpp
DeviceGray
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L44).

### `DeviceRGB` {#devicergb}

```cpp
DeviceRGB
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L45).

### `DeviceCMYK` {#devicecmyk}

```cpp
DeviceCMYK
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L46).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
