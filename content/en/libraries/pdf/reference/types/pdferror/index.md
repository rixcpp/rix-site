---
title: rix::pdf::PdfError
description: Declarations and use of rix::pdf::PdfError in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdferror/
---
# rix::pdf::PdfError {#api-rix-pdf-pdferror}

Carries a PDF library error code and message.

Declared in `<rix/pdf/core/Error.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdferror}

```cpp
class PdfError
{
public:
    PdfError() = defaul;

    PdfError(PdfErrorCode code, std::string message);

    bool ok() const noexcept;

    bool has_error() const noexcept;

    PdfErrorCode code() const noexcept;

    const std::string &message() const noexcept;

    bool is(PdfErrorCode code) const noexcept;
};
```

PDF error value.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L61).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto error = rix::pdf::make_pdf_error(rix::pdf::PdfErrorCode::InvalidInput, "Invalid value");
if (error.has_error())
{
    // Inspect error.code() and error.message().
}
```

## Members {#members}

### `PdfError` {#pdferror-2}

```cpp
PdfError() = defaul;
```

Construct a success error value.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L67).

### `PdfError` {#pdferror-3}

```cpp
PdfError(PdfErrorCode code, std::string message);
```

Construct a PDF error.

Parameters: `code` (`PdfErrorCode`), `message` (`std::string`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L75).

### `ok` {#ok}

```cpp
bool ok() const noexcept;
```

Return true when this value represents success.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L82).

### `has_error` {#has-error}

```cpp
bool has_error() const noexcept;
```

Return true when this value represents failure.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L89).

### `code` {#code}

```cpp
PdfErrorCode code() const noexcept;
```

Return the stable error code.

Returns `PdfErrorCode`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L96).

### `message` {#message}

```cpp
const std::string &message() const noexcept;
```

Return the human-readable error message.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L103).

### `is` {#is}

```cpp
bool is(PdfErrorCode code) const noexcept;
```

Return true when the error code equals the given code.

Parameters: `code` (`PdfErrorCode`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L111).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
