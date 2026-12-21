---
title: rix::pdf::PageSize
description: Declarations and use of rix::pdf::PageSize in PDF 0.1.0.
route: /libraries/pdf/reference/types/pagesize/
---
# rix::pdf::PageSize {#api-rix-pdf-pagesize}

Stores page width and height in PDF points; provides named and custom sizes.

Declared in `<rix/pdf/core/PageSize.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pagesize}

```cpp
class PageSize
{
public:
    constexpr PageSize() noexcept = default;

    constexpr PageSize(Point width, Point height) noexcept;

    constexpr Point width() const noexcept;

    constexpr Point height() const noexcept;

    constexpr void set_width(Point value) noexcept;

    constexpr void set_height(Point value) noexcept;

    constexpr bool valid() const noexcept;

    constexpr bool landscape() const noexcept;

    constexpr bool portrait() const noexcept;

    constexpr PageSize as_landscape() const noexcept;

    constexpr PageSize as_portrait() const noexcept;

    constexpr bool equals(const PageSize &other) const noexcept;

    static constexpr PageSize A4() noexcept;

    static constexpr PageSize A3() noexcept;

    static constexpr PageSize Letter() noexcept;

    static constexpr PageSize Legal() noexcept;

    static constexpr PageSize custom(
            Point width,
            Point height) noexcept;

    static constexpr PageSize from_inches(
            float width,
            float height) noexcept;

    static constexpr PageSize from_millimeters(
            float width,
            float height) noexcept;
};
```

PDF page size.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L30).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto size = rix::pdf::PageSize::A4();
rix::pdf::Document document(size);
```

## Members {#members}

### `PageSize` {#pagesize-2}

```cpp
constexpr PageSize() noexcept = default;
```

Construct an A4 page size.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L36).

### `PageSize` {#pagesize-3}

```cpp
constexpr PageSize(Point width, Point height) noexcept;
```

Construct a custom page size.

Parameters: `width` (`Point`), `height` (`Point`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L46).

### `width` {#width}

```cpp
constexpr Point width() const noexcept;
```

Return the page width.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L57).

### `height` {#height}

```cpp
constexpr Point height() const noexcept;
```

Return the page height.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L67).

### `set_width` {#set-width}

```cpp
constexpr void set_width(Point value) noexcept;
```

Set the page width.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L79).

### `set_height` {#set-height}

```cpp
constexpr void set_height(Point value) noexcept;
```

Set the page height.

Parameters: `value` (`Point`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L91).

### `valid` {#valid}

```cpp
constexpr bool valid() const noexcept;
```

Return true when the page size has positive width and height.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L101).

### `landscape` {#landscape}

```cpp
constexpr bool landscape() const noexcept;
```

Return true when the page is landscape.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L111).

### `portrait` {#portrait}

```cpp
constexpr bool portrait() const noexcept;
```

Return true when the page is portrait.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L121).

### `as_landscape` {#as-landscape}

```cpp
constexpr PageSize as_landscape() const noexcept;
```

Return a landscape version of the page size.

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L131).

### `as_portrait` {#as-portrait}

```cpp
constexpr PageSize as_portrait() const noexcept;
```

Return a portrait version of the page size.

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L143).

### `equals` {#equals}

```cpp
constexpr bool equals(const PageSize &other) const noexcept;
```

Return true when two page sizes are equal.

Parameters: `other` (`const PageSize &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L156).

### `A4` {#a4}

```cpp
static constexpr PageSize A4() noexcept;
```

Return the A4 page size.

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L167).

### `A3` {#a3}

```cpp
static constexpr PageSize A3() noexcept;
```

Return the A3 page size.

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L177).

### `Letter` {#letter}

```cpp
static constexpr PageSize Letter() noexcept;
```

Return the Letter page size.

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L187).

### `Legal` {#legal}

```cpp
static constexpr PageSize Legal() noexcept;
```

Return the Legal page size.

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L197).

### `custom` {#custom}

```cpp
static constexpr PageSize custom(
        Point width,
        Point height) noexcept;
```

Return a custom page size.

Parameters: `width` (`Point`), `height` (`Point`).

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L209).

### `from_inches` {#from-inches}

```cpp
static constexpr PageSize from_inches(
        float width,
        float height) noexcept;
```

Return a custom page size from inch values.

Parameters: `width` (`float`), `height` (`float`).

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L223).

### `from_millimeters` {#from-millimeters}

```cpp
static constexpr PageSize from_millimeters(
        float width,
        float height) noexcept;
```

Return a custom page size from millimeter values.

Parameters: `width` (`float`), `height` (`float`).

Returns `PageSize`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L239).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
