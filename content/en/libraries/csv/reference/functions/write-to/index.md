---
title: rix::csv::write_to
description: Declarations and use of rix::csv::write_to in CSV 0.1.0.
route: /libraries/csv/reference/functions/write-to/
---
# rix::csv::write_to {#api-rix-csv-write-to}

Writes an existing Table to an output stream one row at a time.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::write_to(output, table);
if (!output.good())
{
    // Handle the stream failure.
}
```

## Declarations {#declarations}

### `write_to` {#write-to}

```cpp
inline void write_to(std::ostream &output,
                       const Table &table,
                       const WriteOptions &opt = {});
```

Write a Table to a std::ostream row by row without building a complete in-memory string.

Parameters: `output` (`std::ostream &`), `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L867).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
