---
title: rix::pdf::module
description: Declarations and use of rix::pdf::module in PDF 0.1.0.
route: /libraries/pdf/reference/functions/module/
---
# rix::pdf::module {#api-rix-pdf-module}

Return the public PDF module facade.

Declared in `<rix/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto pdf = rix::pdf::module();
auto document = pdf.document();
```

## Declarations {#declarations}

### `module` {#module}

```cpp
inline constexpr PdfModule module() noexcept;
```

Returns `PdfModule`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf.hpp#L60).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
