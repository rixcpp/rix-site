---
title: rix::csv::save
description: Declarations and use of rix::csv::save in CSV 0.1.0.
route: /libraries/csv/reference/functions/save/
---
# rix::csv::save {#api-rix-csv-save}

Creates or truncates a file and writes an existing Table to it.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::save("output.csv", table);
// Handle std::ios_base::failure at the application boundary.
```

## Declarations {#declarations}

### `save` {#save}

```cpp
inline void save(const char *path,
                   const Table &table,
                   const WriteOptions &opt = {});
```

Serialise table and write it to a file.

Parameters: `path` (`const char *`), `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L936).

### `save` {#save-2}

```cpp
inline void save(const std::string &path,
                   const Table &table,
                   const WriteOptions &opt = {});
```

std::string path overload of csv::save().

Parameters: `path` (`const std::string &`), `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L957).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
