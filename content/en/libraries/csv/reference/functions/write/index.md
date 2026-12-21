---
title: rix::csv::write
description: Declarations and use of rix::csv::write in CSV 0.1.0.
route: /libraries/csv/reference/functions/write/
---
# rix::csv::write {#api-rix-csv-write}

Serializes a complete Table to a string, appending the configured line ending after each row.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::Table table = {{"a", "b"}};
auto bytes = rix::csv::write(table);
```

## Declarations {#declarations}

### `write` {#write}

```cpp
inline std::string write(const Table &table,
                                         const WriteOptions &opt = {});
```

Serialise a full Table to a CSV string.

Parameters: `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L834).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
