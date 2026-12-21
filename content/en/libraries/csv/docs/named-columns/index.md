---
title: CSV: Named columns
description: Find and select CSV columns using a header row.
route: /libraries/csv/docs/named-columns/
---
# Named columns {#named-columns}

Named-column operations treat the first table row as a header. `column_index(header, name)` returns a zero-based index in `std::optional`; it returns empty if the name is absent. It chooses the first matching name when duplicates exist.

`column(table, name)` copies one field per data row. A short row contributes an empty string. A missing header name throws `std::out_of_range`. `select_columns(table, names)` copies selected columns in the requested order and allows duplicate selections; missing fields in short rows become empty strings.

```cpp
rix::csv::Table table = {{"name", "city"}, {"Ada", "London"}};
auto cities = rix::csv::column(table, "city");
```

These functions do not validate a schema, normalize header names or enforce unique headers. Validate the header if duplicate or missing names matter. See [row views](/libraries/csv/docs/row-views/) for borrowed access.
