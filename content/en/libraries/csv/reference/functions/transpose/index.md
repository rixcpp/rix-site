---
title: rix::csv::transpose
description: Declarations and use of rix::csv::transpose in CSV 0.1.0.
route: /libraries/csv/reference/functions/transpose/
---
# rix::csv::transpose {#api-rix-csv-transpose}

Transpose table (rows become columns).

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto transposed = rix::csv::transpose(table);
```

## Declarations {#declarations}

### `transpose` {#transpose}

```cpp
inline Table transpose(const Table &table);
```

Parameters: `table` (`const Table &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1631).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
