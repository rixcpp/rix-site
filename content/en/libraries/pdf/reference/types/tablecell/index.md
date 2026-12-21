---
title: rix::pdf::TableCell
description: Declarations and use of rix::pdf::TableCell in PDF 0.1.0.
route: /libraries/pdf/reference/types/tablecell/
---
# rix::pdf::TableCell {#api-rix-pdf-tablecell}

Stores cell text, alignment, background and span.

Declared in `<rix/pdf/document/Table.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#tablecell}

```cpp
class TableCell
{
public:
    TableCell() = default;

    explicit TableCell(std::string text);

    TableCell(std::string text, Align align);

    const std::string &text() const noexcept;

    TableCell &set_text(std::string value);

    Align align() const noexcept;

    TableCell &set_align(Align value) noexcept;

    Color text_color() const noexcept;

    TableCell &set_text_color(Color value) noexcept;

    bool has_background() const noexcept;

    Color background_color() const noexcept;

    TableCell &set_background_color(Color value) noexcept;

    TableCell &clear_background_color() noexcept;

    std::size_t colspan() const noexcept;

    TableCell &set_colspan(std::size_t value) noexcept;
};
```

A single table cell.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L38).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::TableCell cell("Value");
cell.set_align(rix::pdf::Align::Right);
```

## Members {#members}

### `TableCell` {#tablecell-2}

```cpp
TableCell() = default;
```

Construct an empty table cell.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L44).

### `TableCell` {#tablecell-3}

```cpp
explicit TableCell(std::string text);
```

Construct a table cell with text.

Parameters: `text` (`std::string`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L51).

### `TableCell` {#tablecell-4}

```cpp
TableCell(std::string text, Align align);
```

Construct a table cell with text and alignment.

Parameters: `text` (`std::string`), `align` (`Align`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L59).

### `text` {#text}

```cpp
const std::string &text() const noexcept;
```

Return the cell text.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L66).

### `set_text` {#set-text}

```cpp
TableCell &set_text(std::string value);
```

Set the cell text.

Parameters: `value` (`std::string`).

Returns `TableCell &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L74).

### `align` {#align}

```cpp
Align align() const noexcept;
```

Return the text alignment.

Returns `Align`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L81).

### `set_align` {#set-align}

```cpp
TableCell &set_align(Align value) noexcept;
```

Set the text alignment.

Parameters: `value` (`Align`).

Returns `TableCell &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L89).

### `text_color` {#text-color}

```cpp
Color text_color() const noexcept;
```

Return the text color.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L96).

### `set_text_color` {#set-text-color}

```cpp
TableCell &set_text_color(Color value) noexcept;
```

Set the text color.

Parameters: `value` (`Color`).

Returns `TableCell &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L104).

### `has_background` {#has-background}

```cpp
bool has_background() const noexcept;
```

Return true when the cell has a background color.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L111).

### `background_color` {#background-color}

```cpp
Color background_color() const noexcept;
```

Return the background color.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L118).

### `set_background_color` {#set-background-color}

```cpp
TableCell &set_background_color(Color value) noexcept;
```

Set the background color.

Parameters: `value` (`Color`).

Returns `TableCell &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L126).

### `clear_background_color` {#clear-background-color}

```cpp
TableCell &clear_background_color() noexcept;
```

Clear the background color.

Returns `TableCell &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L133).

### `colspan` {#colspan}

```cpp
std::size_t colspan() const noexcept;
```

Return the number of columns spanned by this cell.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L140).

### `set_colspan` {#set-colspan}

```cpp
TableCell &set_colspan(std::size_t value) noexcept;
```

Set the column span.

Parameters: `value` (`std::size_t`).

Returns `TableCell &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L150).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
