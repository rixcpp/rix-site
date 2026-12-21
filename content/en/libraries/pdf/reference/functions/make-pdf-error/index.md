---
title: rix::pdf::make_pdf_error
description: Declarations and use of rix::pdf::make_pdf_error in PDF 0.1.0.
route: /libraries/pdf/reference/functions/make-pdf-error/
---
# rix::pdf::make_pdf_error {#api-rix-pdf-make-pdf-error}

Create a PDF error.

Declared in `<rix/pdf/core/Error.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto error = rix::pdf::make_pdf_error(rix::pdf::PdfErrorCode::InvalidInput, "Invalid value");
```

## Declarations {#declarations}

### `make_pdf_error` {#make-pdf-error}

```cpp
PdfError make_pdf_error(
      PdfErrorCode code,
      std::string message);
```

Parameters: `code` (`PdfErrorCode`), `message` (`std::string`).

Returns `PdfError`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L140).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
