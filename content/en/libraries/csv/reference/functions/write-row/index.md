---
title: rix::csv::write_row
description: Declarations and use of rix::csv::write_row in CSV 0.1.0.
route: /libraries/csv/reference/functions/write-row/
---
# rix::csv::write_row {#api-rix-csv-write-row}

Serializes one Row without a trailing line ending.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto line = rix::csv::write_row({"a", "b,c"});
// line is a,"b,c" without a final line ending.
```

## Declarations {#declarations}

### `write_row` {#write-row}

```cpp
inline std::string write_row(const Row &row,
                                             const WriteOptions &opt = {});
```

Serialise a single Row to a CSV line without a trailing line ending.

Parameters: `row` (`const Row &`), `opt` (`const WriteOptions &`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L810).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
