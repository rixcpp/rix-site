---
title: rix::csv::DictReader::iterator
description: Declarations and use of rix::csv::DictReader::iterator in CSV 0.1.0.
route: /libraries/csv/reference/types/dictreader-iterator/
---
# rix::csv::DictReader::iterator {#api-rix-csv-dictreader-iterator}

Forward iterator over borrowed RowView values from a DictReader. The reader and its source table must outlive iteration.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#iterator}

```cpp
class iterator
{
public:
    using value_type = RowView;

    using difference_type = std::ptrdiff_t;

    using iterator_category = std::forward_iterator_tag;

    using pointer = const RowView *;

    using reference = RowView;

    iterator(const Row *header, const Row *data) noexcept;

    RowView operator*() const noexcept;

    iterator &operator++() noexcept;

    iterator operator++(int) noexcept;

    bool operator==(const iterator &o) const noexcept;

    bool operator!=(const iterator &o) const noexcept;
};
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1103).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
for (auto row : reader)
{
    // row borrows the reader table.
}
```

## Members {#members}

### `value_type` {#value-type}

```cpp
using value_type = RowView;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1106).

### `difference_type` {#difference-type}

```cpp
using difference_type = std::ptrdiff_t;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1107).

### `iterator_category` {#iterator-category}

```cpp
using iterator_category = std::forward_iterator_tag;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1108).

### `pointer` {#pointer}

```cpp
using pointer = const RowView *;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1109).

### `reference` {#reference}

```cpp
using reference = RowView;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1110).

### `iterator` {#iterator-2}

```cpp
iterator(const Row *header, const Row *data) noexcept;
```

Parameters: `header` (`const Row *`), `data` (`const Row *`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1112).

### `operator*` {#operator-dereference}

```cpp
RowView operator*() const noexcept;
```

Returns `RowView`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1117).

### `operator++` {#operator-increment}

```cpp
iterator &operator++() noexcept;
```

Returns `iterator &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1118).

### `operator++` {#operator-increment-2}

```cpp
iterator operator++(int) noexcept;
```

Returns `iterator`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1123).

### `operator==` {#operator-equal}

```cpp
bool operator==(const iterator &o) const noexcept;
```

Parameters: `o` (`const iterator &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1129).

### `operator!=` {#operator-not-equal}

```cpp
bool operator!=(const iterator &o) const noexcept;
```

Parameters: `o` (`const iterator &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1130).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
