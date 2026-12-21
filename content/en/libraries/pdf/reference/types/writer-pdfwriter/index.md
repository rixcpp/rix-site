---
title: rix::pdf::writer::PdfWriter
description: Declarations and use of rix::pdf::writer::PdfWriter in PDF 0.1.0.
route: /libraries/pdf/reference/types/writer-pdfwriter/
---
# rix::pdf::writer::PdfWriter {#api-rix-pdf-writer-pdfwriter}

PDF document serializer.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/PdfWriter.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdfwriter}

```cpp
class PdfWriter
{
public:
    PdfWriter() = default;

    PdfResult<std::string> write(
            const Document &document) const;

    PdfStatus save(
            const Document &document,
            std::string_view path) const;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/PdfWriter.hpp#L35).

## Members {#members}

### `PdfWriter` {#pdfwriter-2}

```cpp
PdfWriter() = default;
```

Construct a PDF writer.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/PdfWriter.hpp#L41).

### `write` {#write}

```cpp
PdfResult<std::string> write(
        const Document &document) const;
```

Serialize a document into PDF bytes.

Parameters: `document` (`const Document &`).

Returns `PdfResult<std::string>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/PdfWriter.hpp#L52).

### `save` {#save}

```cpp
PdfStatus save(
        const Document &document,
        std::string_view path) const;
```

Save a document to a PDF file.

Parameters: `document` (`const Document &`), `path` (`std::string_view`).

Returns `PdfStatus`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/PdfWriter.hpp#L62).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
