---
title: CSV: Row views
description: Use borrowed named access without copying CSV fields.
route: /libraries/csv/docs/row-views/
---
# Row views {#row-views}

[`RowView`](/libraries/csv/reference/types/rowview/) pairs references to a header row and data row. `rows(table)` provides a forward range over data rows, omitting the first header row. `contains(name)` checks the header; `at(name)` performs checked access; `operator[]` provides the header-based access defined by the type.

```cpp
for (auto row : rix::csv::rows(table))
{
    if (row.contains("name"))
    {
        std::cout << row["name"] << '\n';
    }
}
```

A view does not own the table or strings. Keep the table alive while using the range or view. Inserting rows or modifying header/data strings may invalidate references or string views. If values must outlive the table, copy them into owned strings. Check short rows before assuming that every header has data.
