---
title: rix::pdf::TextStyle
description: Declarations and use of rix::pdf::TextStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/textstyle/
---
# rix::pdf::TextStyle {#api-rix-pdf-textstyle}

Selects a built-in font, size, color and line height.

Declared in `<rix/pdf/document/TextStyle.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#textstyle}

```cpp
class TextStyle
{
public:
    constexpr TextStyle() noexcept = defaul;

    constexpr TextStyle(
            Font font,
            Point size,
            Color color = Color::black(),
            float line_height = 1.2F) noexcept;

    constexpr Font font() const noexcept;

    constexpr void set_font(Font value) noexcept;

    constexpr Point size() const noexcept;

    constexpr void set_size(Point value) noexcept;

    constexpr Color color() const noexcept;

    constexpr void set_color(Color value) noexcept;

    constexpr float line_height() const noexcept;

    constexpr void set_line_height(float value) noexcept;

    constexpr Point line_advance() const noexcept;

    constexpr TextStyle with_font(Font value) const noexcept;

    constexpr TextStyle with_size(Point value) const noexcept;

    constexpr TextStyle with_color(Color value) const noexcept;

    constexpr TextStyle with_line_height(float value) const noexcept;

    static constexpr TextStyle normal() noexcept;

    static constexpr TextStyle heading() noexcept;

    static constexpr TextStyle small() noexcept;

    constexpr bool equals(const TextStyle &other) const noexcept;
};
```

Text rendering style.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L32).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto style = rix::pdf::TextStyle::heading();
page.text(page.x_left(), page.y_top(), "Heading", style);
```

## Members {#members}

### `TextStyle` {#textstyle-2}

```cpp
constexpr TextStyle() noexcept = defaul;
```

Construct the default text style.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L41).

### `TextStyle` {#textstyle-3}

```cpp
constexpr TextStyle(
        Font font,
        Point size,
        Color color = Color::black(),
        float line_height = 1.2F) noexcept;
```

Construct a text style.

Parameters: `font` (`Font`), `size` (`Point`), `color` (`Color`), `line_height` (`float`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L53).

### `font` {#font}

```cpp
constexpr Font font() const noexcept;
```

Return the text font.

Returns `Font`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L70).

### `set_font` {#set-font}

```cpp
constexpr void set_font(Font value) noexcept;
```

Set the text font.

Parameters: `value` (`Font`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L80).

### `size` {#size}

```cpp
constexpr Point size() const noexcept;
```

Return the font size.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L90).

### `set_size` {#set-size}

```cpp
constexpr void set_size(Point value) noexcept;
```

Set the font size.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L102).

### `color` {#color}

```cpp
constexpr Color color() const noexcept;
```

Return the text color.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L112).

### `set_color` {#set-color}

```cpp
constexpr void set_color(Color value) noexcept;
```

Set the text color.

Parameters: `value` (`Color`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L122).

### `line_height` {#line-height}

```cpp
constexpr float line_height() const noexcept;
```

Return the line height multiplier.

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L132).

### `set_line_height` {#set-line-height}

```cpp
constexpr void set_line_height(float value) noexcept;
```

Set the line height multiplier.

Parameters: `value` (`float`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L144).

### `line_advance` {#line-advance}

```cpp
constexpr Point line_advance() const noexcept;
```

Return the computed line advance.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L154).

### `with_font` {#with-font}

```cpp
constexpr TextStyle with_font(Font value) const noexcept;
```

Return a copy with a different font.

Parameters: `value` (`Font`).

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L165).

### `with_size` {#with-size}

```cpp
constexpr TextStyle with_size(Point value) const noexcept;
```

Return a copy with a different font size.

Parameters: `value` (`Point`).

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L178).

### `with_color` {#with-color}

```cpp
constexpr TextStyle with_color(Color value) const noexcept;
```

Return a copy with a different color.

Parameters: `value` (`Color`).

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L191).

### `with_line_height` {#with-line-height}

```cpp
constexpr TextStyle with_line_height(float value) const noexcept;
```

Return a copy with a different line height.

Parameters: `value` (`float`).

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L204).

### `normal` {#normal}

```cpp
static constexpr TextStyle normal() noexcept;
```

Return the default text style.

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L216).

### `heading` {#heading}

```cpp
static constexpr TextStyle heading() noexcept;
```

Return a heading style.

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L226).

### `small` {#small}

```cpp
static constexpr TextStyle small() noexcept;
```

Return a small text style.

Returns `TextStyle`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L240).

### `equals` {#equals}

```cpp
constexpr bool equals(const TextStyle &other) const noexcept;
```

Return true when two text styles are equal.

Parameters: `other` (`const TextStyle &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L255).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
