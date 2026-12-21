---
title: rix::csv::Row
description: Declarations and use of rix::csv::Row in CSV 0.1.0.
route: /libraries/csv/reference/types/row/
---
# rix::csv::Row {#api-rix-csv-row}

Owning vector of string fields. Empty fields are empty strings.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Public interface {#row}

```cpp
using Row = std::vector<std::string>;
```

A single CSV row: one std::string per field.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L64).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::Row row = {"Ada", "C++", ""};
```

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
