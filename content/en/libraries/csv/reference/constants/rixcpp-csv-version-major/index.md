---
title: RIXCPP_CSV_VERSION_MAJOR
description: Declarations and use of RIXCPP_CSV_VERSION_MAJOR in CSV 0.1.0.
route: /libraries/csv/reference/constants/rixcpp-csv-version-major/
---
# RIXCPP_CSV_VERSION_MAJOR {#api-rixcpp-csv-version-major}

Header version major component. This reports 2, while the published Registry package is 0.1.0.

**Version label discrepancy.** This header reports 2.0.0; the Registry package is 0.1.0. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int header_major = RIXCPP_CSV_VERSION_MAJOR;
```

## Declarations {#declarations}

### `RIXCPP_CSV_VERSION_MAJOR` {#rixcpp-csv-version-major}

```cpp
#define RIXCPP_CSV_VERSION_MAJOR 2
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L40).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
