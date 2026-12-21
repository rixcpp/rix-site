---
title: rix::csv::DictReader
description: Declarations and use of rix::csv::DictReader in CSV 0.1.0.
route: /libraries/csv/reference/types/dictreader/
---
# rix::csv::DictReader {#api-rix-csv-dictreader}

Reads named fields from a table. Its const Table constructor borrows; its Table rvalue constructor owns. Do not copy or move an owning reader in this version because its internal table pointer is not rebound.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#dictreader}

```cpp
class DictReader
{
public:
    explicit DictReader(Table &&t);

    explicit DictReader(const Table &t) noexcept;

    const Row &fieldnames() const noexcept;

    std::size_t size() const noexcept;

    bool empty() const noexcept;

    iterator begin() const noexcept;

    iterator end() const noexcept;
};
```

Adapts a Table so that each data row is accessible by column name.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1100).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::DictReader reader(table);
for (auto row : reader)
{
    // Use row while table is alive.
}
```

## Members {#members}

### `DictReader` {#dictreader-2}

```cpp
explicit DictReader(Table &&t);
```

The const Table overload borrows; the Table rvalue overload owns. Do not copy or move an owning reader in this version.

Parameters: `t` (`Table &&`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1139).

### `DictReader` {#dictreader-3}

```cpp
explicit DictReader(const Table &t) noexcept;
```

The const Table overload borrows; the Table rvalue overload owns. Do not copy or move an owning reader in this version.

Parameters: `t` (`const Table &`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1145).

### `fieldnames` {#fieldnames}

```cpp
const Row &fieldnames() const noexcept;
```

The header row (column names).  Empty when the table is empty.

Returns `const Row &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1151).

### `size` {#size}

```cpp
std::size_t size() const noexcept;
```

Number of data rows (header row excluded).

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1158).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1163).

### `begin` {#begin}

```cpp
iterator begin() const noexcept;
```

Returns `iterator`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1165).

### `end` {#end}

```cpp
iterator end() const noexcept;
```

Returns `iterator`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1172).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
