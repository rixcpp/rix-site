---
title: CSV: Rows and tables
description: Understand CSV fields, row widths, ownership and copies.
route: /libraries/csv/docs/data-model/
---
# Rows and tables {#rows-and-tables}

`Row` is `std::vector<std::string>`. `Table` is `std::vector<Row>`. A parsed field owns its bytes in a string; a table owns its rows. Ordinary C++ copying and moving rules apply. There is no separate field object, schema or inferred numeric type.

Empty fields are represented by empty strings. An empty input string produces an empty table; an empty logical line can produce a row with one empty field unless `skip_empty_lines` is enabled. Parsing does not require uniform row widths. A two-field header and a short data row are both representable.

```cpp
rix::csv::Table table = {
    {"name", "score"},
    {"Ada", "9"},
    {"Lin"}
};
```

Check field counts before indexed access. [Named-column helpers](/libraries/csv/docs/named-columns/) may fill missing fields with empty strings or throw for a missing header, depending on the operation. [RowView](/libraries/csv/docs/row-views/) borrows data instead of copying it.
