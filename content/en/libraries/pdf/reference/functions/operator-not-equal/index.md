---
title: rix::pdf::operator!=
description: Declarations and use of rix::pdf::operator!= in PDF 0.1.0.
route: /libraries/pdf/reference/functions/operator-not-equal/
---
# rix::pdf::operator!= {#api-rix-pdf-operator-not-equal}

Compare two colors for inequality.

Declared in `<rix/pdf/core/Color.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
bool different = rix::pdf::Color::black() != rix::pdf::Color::white();
```

## Declarations {#declarations}

### `operator!=` {#operator-not-equal}

```cpp
constexpr bool operator!=(
      const Color &left,
      const Color &right) noexcept;
```

Parameters: `left` (`const Color &`), `right` (`const Color &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Color.hpp#L259).

### `operator!=` {#operator-not-equal-2}

```cpp
constexpr bool operator!=(
      const Margins &left,
      const Margins &right) noexcept;
```

Compare two margins for inequality.

Parameters: `left` (`const Margins &`), `right` (`const Margins &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/Margins.hpp#L299).

### `operator!=` {#operator-not-equal-3}

```cpp
constexpr bool operator!=(
      const PageSize &left,
      const PageSize &right) noexcept;
```

Compare two page sizes for inequality.

Parameters: `left` (`const PageSize &`), `right` (`const PageSize &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/core/PageSize.hpp#L279).

### `operator!=` {#operator-not-equal-4}

```cpp
constexpr bool operator!=(
      const BorderStyle &left,
      const BorderStyle &right) noexcept;
```

Compare two border styles for inequality.

Parameters: `left` (`const BorderStyle &`), `right` (`const BorderStyle &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/BorderStyle.hpp#L392).

### `operator!=` {#operator-not-equal-5}

```cpp
constexpr bool operator!=(
      const TextStyle &left,
      const TextStyle &right) noexcept;
```

Compare two text styles for inequality.

Parameters: `left` (`const TextStyle &`), `right` (`const TextStyle &`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/TextStyle.hpp#L301).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
