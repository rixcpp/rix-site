---
title: rix::csv::describe
description: Declarations and use of rix::csv::describe in CSV 0.1.0.
route: /libraries/csv/reference/functions/describe/
---
# rix::csv::describe {#api-rix-csv-describe}

Return a human-readable summary of table suitable for debugging.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
std::cout << rix::csv::describe(table) << '\n';
```

## Declarations {#declarations}

### `describe` {#describe}

```cpp
inline std::string describe(
      const Table &table,
      std::size_t max_rows = 5);
```

Parameters: `table` (`const Table &`), `max_rows` (`std::size_t`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1851).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
