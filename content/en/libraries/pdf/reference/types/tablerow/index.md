---
title: rix::pdf::TableRow
description: Declarations and use of rix::pdf::TableRow in PDF 0.1.0.
route: /libraries/pdf/reference/types/tablerow/
---
# rix::pdf::TableRow {#api-rix-pdf-tablerow}

Owns cells and row appearance.

Declared in `<rix/pdf/document/Table.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#tablerow}

```cpp
class TableRow
{
public:
    TableRow() = default;

    explicit TableRow(std::vector<TableCell> cells);

    const std::vector<TableCell> &cells() const noexcept;

    std::vector<TableCell> &cells() noexcept;

    TableRow &add_cell(TableCell cell);

    TableRow &add_cell(std::string text);

    bool header() const noexcept;

    TableRow &set_header(bool value) noexcept;

    Point height() const noexcept;

    TableRow &set_height(Point value) noexcept;

    Color header_background() const noexcept;

    TableRow &set_header_background(Color value) noexcept;

    Color header_foreground() const noexcept;

    TableRow &set_header_foreground(Color value) noexcept;
};
```

A table row.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L164).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::TableRow row;
row.add_cell("Name");
row.add_cell("Value");
```

## Members {#members}

### `TableRow` {#tablerow-2}

```cpp
TableRow() = default;
```

Construct an empty table row.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L170).

### `TableRow` {#tablerow-3}

```cpp
explicit TableRow(std::vector<TableCell> cells);
```

Construct a table row from cells.

Parameters: `cells` (`std::vector<TableCell>`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L177).

### `cells` {#cells}

```cpp
const std::vector<TableCell> &cells() const noexcept;
```

Return the row cells.

Returns `const std::vector<TableCell> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L184).

### `cells` {#cells-2}

```cpp
std::vector<TableCell> &cells() noexcept;
```

Return the row cells.

Returns `std::vector<TableCell> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L191).

### `add_cell` {#add-cell}

```cpp
TableRow &add_cell(TableCell cell);
```

Add a cell to the row.

Parameters: `cell` (`TableCell`).

Returns `TableRow &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L199).

### `add_cell` {#add-cell-2}

```cpp
TableRow &add_cell(std::string text);
```

Add a text cell to the row.

Parameters: `text` (`std::string`).

Returns `TableRow &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L207).

### `header` {#header}

```cpp
bool header() const noexcept;
```

Return true when this row is a header row.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L214).

### `set_header` {#set-header}

```cpp
TableRow &set_header(bool value) noexcept;
```

Mark this row as a header row or normal row.

Parameters: `value` (`bool`).

Returns `TableRow &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L222).

### `height` {#height}

```cpp
Point height() const noexcept;
```

Return the row height.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L231).

### `set_height` {#set-height}

```cpp
TableRow &set_height(Point value) noexcept;
```

Set the row height.

Parameters: `value` (`Point`).

Returns `TableRow &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L241).

### `header_background` {#header-background}

```cpp
Color header_background() const noexcept;
```

Return the header background color.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L248).

### `set_header_background` {#set-header-background}

```cpp
TableRow &set_header_background(Color value) noexcept;
```

Set the header background color.

Parameters: `value` (`Color`).

Returns `TableRow &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L256).

### `header_foreground` {#header-foreground}

```cpp
Color header_foreground() const noexcept;
```

Return the header text color.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L263).

### `set_header_foreground` {#set-header-foreground}

```cpp
TableRow &set_header_foreground(Color value) noexcept;
```

Set the header text color.

Parameters: `value` (`Color`).

Returns `TableRow &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L271).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
