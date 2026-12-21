---
title: rix::csv::load
description: Declarations and use of rix::csv::load in CSV 0.1.0.
route: /libraries/csv/reference/functions/load/
---
# rix::csv::load {#api-rix-csv-load}

Opens a path and parses the file into a complete Table.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
try
{
    auto table = rix::csv::load("data.csv");
}
catch (const std::ios_base::failure &error)
{
    // Handle the file failure.
}
```

## Declarations {#declarations}

### `load` {#load}

```cpp
inline Table load(const char *path, const Options &opt = {});
```

Open a file by path and parse its contents as CSV.

Parameters: `path` (`const char *`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L899).

### `load` {#load-2}

```cpp
inline Table load(const std::string &path,
                                  const Options &opt = {});
```

std::string path overload of csv::load().

Parameters: `path` (`const std::string &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L915).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
