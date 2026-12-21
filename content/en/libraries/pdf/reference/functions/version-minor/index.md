---
title: rix::pdf::version_minor
description: Declarations and use of rix::pdf::version_minor in PDF 0.1.0.
route: /libraries/pdf/reference/functions/version-minor/
---
# rix::pdf::version_minor {#api-rix-pdf-version-minor}

Return the rix/pdf package minor version.

Declared in `<rix/pdf/Version.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int minor = rix::pdf::version_minor();
```

## Declarations {#declarations}

### `version_minor` {#version-minor}

```cpp
int version_minor() noexcept;
```

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/Version.hpp#L43).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
