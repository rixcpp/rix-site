---
title: rix::csv::parse
description: Declarations and use of rix::csv::parse in CSV 0.1.0.
route: /libraries/csv/reference/functions/parse/
---
# rix::csv::parse {#api-rix-csv-parse}

Parses a string or input stream into a complete owning Table. The stream overload reads in chunks but still retains the full table.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::Options options;
options.max_field_size = 4096;
auto table = rix::csv::parse(input, options);
```

## Declarations {#declarations}

### `parse` {#parse}

```cpp
inline Table parse(const std::string &text,
                                   const Options &opt = {});
```

Parse a CSV document from a std::string.

Parameters: `text` (`const std::string &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L756).

### `parse` {#parse-2}

```cpp
inline Table parse(std::istream &input,
                                   const Options &opt = {});
```

Parse a CSV document from a std::istream.

Parameters: `input` (`std::istream &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L785).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
