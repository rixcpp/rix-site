---
title: rix::pdf::writer::character_width
description: Declarations and use of rix::pdf::writer::character_width in PDF 0.1.0.
route: /libraries/pdf/reference/functions/writer-character-width/
---
# rix::pdf::writer::character_width {#api-rix-pdf-writer-character-width}

Return the approximate width of a character.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/FontMetrics.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `character_width` {#character-width}

```cpp
int character_width(
      Font font,
      unsigned char character) noexcept;
```

Parameters: `font` (`Font`), `character` (`unsigned char`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontMetrics.hpp#L51).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
