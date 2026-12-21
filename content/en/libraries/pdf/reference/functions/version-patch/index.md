---
title: rix::pdf::version_patch
description: Declarations and use of rix::pdf::version_patch in PDF 0.1.0.
route: /libraries/pdf/reference/functions/version-patch/
---
# rix::pdf::version_patch {#api-rix-pdf-version-patch}

Return the rix/pdf package patch version.

Declared in `<rix/pdf/Version.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int patch = rix::pdf::version_patch();
```

## Declarations {#declarations}

### `version_patch` {#version-patch}

```cpp
int version_patch() noexcept;
```

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/Version.hpp#L50).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
