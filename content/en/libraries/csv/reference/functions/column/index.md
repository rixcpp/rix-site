---
title: rix::csv::column
description: Declarations and use of rix::csv::column in CSV 0.1.0.
route: /libraries/csv/reference/functions/column/
---
# rix::csv::column {#api-rix-csv-column}

Extract a single named column from table as a vector of strings.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto names = rix::csv::column(table, "name");
```

## Declarations {#declarations}

### `column` {#column}

```cpp
inline std::vector<std::string>
  column(const Table &table, std::string_view name);
```

Parameters: `table` (`const Table &`), `name` (`std::string_view`).

Returns `std::vector<std::string>`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1502).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
