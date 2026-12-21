---
title: pdf::Image
description: Declarations and use of pdf::Image in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-image/
---
# pdf::Image {#api-pdf-image}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#image}

```cpp
struct Image
{
public:
    std::vector<uint8_t> data;

    int width = 0;

    int height = 0;

    int components = 3;

    static Image load_jpeg(const std::string &path);

    static Image from_jpeg_bytes(std::vector<uint8_t> bytes);
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L373).

## Members {#members}

### `data` {#data}

```cpp
std::vector<uint8_t> data;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L375).

### `width` {#width}

```cpp
int width = 0;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L376).

### `height` {#height}

```cpp
int height = 0;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L377).

### `components` {#components}

```cpp
int components = 3;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L378).

### `load_jpeg` {#load-jpeg}

```cpp
static Image load_jpeg(const std::string &path);
```

Load JPEG from file (reads raw bytes + parses SOF0 for dimensions)

Parameters: `path` (`const std::string &`).

Returns `Image`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L381).

### `from_jpeg_bytes` {#from-jpeg-bytes}

```cpp
static Image from_jpeg_bytes(std::vector<uint8_t> bytes);
```

Load JPEG from memory buffer

Parameters: `bytes` (`std::vector<uint8_t>`).

Returns `Image`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L395).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
