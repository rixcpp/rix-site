---
title: rix::csv::tables_equal
description: Declarations and use of rix::csv::tables_equal in CSV 0.1.0.
route: /libraries/csv/reference/functions/tables-equal/
---
# rix::csv::tables_equal {#api-rix-csv-tables-equal}

Return true when two Tables are identical in shape and content.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool equal = rix::csv::tables_equal(first, second);
```

## Declarations {#declarations}

### `tables_equal` {#tables-equal}

```cpp
inline bool tables_equal(const Table &a,
                                         const Table &b) noexcept;
```

Parameters: `a` (`const Table &`), `b` (`const Table &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1684).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
