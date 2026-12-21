---
title: rix::pdf::PdfResult
description: Declarations and use of rix::pdf::PdfResult in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdfresult/
---
# rix::pdf::PdfResult {#api-rix-pdf-pdfresult}

Library-specific value-or-error result. Test success before accessing its value.

Declared in `<rix/pdf/core/Result.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdfresult}

```cpp
template <typename T>
  class PdfResult
{
public:
    using value_type = T;

    using error_type = PdfError;

    static PdfResult success(T value);

    static PdfResult failure(PdfError error);

    bool ok() const noexcept;

    bool failed() const noexcept;

    explicit operator bool() const noexcept;

    const T &value() const;

    T &value();

    T move_value();

    const PdfError &error() const noexcept;
};
```

Result object returned by PDF operations.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L47).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto bytes = rix::pdf::module().write(document);
if (bytes.ok())
{
    // bytes.value() contains PDF bytes.
}
```

## Members {#members}

### `value_type` {#value-type}

```cpp
using value_type = T;
```

Success value type.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L53).

### `error_type` {#error-type}

```cpp
using error_type = PdfError;
```

Error value type.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L58).

### `success` {#success}

```cpp
static PdfResult success(T value);
```

Create a successful result.

Parameters: `value` (`T`).

Returns `PdfResult<T>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L66).

### `failure` {#failure}

```cpp
static PdfResult failure(PdfError error);
```

Create a failed result.

Parameters: `error` (`PdfError`).

Returns `PdfResult<T>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L79).

### `ok` {#ok}

```cpp
bool ok() const noexcept;
```

Return true when the result contains a value.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L91).

### `failed` {#failed}

```cpp
bool failed() const noexcept;
```

Return true when the result contains an error.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L101).

### `operator bool` {#operator-bool}

```cpp
explicit operator bool() const noexcept;
```

Boolean conversion.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L111).

### `value` {#value}

```cpp
const T &value() const;
```

Return the success value.

Returns `const T &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L123).

### `value` {#value-2}

```cpp
T &value();
```

Return the success value.

Returns `T &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L135).

### `move_value` {#move-value}

```cpp
T move_value();
```

Move the success value out of the result.

Returns `T`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L147).

### `error` {#error}

```cpp
const PdfError &error() const noexcept;
```

Return the PDF error.

Returns `const PdfError &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Result.hpp#L159).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
