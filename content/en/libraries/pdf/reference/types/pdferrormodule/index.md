---
title: rix::pdf::PdfErrorModule
description: Declarations and use of rix::pdf::PdfErrorModule in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdferrormodule/
---
# rix::pdf::PdfErrorModule {#api-rix-pdf-pdferrormodule}

Creates and inspects PDF library error values through module().error.

Declared in `<rix/pdf/PdfModule.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdferrormodule}

```cpp
class PdfErrorModule
{
public:
    PdfError none() const;

    PdfError make(
            PdfErrorCode code,
            std::string message) const;

    std::string_view to_string(
            PdfErrorCode code) const noexcept;

    std::string_view to_string(
            const PdfError &error) const noexcept;

    bool ok(const PdfError &error) const noexcept;

    bool failed(const PdfError &error) const noexcept;

    bool is(
            const PdfError &error,
            PdfErrorCode code) const noexcept;
};
```

PDF error helpers exposed through rix.pdf.error.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L36).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto error = rix::pdf::module().error.make(rix::pdf::PdfErrorCode::InvalidInput, "Invalid value");
if (rix::pdf::module().error.failed(error))
{
    // Report the error.
}
```

## Members {#members}

### `none` {#none}

```cpp
PdfError none() const;
```

Return a success PDF error value.

Returns `PdfError`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L44).

### `make` {#make}

```cpp
PdfError make(
        PdfErrorCode code,
        std::string message) const;
```

Create a PDF error value.

Parameters: `code` (`PdfErrorCode`), `message` (`std::string`).

Returns `PdfError`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L53).

### `to_string` {#to-string}

```cpp
std::string_view to_string(
        PdfErrorCode code) const noexcept;
```

Convert a PDF error code to a stable string.

Parameters: `code` (`PdfErrorCode`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L63).

### `to_string` {#to-string-2}

```cpp
std::string_view to_string(
        const PdfError &error) const noexcept;
```

Convert a PDF error value to a stable string.

Parameters: `error` (`const PdfError &`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L72).

### `ok` {#ok}

```cpp
bool ok(const PdfError &error) const noexcept;
```

Return true when the error is success.

Parameters: `error` (`const PdfError &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L81).

### `failed` {#failed}

```cpp
bool failed(const PdfError &error) const noexcept;
```

Return true when the error is failure.

Parameters: `error` (`const PdfError &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L89).

### `is` {#is}

```cpp
bool is(
        const PdfError &error,
        PdfErrorCode code) const noexcept;
```

Return true when the error has the given code.

Parameters: `error` (`const PdfError &`), `code` (`PdfErrorCode`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L98).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
