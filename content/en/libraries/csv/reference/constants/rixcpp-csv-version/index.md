---
title: RIXCPP_CSV_VERSION
description: Declarations and use of RIXCPP_CSV_VERSION in CSV 0.1.0.
route: /libraries/csv/reference/constants/rixcpp-csv-version/
---
# RIXCPP_CSV_VERSION {#api-rixcpp-csv-version}

Encoded header version. Use the Registry package identity and lockfile to identify the installed artifact.

**Version label discrepancy.** This header reports 2.0.0; the Registry package is 0.1.0. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
int encoded_header_version = RIXCPP_CSV_VERSION;
```

## Declarations {#declarations}

### `RIXCPP_CSV_VERSION` {#rixcpp-csv-version}

```cpp
#define RIXCPP_CSV_VERSION \
  (RIXCPP_CSV_VERSION_MAJOR * 10000 + RIXCPP_CSV_VERSION_MINOR * 100 + RIXCPP_CSV_VERSION_PATCH)
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L49).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
