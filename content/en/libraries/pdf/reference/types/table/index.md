---
title: rix::pdf::Table
description: Declarations and use of rix::pdf::Table in PDF 0.1.0.
route: /libraries/pdf/reference/types/table/
---
# rix::pdf::Table {#api-rix-pdf-table}

Owns table rows, column widths and style. Drawing a table does not establish automatic page breaks.

Declared in `<rix/pdf/document/Table.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#table}

```cpp
class Table
{
public:
    Table() = default;

    const std::vector<Point> &column_widths() const noexcept;

    Table &set_column_widths(std::vector<Point> values);

    const std::vector<TableRow> &rows() const noexcept;

    std::vector<TableRow> &rows() noexcept;

    Table &add_row(TableRow row);

    Table &add_row(std::vector<std::string> values);

    Table &add_header(std::vector<std::string> values);

    const TableStyle &style() const noexcept;

    TableStyle &style() noexcept;

    Table &set_style(TableStyle value) noexcept;

    bool empty() const noexcept;

    std::size_t row_count() const noexcept;

    std::size_t column_count() const noexcept;
};
```

Table data and layout information.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L337).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::Table table;
table.set_column_widths({120.0F, 120.0F});
table.add_header({"Name", "Value"});
```

## Members {#members}

### `Table` {#table-2}

```cpp
Table() = default;
```

Construct an empty table.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L343).

### `column_widths` {#column-widths}

```cpp
const std::vector<Point> &column_widths() const noexcept;
```

Return the column widths.

Returns `const std::vector<Point> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L350).

### `set_column_widths` {#set-column-widths}

```cpp
Table &set_column_widths(std::vector<Point> values);
```

Set column widths.

Parameters: `values` (`std::vector<Point>`).

Returns `Table &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L360).

### `rows` {#rows}

```cpp
const std::vector<TableRow> &rows() const noexcept;
```

Return the table rows.

Returns `const std::vector<TableRow> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L367).

### `rows` {#rows-2}

```cpp
std::vector<TableRow> &rows() noexcept;
```

Return the table rows.

Returns `std::vector<TableRow> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L374).

### `add_row` {#add-row}

```cpp
Table &add_row(TableRow row);
```

Add a row to the table.

Parameters: `row` (`TableRow`).

Returns `Table &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L382).

### `add_row` {#add-row-2}

```cpp
Table &add_row(std::vector<std::string> values);
```

Add a row from text values.

Parameters: `values` (`std::vector<std::string>`).

Returns `Table &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L390).

### `add_header` {#add-header}

```cpp
Table &add_header(std::vector<std::string> values);
```

Add a header row from text values.

Parameters: `values` (`std::vector<std::string>`).

Returns `Table &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L398).

### `style` {#style}

```cpp
const TableStyle &style() const noexcept;
```

Return the table style.

Returns `const TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L405).

### `style` {#style-2}

```cpp
TableStyle &style() noexcept;
```

Return the table style.

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L412).

### `set_style` {#set-style}

```cpp
Table &set_style(TableStyle value) noexcept;
```

Set the table style.

Parameters: `value` (`TableStyle`).

Returns `Table &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L420).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Return true when the table has no rows.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L427).

### `row_count` {#row-count}

```cpp
std::size_t row_count() const noexcept;
```

Return the number of rows.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L434).

### `column_count` {#column-count}

```cpp
std::size_t column_count() const noexcept;
```

Return the number of columns.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L441).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
