---
title: rix::pdf::operator==
description: Declarations and use of rix::pdf::operator== in PDF 0.1.0.
route: /libraries/pdf/reference/functions/operator-equal/
---
# rix::pdf::operator== {#api-rix-pdf-operator-equal}

Compare two colors for equality.

Declared in `<rix/pdf/core/Color.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool same = rix::pdf::Color::black() == rix::pdf::Color::black();
```

## Declarations {#declarations}

### `operator==` {#operator-equal}

```cpp
constexpr bool operator==(
      const Color &left,
      const Color &right) noexcept;
```

Parameters: `left` (`const Color &`), `right` (`const Color &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L245).

### `operator==` {#operator-equal-2}

```cpp
constexpr bool operator==(
      const Margins &left,
      const Margins &right) noexcept;
```

Compare two margins for equality.

Parameters: `left` (`const Margins &`), `right` (`const Margins &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L285).

### `operator==` {#operator-equal-3}

```cpp
constexpr bool operator==(
      const PageSize &left,
      const PageSize &right) noexcept;
```

Compare two page sizes for equality.

Parameters: `left` (`const PageSize &`), `right` (`const PageSize &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L265).

### `operator==` {#operator-equal-4}

```cpp
constexpr bool operator==(
      const BorderStyle &left,
      const BorderStyle &right) noexcept;
```

Compare two border styles for equality.

Parameters: `left` (`const BorderStyle &`), `right` (`const BorderStyle &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L378).

### `operator==` {#operator-equal-5}

```cpp
constexpr bool operator==(
      const TextStyle &left,
      const TextStyle &right) noexcept;
```

Compare two text styles for equality.

Parameters: `left` (`const TextStyle &`), `right` (`const TextStyle &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L287).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
