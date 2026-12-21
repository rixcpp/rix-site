---
title: rix::pdf::version
description: Declarations and use of rix::pdf::version in PDF 0.1.0.
route: /libraries/pdf/reference/functions/version/
---
# rix::pdf::version {#api-rix-pdf-version}

Return the rix/pdf package version string.

Declared in `<rix/pdf/Version.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto library_version = rix::pdf::version();
```

## Declarations {#declarations}

### `version` {#version}

```cpp
std::string version();
```

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/Version.hpp#L29).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
