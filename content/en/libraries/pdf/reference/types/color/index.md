---
title: rix::pdf::Color
description: Declarations and use of rix::pdf::Color in PDF 0.1.0.
route: /libraries/pdf/reference/types/color/
---
# rix::pdf::Color {#api-rix-pdf-color}

Stores red, green and blue components for drawing and text.

Declared in `<rix/pdf/core/Color.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#color}

```cpp
class Color
{
public:
    constexpr Color() noexcept = default;

    constexpr Color(float red, float green, float blue) noexcept;

    constexpr float red() const noexcept;

    constexpr float green() const noexcept;

    constexpr float blue() const noexcept;

    constexpr void set_red(float value) noexcept;

    constexpr void set_green(float value) noexcept;

    constexpr void set_blue(float value) noexcept;

    static constexpr Color black() noexcept;

    static constexpr Color white() noexcept;

    static constexpr Color red_color() noexcept;

    static constexpr Color green_color() noexcept;

    static constexpr Color blue_color() noexcept;

    static constexpr Color gray() noexcept;

    static constexpr Color light_gray() noexcept;

    static constexpr Color from_hex(std::uint32_t value) noexcept;

    constexpr bool equals(const Color &other) const noexcept;
};
```

RGB color value.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L30).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto blue = rix::pdf::Color::from_hex(0x215A93);
page.fill_rect(72.0F, 72.0F, 80.0F, 30.0F, blue);
```

## Members {#members}

### `Color` {#color-2}

```cpp
constexpr Color() noexcept = default;
```

Construct black.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L36).

### `Color` {#color-3}

```cpp
constexpr Color(float red, float green, float blue) noexcept;
```

Construct a color from normalized RGB components.

Parameters: `red` (`float`), `green` (`float`), `blue` (`float`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L47).

### `red` {#red}

```cpp
constexpr float red() const noexcept;
```

Return the red component.

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L59).

### `green` {#green}

```cpp
constexpr float green() const noexcept;
```

Return the green component.

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L69).

### `blue` {#blue}

```cpp
constexpr float blue() const noexcept;
```

Return the blue component.

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L79).

### `set_red` {#set-red}

```cpp
constexpr void set_red(float value) noexcept;
```

Set the red component.

Parameters: `value` (`float`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L89).

### `set_green` {#set-green}

```cpp
constexpr void set_green(float value) noexcept;
```

Set the green component.

Parameters: `value` (`float`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L99).

### `set_blue` {#set-blue}

```cpp
constexpr void set_blue(float value) noexcept;
```

Set the blue component.

Parameters: `value` (`float`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L109).

### `black` {#black}

```cpp
static constexpr Color black() noexcept;
```

Return black.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L119).

### `white` {#white}

```cpp
static constexpr Color white() noexcept;
```

Return white.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L129).

### `red_color` {#red-color}

```cpp
static constexpr Color red_color() noexcept;
```

Return red.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L139).

### `green_color` {#green-color}

```cpp
static constexpr Color green_color() noexcept;
```

Return green.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L149).

### `blue_color` {#blue-color}

```cpp
static constexpr Color blue_color() noexcept;
```

Return blue.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L159).

### `gray` {#gray}

```cpp
static constexpr Color gray() noexcept;
```

Return gray.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L169).

### `light_gray` {#light-gray}

```cpp
static constexpr Color light_gray() noexcept;
```

Return light gray.

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L179).

### `from_hex` {#from-hex}

```cpp
static constexpr Color from_hex(std::uint32_t value) noexcept;
```

Create a color from a hexadecimal RGB value.

Parameters: `value` (`std::uint32_t`).

Returns `Color`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L196).

### `equals` {#equals}

```cpp
constexpr bool equals(const Color &other) const noexcept;
```

Return true when two colors are equal.

Parameters: `other` (`const Color &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L210).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
