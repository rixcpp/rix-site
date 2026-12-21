---
title: rix::csv::filter_rows
description: Declarations and use of rix::csv::filter_rows in CSV 0.1.0.
route: /libraries/csv/reference/functions/filter-rows/
---
# rix::csv::filter_rows {#api-rix-csv-filter-rows}

Return a new Table keeping only the rows for which pred returns true.  The header row (index 0) is always preserved.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto selected = rix::csv::filter_rows(table, [](const rix::csv::Row &row)
{
    return row.size() > 1;
});
```

## Declarations {#declarations}

### `filter_rows` {#filter-rows}

```cpp
template <RowPredicate Pred>
  [[nodiscard]] inline Table filter_rows(const Table &table, Pred &&pred);
```

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1582).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
