---
title: rix::pdf::writer::escape_name
description: Declarations and use of rix::pdf::writer::escape_name in PDF 0.1.0.
route: /libraries/pdf/reference/functions/writer-escape-name/
---
# rix::pdf::writer::escape_name {#api-rix-pdf-writer-escape-name}

Escape a PDF name value.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/Escape.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `escape_name` {#escape-name}

```cpp
std::string escape_name(std::string_view value);
```

Parameters: `value` (`std::string_view`).

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/Escape.hpp#L56).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
