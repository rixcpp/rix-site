---
title: pdf::make_text_pdf
description: Declarations and use of pdf::make_text_pdf in PDF 0.1.0.
route: /libraries/pdf/reference/functions/pdf-make-text-pdf/
---
# pdf::make_text_pdf {#api-pdf-make-text-pdf}

Generate a simple single-page text document and save it

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `make_text_pdf` {#make-text-pdf}

```cpp
inline void make_text_pdf(
      const std::string &path,
      std::string_view content,
      std::string_view title = "",
      Font font = Font::Helvetica,
      float font_size = 12.f);
```

Parameters: `path` (`const std::string &`), `content` (`std::string_view`), `title` (`std::string_view`), `font` (`Font`), `font_size` (`float`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L1155).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
