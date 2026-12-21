---
title: pdf::LineStyle
description: Declarations and use of pdf::LineStyle in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-linestyle/
---
# pdf::LineStyle {#api-pdf-linestyle}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Public interface {#linestyle}

```cpp
enum class LineStyle : uint8_t
{
    Solid,
    Dashed,
    Dotted
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L81).

## Members {#members}

### `Solid` {#solid}

```cpp
Solid
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L83).

### `Dashed` {#dashed}

```cpp
Dashed
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L84).

### `Dotted` {#dotted}

```cpp
Dotted
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L85).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
