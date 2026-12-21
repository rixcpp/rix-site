---
title: rix::csv::Table
description: Declarations and use of rix::csv::Table in CSV 0.1.0.
route: /libraries/csv/reference/types/table/
---
# rix::csv::Table {#api-rix-csv-table}

Owning vector of rows. Row widths need not match.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Public interface {#table}

```cpp
using Table = std::vector<Row>;
```

A full CSV document: one Row per logical line.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L67).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::Table table = {{"name", "language"}, {"Ada", "C++"}};
```

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
