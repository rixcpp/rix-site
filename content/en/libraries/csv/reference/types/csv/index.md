---
title: rix::csv::Csv
description: Declarations and use of rix::csv::Csv in CSV 0.1.0.
route: /libraries/csv/reference/types/csv/
---
# rix::csv::Csv {#api-rix-csv-csv}

Facade around the free parse, write and file operations.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#csv}

```cpp
class Csv
{
public:
    Table parse(const std::string &text,
                                  const Options &opt = {}) const;

    Table parse(std::istream &input,
                                  const Options &opt = {}) const;

    std::string write(const Table &table,
                                        const WriteOptions &opt = {}) const;

    std::string write_row(const Row &row,
                                            const WriteOptions &opt = {}) const;

    void write_to(std::ostream &output,
                      const Table &table,
                      const WriteOptions &opt = {}) const;

    Table load(const std::string &path,
                                 const Options &opt = {}) const;

    void save(const std::string &path,
                  const Table &table,
                  const WriteOptions &opt = {}) const;

    std::string version() const;
};
```

Object-style CSV API for rix/csv.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1926).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::Csv csv;
auto table = csv.parse(input);
```

## Members {#members}

### `parse` {#parse}

```cpp
Table parse(const std::string &text,
                              const Options &opt = {}) const;
```

Parse a CSV document from a string.

Parameters: `text` (`const std::string &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1932).

### `parse` {#parse-2}

```cpp
Table parse(std::istream &input,
                              const Options &opt = {}) const;
```

Parse a CSV document from an input stream.

Parameters: `input` (`std::istream &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1941).

### `write` {#write}

```cpp
std::string write(const Table &table,
                                    const WriteOptions &opt = {}) const;
```

Write a table to a CSV string.

Parameters: `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1950).

### `write_row` {#write-row}

```cpp
std::string write_row(const Row &row,
                                        const WriteOptions &opt = {}) const;
```

Write one row to a CSV line.

Parameters: `row` (`const Row &`), `opt` (`const WriteOptions &`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1959).

### `write_to` {#write-to}

```cpp
void write_to(std::ostream &output,
                  const Table &table,
                  const WriteOptions &opt = {}) const;
```

Write a table directly to an output stream.

Parameters: `output` (`std::ostream &`), `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1968).

### `load` {#load}

```cpp
Table load(const std::string &path,
                             const Options &opt = {}) const;
```

Load a CSV file from disk.

Parameters: `path` (`const std::string &`), `opt` (`const Options &`).

Returns `Table`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1978).

### `save` {#save}

```cpp
void save(const std::string &path,
              const Table &table,
              const WriteOptions &opt = {}) const;
```

Save a CSV table to disk.

Parameters: `path` (`const std::string &`), `table` (`const Table &`), `opt` (`const WriteOptions &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1987).

### `version` {#version}

```cpp
std::string version() const;
```

Return the rix/csv package version.

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1997).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
