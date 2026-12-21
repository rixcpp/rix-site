---
title: rix::pdf::FontFamily
description: Declarations and use of rix::pdf::FontFamily in PDF 0.1.0.
route: /libraries/pdf/reference/types/fontfamily/
---
# rix::pdf::FontFamily {#api-rix-pdf-fontfamily}

Standard PDF font family.

Declared in `<rix/pdf/core/Font.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#fontfamily}

```cpp
enum class FontFamily : std::uint8_t
{
    Helvetica,
    Times,
    Courier,
    Symbol,
    ZapfDingbats
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L28).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto font = rix::pdf::make_font(rix::pdf::FontFamily::Times, rix::pdf::FontStyle::Bold);
```

## Members {#members}

### `Helvetica` {#helvetica}

```cpp
Helvetica
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L30).

### `Times` {#times}

```cpp
Times
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L31).

### `Courier` {#courier}

```cpp
Courier
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L32).

### `Symbol` {#symbol}

```cpp
Symbol
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L33).

### `ZapfDingbats` {#zapfdingbats}

```cpp
ZapfDingbats
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Font.hpp#L34).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
