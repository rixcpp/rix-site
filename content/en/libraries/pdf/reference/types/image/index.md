---
title: rix::pdf::Image
description: Declarations and use of rix::pdf::Image in PDF 0.1.0.
route: /libraries/pdf/reference/types/image/
---
# rix::pdf::Image {#api-rix-pdf-image}

Owns encoded JPEG bytes and dimensions. Page::image and image_fit retain a pointer to it.

Declared in `<rix/pdf/document/Image.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#image}

```cpp
class Image
{
public:
    Image() = default;

    Image(
            ImageFormat format,
            std::vector<std::uint8_t> data,
            int width,
            int height,
            int components);

    static PdfResult<Image> load_jpeg(
            std::string_view path);

    static PdfResult<Image> from_jpeg_bytes(
            std::vector<std::uint8_t> bytes);

    bool valid() const noexcept;

    ImageFormat format() const noexcept;

    const std::vector<std::uint8_t> &data() const noexcept;

    int width() const noexcept;

    int height() const noexcept;

    int components() const noexcept;

    ImageColorSpace color_space() const noexcept;

    float aspect_ratio() const noexcept;

    bool grayscale() const noexcept;

    bool rgb() const noexcept;

    bool cmyk() const noexcept;
};
```

Image data that can be embedded in a PDF document.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L56).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto loaded = rix::pdf::Image::load_jpeg("photo.jpg");
if (loaded.failed())
{
    // Handle loaded.error().
}
// Keep the Image alive at a stable address until serialization.
```

## Members {#members}

### `Image` {#image-2}

```cpp
Image() = default;
```

Construct an empty image.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L62).

### `Image` {#image-3}

```cpp
Image(
        ImageFormat format,
        std::vector<std::uint8_t> data,
        int width,
        int height,
        int components);
```

Construct an image from validated data.

Parameters: `format` (`ImageFormat`), `data` (`std::vector<std::uint8_t>`), `width` (`int`), `height` (`int`), `components` (`int`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L73).

### `load_jpeg` {#load-jpeg}

```cpp
static PdfResult<Image> load_jpeg(
        std::string_view path);
```

Load a JPEG image from a file.

Parameters: `path` (`std::string_view`).

Returns `PdfResult<Image>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L86).

### `from_jpeg_bytes` {#from-jpeg-bytes}

```cpp
static PdfResult<Image> from_jpeg_bytes(
        std::vector<std::uint8_t> bytes);
```

Create a JPEG image from encoded bytes.

Parameters: `bytes` (`std::vector<std::uint8_t>`).

Returns `PdfResult<Image>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L95).

### `valid` {#valid}

```cpp
bool valid() const noexcept;
```

Return true when this image contains usable data.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L103).

### `format` {#format}

```cpp
ImageFormat format() const noexcept;
```

Return the image format.

Returns `ImageFormat`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L110).

### `data` {#data}

```cpp
const std::vector<std::uint8_t> &data() const noexcept;
```

Return the encoded image bytes.

Returns `const std::vector<std::uint8_t> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L117).

### `width` {#width}

```cpp
int width() const noexcept;
```

Return the image width in pixels.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L124).

### `height` {#height}

```cpp
int height() const noexcept;
```

Return the image height in pixels.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L131).

### `components` {#components}

```cpp
int components() const noexcept;
```

Return the number of color components.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L140).

### `color_space` {#color-space}

```cpp
ImageColorSpace color_space() const noexcept;
```

Return the PDF color space for this image.

Returns `ImageColorSpace`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L147).

### `aspect_ratio` {#aspect-ratio}

```cpp
float aspect_ratio() const noexcept;
```

Return the image aspect ratio.

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L154).

### `grayscale` {#grayscale}

```cpp
bool grayscale() const noexcept;
```

Return true when this image is grayscale.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L161).

### `rgb` {#rgb}

```cpp
bool rgb() const noexcept;
```

Return true when this image is RGB.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L168).

### `cmyk` {#cmyk}

```cpp
bool cmyk() const noexcept;
```

Return true when this image is CMYK.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Image.hpp#L175).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
