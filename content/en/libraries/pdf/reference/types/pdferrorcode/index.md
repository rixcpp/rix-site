---
title: rix::pdf::PdfErrorCode
description: Declarations and use of rix::pdf::PdfErrorCode in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdferrorcode/
---
# rix::pdf::PdfErrorCode {#api-rix-pdf-pdferrorcode}

Identifies expected PDF library failures. It does not cover every C++ exception.

Declared in `<rix/pdf/core/Error.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#pdferrorcode}

```cpp
enum class PdfErrorCode
{
    None,
    InvalidInput,
    InvalidState,
    InvalidPageSize,
    InvalidMargins,
    InvalidText,
    InvalidImage,
    InvalidTable,
    UnsupportedImageFormat,
    FileOpenFailed,
    FileReadFailed,
    FileWriteFailed,
    SerializationFailed,
    WriterError,
    Unknown
};
```

Stable PDF error codes.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L31).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
if (result.failed() && result.error().is(rix::pdf::PdfErrorCode::InvalidImage))
{
    // Handle invalid image input.
}
```

## Members {#members}

### `None` {#none}

```cpp
None
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L33).

### `InvalidInput` {#invalidinput}

```cpp
InvalidInput
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L35).

### `InvalidState` {#invalidstate}

```cpp
InvalidState
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L36).

### `InvalidPageSize` {#invalidpagesize}

```cpp
InvalidPageSize
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L37).

### `InvalidMargins` {#invalidmargins}

```cpp
InvalidMargins
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L38).

### `InvalidText` {#invalidtext}

```cpp
InvalidText
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L39).

### `InvalidImage` {#invalidimage}

```cpp
InvalidImage
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L40).

### `InvalidTable` {#invalidtable}

```cpp
InvalidTable
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L41).

### `UnsupportedImageFormat` {#unsupportedimageformat}

```cpp
UnsupportedImageFormat
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L43).

### `FileOpenFailed` {#fileopenfailed}

```cpp
FileOpenFailed
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L44).

### `FileReadFailed` {#filereadfailed}

```cpp
FileReadFailed
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L45).

### `FileWriteFailed` {#filewritefailed}

```cpp
FileWriteFailed
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L46).

### `SerializationFailed` {#serializationfailed}

```cpp
SerializationFailed
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L48).

### `WriterError` {#writererror}

```cpp
WriterError
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L49).

### `Unknown` {#unknown}

```cpp
Unknown
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L51).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
