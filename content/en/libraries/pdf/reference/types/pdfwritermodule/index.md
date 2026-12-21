---
title: rix::pdf::PdfWriterModule
description: Declarations and use of rix::pdf::PdfWriterModule in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdfwritermodule/
---
# rix::pdf::PdfWriterModule {#api-rix-pdf-pdfwritermodule}

Writes complete PDF bytes or saves them to a path. The output is materialized before file writing.

Declared in `<rix/pdf/PdfModule.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdfwritermodule}

```cpp
class PdfWriterModule
{
public:
    PdfResult<std::string> write(
            const Document &document) const;

    PdfStatus save(
            const Document &document,
            std::string_view path) const;

    writer::PdfWriter create() const;
};
```

PDF writer helpers exposed through rix.pdf.writer.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L131).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto bytes = rix::pdf::module().writer.write(document);
if (bytes.failed())
{
    // Inspect bytes.error().
}
```

## Members {#members}

### `write` {#write}

```cpp
PdfResult<std::string> write(
        const Document &document) const;
```

Serialize a document into PDF bytes.

Parameters: `document` (`const Document &`).

Returns `PdfResult<std::string>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L140).

### `save` {#save}

```cpp
PdfStatus save(
        const Document &document,
        std::string_view path) const;
```

Save a document to a PDF file.

Parameters: `document` (`const Document &`), `path` (`std::string_view`).

Returns `PdfStatus`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L150).

### `create` {#create}

```cpp
writer::PdfWriter create() const;
```

Return a standalone PDF writer.

Returns `writer::PdfWriter`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L159).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
