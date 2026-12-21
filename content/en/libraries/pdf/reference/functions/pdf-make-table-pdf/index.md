---
title: pdf::make_table_pdf
description: Declarations and use of pdf::make_table_pdf in PDF 0.1.0.
route: /libraries/pdf/reference/functions/pdf-make-table-pdf/
---
# pdf::make_table_pdf {#api-pdf-make-table-pdf}

Quick table PDF: headers + rows of strings

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

## Declarations {#declarations}

### `make_table_pdf` {#make-table-pdf}

```cpp
inline void make_table_pdf(const std::string &path,
                             std::string_view title,
                             const std::vector<std::string> &headers,
                             const std::vector<std::vector<std::string>> &rows);
```

Parameters: `path` (`const std::string &`), `title` (`std::string_view`), `headers` (`const std::vector<std::string> &`), `rows` (`const std::vector<std::vector<std::string>> &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L1178).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
