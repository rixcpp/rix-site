---
title: rix::pdf::BorderStyle
description: Declarations and use of rix::pdf::BorderStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/borderstyle/
---
# rix::pdf::BorderStyle {#api-rix-pdf-borderstyle}

Border rendering style.

Declared in `<rix/pdf/document/BorderStyle.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#borderstyle}

```cpp
class BorderStyle
{
public:
    constexpr BorderStyle() noexcept = defaul;

    constexpr BorderStyle(
            Point width,
            Color color = Color::black(),
            LineStyle line_style = LineStyle::Solid) noexcept;

    constexpr bool top() const noexcept;

    constexpr void set_top(bool value) noexcept;

    constexpr bool bottom() const noexcept;

    constexpr void set_bottom(bool value) noexcept;

    constexpr bool left() const noexcept;

    constexpr void set_left(bool value) noexcept;

    constexpr bool right() const noexcept;

    constexpr void set_right(bool value) noexcept;

    constexpr Point width() const noexcept;

    constexpr void set_width(Point value) noexcept;

    constexpr Color color() const noexcept;

    constexpr void set_color(Color value) noexcept;

    constexpr LineStyle line_style() const noexcept;

    constexpr void set_line_style(LineStyle value) noexcept;

    constexpr bool visible() const noexcept;

    constexpr bool all_sides() const noexcept;

    constexpr BorderStyle &enable_all() noexcept;

    constexpr BorderStyle &disable_all() noexcept;

    constexpr BorderStyle with_all_sides() const noexcept;

    constexpr BorderStyle with_no_sides() const noexcept;

    constexpr BorderStyle with_width(Point value) const noexcept;

    constexpr BorderStyle with_color(Color value) const noexcept;

    constexpr BorderStyle with_line_style(
            LineStyle value) const noexcept;

    static constexpr BorderStyle thin() noexcept;

    static constexpr BorderStyle none() noexcept;

    constexpr bool equals(
            const BorderStyle &other) const noexcept;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L32).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto border = rix::pdf::BorderStyle::thin();
table.style().set_border(border);
```

## Members {#members}

### `BorderStyle` {#borderstyle-2}

```cpp
constexpr BorderStyle() noexcept = defaul;
```

Construct the default border style.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L40).

### `BorderStyle` {#borderstyle-3}

```cpp
constexpr BorderStyle(
        Point width,
        Color color = Color::black(),
        LineStyle line_style = LineStyle::Solid) noexcept;
```

Construct a border style.

Parameters: `width` (`Point`), `color` (`Color`), `line_style` (`LineStyle`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L51).

### `top` {#top}

```cpp
constexpr bool top() const noexcept;
```

Return true when the top border is enabled.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L66).

### `set_top` {#set-top}

```cpp
constexpr void set_top(bool value) noexcept;
```

Enable or disable the top border.

Parameters: `value` (`bool`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L76).

### `bottom` {#bottom}

```cpp
constexpr bool bottom() const noexcept;
```

Return true when the bottom border is enabled.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L86).

### `set_bottom` {#set-bottom}

```cpp
constexpr void set_bottom(bool value) noexcept;
```

Enable or disable the bottom border.

Parameters: `value` (`bool`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L96).

### `left` {#left}

```cpp
constexpr bool left() const noexcept;
```

Return true when the left border is enabled.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L106).

### `set_left` {#set-left}

```cpp
constexpr void set_left(bool value) noexcept;
```

Enable or disable the left border.

Parameters: `value` (`bool`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L116).

### `right` {#right}

```cpp
constexpr bool right() const noexcept;
```

Return true when the right border is enabled.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L126).

### `set_right` {#set-right}

```cpp
constexpr void set_right(bool value) noexcept;
```

Enable or disable the right border.

Parameters: `value` (`bool`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L136).

### `width` {#width}

```cpp
constexpr Point width() const noexcept;
```

Return the border width.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L146).

### `set_width` {#set-width}

```cpp
constexpr void set_width(Point value) noexcept;
```

Set the border width.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L158).

### `color` {#color}

```cpp
constexpr Color color() const noexcept;
```

Return the border color.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L168).

### `set_color` {#set-color}

```cpp
constexpr void set_color(Color value) noexcept;
```

Set the border color.

Parameters: `value` (`Color`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L178).

### `line_style` {#line-style}

```cpp
constexpr LineStyle line_style() const noexcept;
```

Return the border line style.

Returns `LineStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L188).

### `set_line_style` {#set-line-style}

```cpp
constexpr void set_line_style(LineStyle value) noexcept;
```

Set the border line style.

Parameters: `value` (`LineStyle`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L198).

### `visible` {#visible}

```cpp
constexpr bool visible() const noexcept;
```

Return true when at least one border side is enabled.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L208).

### `all_sides` {#all-sides}

```cpp
constexpr bool all_sides() const noexcept;
```

Return true when all border sides are enabled.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L218).

### `enable_all` {#enable-all}

```cpp
constexpr BorderStyle &enable_all() noexcept;
```

Enable all border sides.

Returns `BorderStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L228).

### `disable_all` {#disable-all}

```cpp
constexpr BorderStyle &disable_all() noexcept;
```

Disable all border sides.

Returns `BorderStyle &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L242).

### `with_all_sides` {#with-all-sides}

```cpp
constexpr BorderStyle with_all_sides() const noexcept;
```

Return a copy with all sides enabled.

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L256).

### `with_no_sides` {#with-no-sides}

```cpp
constexpr BorderStyle with_no_sides() const noexcept;
```

Return a copy with all sides disabled.

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L268).

### `with_width` {#with-width}

```cpp
constexpr BorderStyle with_width(Point value) const noexcept;
```

Return a copy with a different width.

Parameters: `value` (`Point`).

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L281).

### `with_color` {#with-color}

```cpp
constexpr BorderStyle with_color(Color value) const noexcept;
```

Return a copy with a different color.

Parameters: `value` (`Color`).

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L294).

### `with_line_style` {#with-line-style}

```cpp
constexpr BorderStyle with_line_style(
        LineStyle value) const noexcept;
```

Return a copy with a different line style.

Parameters: `value` (`LineStyle`).

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L307).

### `thin` {#thin}

```cpp
static constexpr BorderStyle thin() noexcept;
```

Return the default thin border.

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L320).

### `none` {#none}

```cpp
static constexpr BorderStyle none() noexcept;
```

Return a border with no visible sides.

Returns `BorderStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L330).

### `equals` {#equals}

```cpp
constexpr bool equals(
        const BorderStyle &other) const noexcept;
```

Return true when two border styles are equal.

Parameters: `other` (`const BorderStyle &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L343).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
