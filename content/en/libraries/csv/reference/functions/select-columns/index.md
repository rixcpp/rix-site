---
title: rix::csv::select_columns
description: Declarations and use of rix::csv::select_columns in CSV 0.1.0.
route: /libraries/csv/reference/functions/select-columns/
---
# rix::csv::select_columns {#api-rix-csv-select-columns}

Return a new Table containing only the specified columns, in the given order.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto selected = rix::csv::select_columns(table, {"name", "city"});
```

## Declarations {#declarations}

### `select_columns` {#select-columns}

```cpp
inline Table
  select_columns(const Table &table,
                 const std::vector<std::string> &columns);
```

Parameters: `table` (`const Table &`), `columns` (`const std::vector<std::string> &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1536).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
