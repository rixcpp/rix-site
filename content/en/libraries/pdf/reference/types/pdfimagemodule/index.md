---
title: rix::pdf::PdfImageModule
description: Declarations and use of rix::pdf::PdfImageModule in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdfimagemodule/
---
# rix::pdf::PdfImageModule {#api-rix-pdf-pdfimagemodule}

Loads encoded JPEG bytes or a JPEG file into an owning Image result.

Declared in `<rix/pdf/PdfModule.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdfimagemodule}

```cpp
class PdfImageModule
{
public:
    PdfResult<Image> load_jpeg(
            std::string_view path) const;

    PdfResult<Image> from_jpeg_bytes(
            std::vector<std::uint8_t> bytes) const;
};
```

PDF image helpers exposed through rix.pdf.image.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L106).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto loaded = rix::pdf::module().image.load_jpeg("photo.jpg");
if (loaded.failed())
{
    // Inspect loaded.error().
}
```

## Members {#members}

### `load_jpeg` {#load-jpeg}

```cpp
PdfResult<Image> load_jpeg(
        std::string_view path) const;
```

Load a JPEG image from a file.

Parameters: `path` (`std::string_view`).

Returns `PdfResult<Image>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L115).

### `from_jpeg_bytes` {#from-jpeg-bytes}

```cpp
PdfResult<Image> from_jpeg_bytes(
        std::vector<std::uint8_t> bytes) const;
```

Create a JPEG image from encoded bytes.

Parameters: `bytes` (`std::vector<std::uint8_t>`).

Returns `PdfResult<Image>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L124).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
