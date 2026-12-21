---
title: rix::pdf::version_major
description: Declarations and use of rix::pdf::version_major in PDF 0.1.0.
route: /libraries/pdf/reference/functions/version-major/
---
# rix::pdf::version_major {#api-rix-pdf-version-major}

Return the rix/pdf package major version.

Declared in `<rix/pdf/Version.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int major = rix::pdf::version_major();
```

## Declarations {#declarations}

### `version_major` {#version-major}

```cpp
int version_major() noexcept;
```

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/Version.hpp#L36).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
