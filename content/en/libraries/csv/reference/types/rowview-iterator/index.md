---
title: rix::csv::RowView::iterator
description: Declarations and use of rix::csv::RowView::iterator in CSV 0.1.0.
route: /libraries/csv/reference/types/rowview-iterator/
---
# rix::csv::RowView::iterator {#api-rix-csv-rowview-iterator}

Forward iterator over name and field pairs borrowed from a RowView. The header and data rows must remain valid.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#iterator}

```cpp
class iterator
{
public:
    using value_type = std::pair<std::string_view, std::string_view>;

    using difference_type = std::ptrdiff_t;

    using iterator_category = std::forward_iterator_tag;

    using pointer = const value_type *;

    using reference = value_type;

    iterator(const Row *h, const Row *d, std::size_t i);

    reference operator*() const;

    iterator &operator++();

    iterator operator++(int);

    bool operator==(const iterator &o) const noexcept;

    bool operator!=(const iterator &o) const noexcept;
};
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L980).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
for (auto [name, value] : rix::csv::RowView(header, data))
{
    // name and value borrow the rows.
}
```

## Members {#members}

### `value_type` {#value-type}

```cpp
using value_type = std::pair<std::string_view, std::string_view>;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L983).

### `difference_type` {#difference-type}

```cpp
using difference_type = std::ptrdiff_t;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L984).

### `iterator_category` {#iterator-category}

```cpp
using iterator_category = std::forward_iterator_tag;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L985).

### `pointer` {#pointer}

```cpp
using pointer = const value_type *;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L986).

### `reference` {#reference}

```cpp
using reference = value_type;
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L987).

### `iterator` {#iterator-2}

```cpp
iterator(const Row *h, const Row *d, std::size_t i);
```

Parameters: `h` (`const Row *`), `d` (`const Row *`), `i` (`std::size_t`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L989).

### `operator*` {#operator-dereference}

```cpp
reference operator*() const;
```

Returns `reference`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L992).

### `operator++` {#operator-increment}

```cpp
iterator &operator++();
```

Returns `iterator &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L993).

### `operator++` {#operator-increment-2}

```cpp
iterator operator++(int);
```

Returns `iterator`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L998).

### `operator==` {#operator-equal}

```cpp
bool operator==(const iterator &o) const noexcept;
```

Parameters: `o` (`const iterator &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1004).

### `operator!=` {#operator-not-equal}

```cpp
bool operator!=(const iterator &o) const noexcept;
```

Parameters: `o` (`const iterator &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1005).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
