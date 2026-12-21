---
title: RIXCPP_CSV_VERSION_MINOR
description: Declarations and use of RIXCPP_CSV_VERSION_MINOR in CSV 0.1.0.
route: /libraries/csv/reference/constants/rixcpp-csv-version-minor/
---
# RIXCPP_CSV_VERSION_MINOR {#api-rixcpp-csv-version-minor}

Header version minor component. The header version and published package version differ.

**Version label discrepancy.** This header reports 2.0.0; the Registry package is 0.1.0. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int header_minor = RIXCPP_CSV_VERSION_MINOR;
```

## Declarations {#declarations}

### `RIXCPP_CSV_VERSION_MINOR` {#rixcpp-csv-version-minor}

```cpp
#define RIXCPP_CSV_VERSION_MINOR 0
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L43).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
