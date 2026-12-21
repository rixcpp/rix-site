---
title: PDF: Tables
description: Construct and place tabular content in a PDF document.
route: /libraries/pdf/docs/tables/
---
# Tables {#tables}

[`Table`](/libraries/pdf/reference/types/table/) owns rows, column widths and a [`TableStyle`](/libraries/pdf/reference/types/tablestyle/). `add_header` creates a header row; `add_row` accepts text values or a [`TableRow`](/libraries/pdf/reference/types/tablerow/) with [`TableCell`](/libraries/pdf/reference/types/tablecell/) values. Styles cover fonts, padding, row height, borders and alternating row color.

```cpp
rix::pdf::Table table;
table.set_column_widths({120.0F, 120.0F});
table.add_header({"Name", "Value"});
table.add_row({"A", "1"});
auto next_y = page.table(page.x_left(), page.y_top(), table);
```

`Page::table` draws at the supplied position and returns a Y position below the table. It does not insert a page break or guarantee that long content stays within page bounds. Choose widths and row heights for your content, inspect the result, and split a table across pages in application code when needed. Empty and uneven rows require explicit layout decisions. The library's table model is for drawing, not spreadsheet computation.
