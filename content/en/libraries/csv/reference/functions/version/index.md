---
title: rix::csv::version
description: Declarations and use of rix::csv::version in CSV 0.1.0.
route: /libraries/csv/reference/functions/version/
---
# rix::csv::version {#api-rix-csv-version}

Returns the header-reported version 2.0.0. The published Registry package is labeled 0.1.0; use the package version and lockfile to identify the installed artifact.

**Version label discrepancy.** This header reports 2.0.0; the Registry package is 0.1.0. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto header_version = rix::csv::version();
// This is not the Registry package version.
```

## Declarations {#declarations}

### `version` {#version}

```cpp
inline std::string version();
```

Return the library version as a "major.minor.patch" string.

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1889).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
