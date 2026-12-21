---
title: rix::pdf::Font
description: Declarations and use of rix::pdf::Font in PDF 0.1.0.
route: /libraries/pdf/reference/types/font/
---
# rix::pdf::Font {#api-rix-pdf-font}

Selects a built-in PDF base font. Arbitrary font embedding is not provided by this API.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#font}

```cpp
enum class Font : std::uint8_t
{
    Helvetica,
    HelveticaBold,
    HelveticaOblique,
    HelveticaBoldOblique,
    Times,
    TimesBold,
    TimesItalic,
    TimesBoldItalic,
    Courier,
    CourierBold,
    CourierOblique,
    CourierBoldOblique,
    Symbol,
    ZapfDingbats
};
```

Standard PDF Type 1 font.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L54).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto font = rix::pdf::Font::HelveticaBold;
auto name = rix::pdf::base_font_name(font);
```

## Members {#members}

### `Helvetica` {#helvetica}

```cpp
Helvetica
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L56).

### `HelveticaBold` {#helveticabold}

```cpp
HelveticaBold
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L57).

### `HelveticaOblique` {#helveticaoblique}

```cpp
HelveticaOblique
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L58).

### `HelveticaBoldOblique` {#helveticaboldoblique}

```cpp
HelveticaBoldOblique
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L59).

### `Times` {#times}

```cpp
Times
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L61).

### `TimesBold` {#timesbold}

```cpp
TimesBold
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L62).

### `TimesItalic` {#timesitalic}

```cpp
TimesItalic
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L63).

### `TimesBoldItalic` {#timesbolditalic}

```cpp
TimesBoldItalic
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L64).

### `Courier` {#courier}

```cpp
Courier
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L66).

### `CourierBold` {#courierbold}

```cpp
CourierBold
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L67).

### `CourierOblique` {#courieroblique}

```cpp
CourierOblique
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L68).

### `CourierBoldOblique` {#courierboldoblique}

```cpp
CourierBoldOblique
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L69).

### `Symbol` {#symbol}

```cpp
Symbol
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L71).

### `ZapfDingbats` {#zapfdingbats}

```cpp
ZapfDingbats
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L72).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
