---
title: rix::pdf::writer::format_point
description: Declarations and use of rix::pdf::writer::format_point in PDF 0.1.0.
route: /libraries/pdf/reference/functions/writer-format-point/
---
# rix::pdf::writer::format_point {#api-rix-pdf-writer-format-point}

Format a PDF point value for PDF content streams.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/FloatFormat.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `format_point` {#format-point}

```cpp
std::string format_point(Point value);
```

Parameters: `value` (`Point`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FloatFormat.hpp#L42).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
