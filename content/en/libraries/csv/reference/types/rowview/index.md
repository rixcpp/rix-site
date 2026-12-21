---
title: rix::csv::RowView
description: Declarations and use of rix::csv::RowView in CSV 0.1.0.
route: /libraries/csv/reference/types/rowview/
---
# rix::csv::RowView {#api-rix-csv-rowview}

Borrows header and data rows. Keep both alive and avoid modifications that invalidate their storage.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#rowview}

```cpp
class RowView
{
public:
    RowView(const Row &header, const Row &data) noexcept;

    std::size_t size() const noexcept;

    bool empty() const noexcept;

    std::string_view at(std::size_t idx) const;

    std::string_view operator[](std::string_view name) const;

    bool contains(std::string_view name) const noexcept;

    const Row &header() const noexcept;

    const Row &data() const noexcept;

    iterator begin() const noexcept;

    iterator end() const noexcept;
};
```

Read-only, non-owning view over a data Row paired with its header Row.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L977).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
for (auto row : rix::csv::rows(table))
{
    auto index = rix::csv::column_index(row.header(), "name");
    if (index && *index < row.data().size())
    {
        std::cout << row.at(*index) << '\n';
    }
}
```

## Members {#members}

### `RowView` {#rowview-2}

```cpp
RowView(const Row &header, const Row &data) noexcept;
```

Parameters: `header` (`const Row &`), `data` (`const Row &`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1017).

### `size` {#size}

```cpp
std::size_t size() const noexcept;
```

Number of viewable fields: min(header.size(), data.size()).

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1023).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1028).

### `at` {#at}

```cpp
std::string_view at(std::size_t idx) const;
```

Access by 0-based column index.

Parameters: `idx` (`std::size_t`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1032).

### `operator[]` {#operator-index}

```cpp
std::string_view operator[](std::string_view name) const;
```

Access by column name (linear scan through header).

Parameters: `name` (`std::string_view`).

Returns `std::string_view`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1041).

### `contains` {#contains}

```cpp
bool contains(std::string_view name) const noexcept;
```

Checks only whether the header contains the name. A short data row may still make operator[] throw.

Parameters: `name` (`std::string_view`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1059).

### `header` {#header}

```cpp
const Row &header() const noexcept;
```

Direct access to the underlying header Row.

Returns `const Row &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1067).

### `data` {#data}

```cpp
const Row &data() const noexcept;
```

Direct access to the underlying data Row.

Returns `const Row &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1070).

### `begin` {#begin}

```cpp
iterator begin() const noexcept;
```

Returns `iterator`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1072).

### `end` {#end}

```cpp
iterator end() const noexcept;
```

Returns `iterator`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1073).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
