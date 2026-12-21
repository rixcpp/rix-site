---
title: rix::csv::rows
description: Declarations and use of rix::csv::rows in CSV 0.1.0.
route: /libraries/csv/reference/functions/rows/
---
# rix::csv::rows {#api-rix-csv-rows}

Returns a borrowed range over data rows, using the first row as header.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
for (auto row : rix::csv::rows(table))
{
    // row borrows table storage.
}
```

## Declarations {#declarations}

### `rows` {#rows}

```cpp
inline detail::TableRange rows(const Table &table) noexcept;
```

Return a forward range of RowView objects over the *data* rows of table.  The header row (index 0) is skipped automatically.

Parameters: `table` (`const Table &`).

Returns `detail::TableRange`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1462).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
