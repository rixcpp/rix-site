---
title: rix::pdf::Margins
description: Declarations and use of rix::pdf::Margins in PDF 0.1.0.
route: /libraries/pdf/reference/types/margins/
---
# rix::pdf::Margins {#api-rix-pdf-margins}

Stores top, bottom, left and right margins in PDF points.

Declared in `<rix/pdf/core/Margins.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#margins}

```cpp
class Margins
{
public:
    constexpr Margins() noexcept = defaul;

    explicit constexpr Margins(Point value) noexcept;

    constexpr Margins(
            Point top,
            Point bottom,
            Point left,
            Point right) noexcept;

    constexpr Point top() const noexcept;

    constexpr Point bottom() const noexcept;

    constexpr Point left() const noexcept;

    constexpr Point right() const noexcept;

    constexpr void set_top(Point value) noexcept;

    constexpr void set_bottom(Point value) noexcept;

    constexpr void set_left(Point value) noexcept;

    constexpr void set_right(Point value) noexcept;

    static constexpr Margins one_inch() noexcept;

    static constexpr Margins none() noexcept;

    static constexpr Margins from_inches(
            float top,
            float bottom,
            float left,
            float right) noexcept;

    static constexpr Margins from_millimeters(
            float top,
            float bottom,
            float left,
            float right) noexcept;

    constexpr bool empty() const noexcept;

    constexpr Point horizontal() const noexcept;

    constexpr Point vertical() const noexcept;

    constexpr bool equals(const Margins &other) const noexcept;
};
```

Page margin values.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L30).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto margins = rix::pdf::Margins::one_inch();
rix::pdf::Document document(rix::pdf::PageSize::A4(), margins);
```

## Members {#members}

### `Margins` {#margins-2}

```cpp
constexpr Margins() noexcept = defaul;
```

Construct default margins.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L38).

### `Margins` {#margins-3}

```cpp
explicit constexpr Margins(Point value) noexcept;
```

Construct margins using the same value for every side.

Parameters: `value` (`Point`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L45).

### `Margins` {#margins-4}

```cpp
constexpr Margins(
        Point top,
        Point bottom,
        Point left,
        Point right) noexcept;
```

Construct margins from explicit side values.

Parameters: `top` (`Point`), `bottom` (`Point`), `left` (`Point`), `right` (`Point`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L63).

### `top` {#top}

```cpp
constexpr Point top() const noexcept;
```

Return the top margin.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L80).

### `bottom` {#bottom}

```cpp
constexpr Point bottom() const noexcept;
```

Return the bottom margin.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L90).

### `left` {#left}

```cpp
constexpr Point left() const noexcept;
```

Return the left margin.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L100).

### `right` {#right}

```cpp
constexpr Point right() const noexcept;
```

Return the right margin.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L110).

### `set_top` {#set-top}

```cpp
constexpr void set_top(Point value) noexcept;
```

Set the top margin.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L120).

### `set_bottom` {#set-bottom}

```cpp
constexpr void set_bottom(Point value) noexcept;
```

Set the bottom margin.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L130).

### `set_left` {#set-left}

```cpp
constexpr void set_left(Point value) noexcept;
```

Set the left margin.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L140).

### `set_right` {#set-right}

```cpp
constexpr void set_right(Point value) noexcept;
```

Set the right margin.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L150).

### `one_inch` {#one-inch}

```cpp
static constexpr Margins one_inch() noexcept;
```

Return default one-inch margins.

Returns `Margins`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L160).

### `none` {#none}

```cpp
static constexpr Margins none() noexcept;
```

Return zero margins.

Returns `Margins`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L170).

### `from_inches` {#from-inches}

```cpp
static constexpr Margins from_inches(
        float top,
        float bottom,
        float left,
        float right) noexcept;
```

Return margins from inch values.

Parameters: `top` (`float`), `bottom` (`float`), `left` (`float`), `right` (`float`).

Returns `Margins`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L184).

### `from_millimeters` {#from-millimeters}

```cpp
static constexpr Margins from_millimeters(
        float top,
        float bottom,
        float left,
        float right) noexcept;
```

Return margins from millimeter values.

Parameters: `top` (`float`), `bottom` (`float`), `left` (`float`), `right` (`float`).

Returns `Margins`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L206).

### `empty` {#empty}

```cpp
constexpr bool empty() const noexcept;
```

Return true when all margins are zero.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L224).

### `horizontal` {#horizontal}

```cpp
constexpr Point horizontal() const noexcept;
```

Return the total horizontal margin.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L237).

### `vertical` {#vertical}

```cpp
constexpr Point vertical() const noexcept;
```

Return the total vertical margin.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L247).

### `equals` {#equals}

```cpp
constexpr bool equals(const Margins &other) const noexcept;
```

Return true when two margin values are equal.

Parameters: `other` (`const Margins &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L258).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
