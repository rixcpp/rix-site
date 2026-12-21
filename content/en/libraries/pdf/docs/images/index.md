---
title: PDF: JPEG images
description: Load and place JPEG images with correct lifetime handling.
route: /libraries/pdf/docs/images/
---
# JPEG images {#jpeg-images}

[`Image::load_jpeg`](/libraries/pdf/reference/types/image/#load-jpeg) reads a JPEG file. `from_jpeg_bytes` takes encoded bytes. Both return `PdfResult<Image>`; check failure before using the value. `Image` owns encoded bytes and reports dimensions, component count and color space. The published writer supports JPEG embedding; PNG and general image decoding are outside this interface.

`Page::image` places an image at explicit dimensions. `image_fit` scales it to fit a box while preserving aspect ratio. The page records a **borrowed pointer** to the `Image`. Keep the object alive at a stable address until `write` or `save` completes. Moving or destroying it earlier leaves an invalid pointer. A vector that reallocates its elements is not a stable storage location for images referenced by pages.

```cpp
auto loaded = rix::pdf::Image::load_jpeg("photo.jpg");
if (loaded.failed())
{
    // Report loaded.error() and stop this document operation.
}
// Keep the resulting Image alive until serialization finishes.
```

Image parsing validates representative JPEG structure and dimensions, but this is not a guarantee for every malformed image or every PDF viewer. Limit input size and test unusual JPEG characteristics in your deployment. See [resource ownership](/libraries/pdf/docs/resource-ownership/) and [security](/libraries/pdf/docs/security/).
