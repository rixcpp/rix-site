---
title: CSV: Table transformations
description: Select, filter, transform, transpose and concatenate CSV tables.
route: /libraries/csv/docs/transformations/
---
# Table transformations {#table-transformations}

`select_columns` copies chosen named columns. `filter_rows` returns a new table that preserves the first row as a header and retains data rows accepted by the predicate. `transform_fields` takes a table by value, transforms every field including the header, then returns the table. Passing an lvalue copies; passing a movable table can avoid that initial copy.

`transpose` swaps rows and columns and pads missing cells with empty strings. `vstack` appends all rows from another table, including its header. `vstack_skip_header` omits the second table's first row. `tables_equal` compares the owning table values.

```cpp
auto selected = rix::csv::select_columns(table, {"name", "city"});
auto transposed = rix::csv::transpose(selected);
```

These operations do not infer numeric types or validate that two tables share a schema. Copying can be substantial for large tables. Predicates and transformers are application callables and may throw. See [memory and security](/libraries/csv/docs/memory-and-security/).
