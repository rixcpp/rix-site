---
title: rix::pdf::TableStyle
description: Declarations and use of rix::pdf::TableStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/tablestyle/
---
# rix::pdf::TableStyle {#api-rix-pdf-tablestyle}

Controls fonts, padding, borders and alternating row appearance.

Declared in `<rix/pdf/document/Table.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#tablestyle}

```cpp
class TableStyle
{
public:
    TableStyle() = default;

    Font font() const noexcept;

    TableStyle &set_font(Font value) noexcept;

    Point font_size() const noexcept;

    TableStyle &set_font_size(Point value) noexcept;

    Font header_font() const noexcept;

    TableStyle &set_header_font(Font value) noexcept;

    Point header_size() const noexcept;

    TableStyle &set_header_size(Point value) noexcept;

    Point row_height() const noexcept;

    TableStyle &set_row_height(Point value) noexcept;

    Point cell_padding() const noexcept;

    TableStyle &set_cell_padding(Point value) noexcept;

    const BorderStyle &border() const noexcept;

    TableStyle &set_border(BorderStyle value) noexcept;

    Color stripe_color() const noexcept;

    TableStyle &set_stripe_color(Color value) noexcept;

    bool stripe_rows() const noexcept;

    TableStyle &set_stripe_rows(bool value) noexcept;
};
```

Table rendering style.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L284).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto style = rix::pdf::TableStyle{};
style.set_stripe_rows(true);
table.set_style(style);
```

## Members {#members}

### `TableStyle` {#tablestyle-2}

```cpp
TableStyle() = default;
```

Construct the default table style.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L290).

### `font` {#font}

```cpp
Font font() const noexcept;
```

Returns `Font`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L292).

### `set_font` {#set-font}

```cpp
TableStyle &set_font(Font value) noexcept;
```

Parameters: `value` (`Font`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L293).

### `font_size` {#font-size}

```cpp
Point font_size() const noexcept;
```

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L295).

### `set_font_size` {#set-font-size}

```cpp
TableStyle &set_font_size(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L296).

### `header_font` {#header-font}

```cpp
Font header_font() const noexcept;
```

Returns `Font`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L298).

### `set_header_font` {#set-header-font}

```cpp
TableStyle &set_header_font(Font value) noexcept;
```

Parameters: `value` (`Font`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L299).

### `header_size` {#header-size}

```cpp
Point header_size() const noexcept;
```

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L301).

### `set_header_size` {#set-header-size}

```cpp
TableStyle &set_header_size(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L302).

### `row_height` {#row-height}

```cpp
Point row_height() const noexcept;
```

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L304).

### `set_row_height` {#set-row-height}

```cpp
TableStyle &set_row_height(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L305).

### `cell_padding` {#cell-padding}

```cpp
Point cell_padding() const noexcept;
```

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L307).

### `set_cell_padding` {#set-cell-padding}

```cpp
TableStyle &set_cell_padding(Point value) noexcept;
```

Parameters: `value` (`Point`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L308).

### `border` {#border}

```cpp
const BorderStyle &border() const noexcept;
```

Returns `const BorderStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L310).

### `set_border` {#set-border}

```cpp
TableStyle &set_border(BorderStyle value) noexcept;
```

Parameters: `value` (`BorderStyle`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L311).

### `stripe_color` {#stripe-color}

```cpp
Color stripe_color() const noexcept;
```

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L313).

### `set_stripe_color` {#set-stripe-color}

```cpp
TableStyle &set_stripe_color(Color value) noexcept;
```

Parameters: `value` (`Color`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L314).

### `stripe_rows` {#stripe-rows}

```cpp
bool stripe_rows() const noexcept;
```

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L316).

### `set_stripe_rows` {#set-stripe-rows}

```cpp
TableStyle &set_stripe_rows(bool value) noexcept;
```

Parameters: `value` (`bool`).

Returns `TableStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Table.hpp#L317).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
