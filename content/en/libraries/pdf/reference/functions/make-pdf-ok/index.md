---
title: rix::pdf::make_pdf_ok
description: Declarations and use of rix::pdf::make_pdf_ok in PDF 0.1.0.
route: /libraries/pdf/reference/functions/make-pdf-ok/
---
# rix::pdf::make_pdf_ok {#api-rix-pdf-make-pdf-ok}

Create a success PDF error value.

Declared in `<rix/pdf/core/Error.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto error = rix::pdf::make_pdf_ok();
if (error.ok())
{
    // No PDF error is present.
}
```

## Declarations {#declarations}

### `make_pdf_ok` {#make-pdf-ok}

```cpp
PdfError make_pdf_ok();
```

Returns `PdfError`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Error.hpp#L131).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
