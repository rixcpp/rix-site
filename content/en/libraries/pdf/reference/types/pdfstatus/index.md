---
title: rix::pdf::PdfStatus
description: Declarations and use of rix::pdf::PdfStatus in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdfstatus/
---
# rix::pdf::PdfStatus {#api-rix-pdf-pdfstatus}

Library-specific status for operations without a returned value.

Declared in `<rix/pdf/core/Result.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdfstatus}

```cpp
class PdfStatus
{
public:
    static PdfStatus success();

    static PdfStatus failure(PdfError error);

    bool ok() const noexcept;

    bool failed() const noexcept;

    explicit operator bool() const noexcept;

    const PdfError &error() const noexcept;
};
```

Result object for operations that only return success or failure.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L180).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto saved = rix::pdf::module().save(document, "out.pdf");
if (saved.failed())
{
    // Inspect saved.error().
}
```

## Members {#members}

### `success` {#success}

```cpp
static PdfStatus success();
```

Create a successful status.

Returns `PdfStatus`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L188).

### `failure` {#failure}

```cpp
static PdfStatus failure(PdfError error);
```

Create a failed status.

Parameters: `error` (`PdfError`).

Returns `PdfStatus`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L199).

### `ok` {#ok}

```cpp
bool ok() const noexcept;
```

Return true when the operation succeeded.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L211).

### `failed` {#failed}

```cpp
bool failed() const noexcept;
```

Return true when the operation failed.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L221).

### `operator bool` {#operator-bool}

```cpp
explicit operator bool() const noexcept;
```

Boolean conversion.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L231).

### `error` {#error}

```cpp
const PdfError &error() const noexcept;
```

Return the PDF error.

Returns `const PdfError &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L241).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
