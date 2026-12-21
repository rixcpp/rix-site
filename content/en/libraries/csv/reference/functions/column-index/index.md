---
title: rix::csv::column_index
description: Declarations and use of rix::csv::column_index in CSV 0.1.0.
route: /libraries/csv/reference/functions/column-index/
---
# rix::csv::column_index {#api-rix-csv-column-index}

Return the 0-based index of column name in header, or std::nullopt if not found.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto index = rix::csv::column_index(table.front(), "name");
if (index)
{
    // Use *index as a zero-based column index.
}
```

## Declarations {#declarations}

### `column_index` {#column-index}

```cpp
inline std::optional<std::size_t>
  column_index(const Row &header, std::string_view name) noexcept;
```

Parameters: `header` (`const Row &`), `name` (`std::string_view`).

Returns `std::optional<std::size_t>`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1477).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
