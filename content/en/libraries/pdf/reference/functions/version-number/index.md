---
title: rix::pdf::version_number
description: Declarations and use of rix::pdf::version_number in PDF 0.1.0.
route: /libraries/pdf/reference/functions/version-number/
---
# rix::pdf::version_number {#api-rix-pdf-version-number}

Return the encoded rix/pdf package version number.

Declared in `<rix/pdf/Version.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int encoded = rix::pdf::version_number();
```

## Declarations {#declarations}

### `version_number` {#version-number}

```cpp
int version_number() noexcept;
```

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/Version.hpp#L63).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
