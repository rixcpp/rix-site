---
title: rix::csv::DictWriter
description: Declarations and use of rix::csv::DictWriter in CSV 0.1.0.
route: /libraries/csv/reference/types/dictwriter/
---
# rix::csv::DictWriter {#api-rix-csv-dictwriter}

Writes named fields in the configured field-name order. flush_to clears its buffer even if an output stream records a failure without throwing.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#dictwriter}

```cpp
class DictWriter
{
public:
    using Dict = std::vector<std::pair<std::string, std::string>>;

    explicit DictWriter(
            Row fieldnames,
            WriteOptions opt = {},
            bool write_header = true);

    void writerow(const Dict &d);

    void writerows(const std::vector<Dict> &rows);

    const std::string &str() const noexcept;

    std::string release() noexcept;

    void flush_to(std::ostream &output);

    std::size_t bytes_written() const noexcept;
};
```

Writes CSV rows supplied as (name → value) associative containers.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1201).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::DictWriter writer({"name", "age"});
writer.writerow({{"name", "Ada"}, {"age", "9"}});
auto bytes = writer.str();
```

## Members {#members}

### `Dict` {#dict}

```cpp
using Dict = std::vector<std::pair<std::string, std::string>>;
```

A single row supplied as a flat list of name-value pairs.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1205).

### `DictWriter` {#dictwriter-2}

```cpp
explicit DictWriter(
        Row fieldnames,
        WriteOptions opt = {},
        bool write_header = true);
```

Parameters: `fieldnames` (`Row`), `opt` (`WriteOptions`), `write_header` (`bool`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1213).

### `writerow` {#writerow}

```cpp
void writerow(const Dict &d);
```

Append one row.

Parameters: `d` (`const Dict &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1232).

### `writerows` {#writerows}

```cpp
void writerows(const std::vector<Dict> &rows);
```

Append multiple rows in order.

Parameters: `rows` (`const std::vector<Dict> &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1248).

### `str` {#str}

```cpp
const std::string &str() const noexcept;
```

Return a const reference to the accumulated CSV output.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1255).

### `release` {#release}

```cpp
std::string release() noexcept;
```

Move the accumulated buffer out; leaves the writer in a valid empty state ready for further writes.

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1259).

### `flush_to` {#flush-to}

```cpp
void flush_to(std::ostream &output);
```

Writes the current buffer and then clears it. If the output stream records a failure without throwing, the buffer is still cleared; check the stream state.

Parameters: `output` (`std::ostream &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1267).

### `bytes_written` {#bytes-written}

```cpp
std::size_t bytes_written() const noexcept;
```

Total bytes written to the internal buffer.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1274).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
