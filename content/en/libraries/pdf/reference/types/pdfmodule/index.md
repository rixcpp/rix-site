---
title: rix::pdf::PdfModule
description: Declarations and use of rix::pdf::PdfModule in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdfmodule/
---
# rix::pdf::PdfModule {#api-rix-pdf-pdfmodule}

Independent facade for document creation, serialization, file output, JPEG loading and error inspection.

Declared in `<rix/pdf/PdfModule.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#pdfmodule}

```cpp
class PdfModule
{
public:
    PdfErrorModule error{};

    PdfImageModule image{};

    PdfWriterModule writer{};

    Document document() const;

    Document document(
            PageSize page_size,
            Margins margins = Margins{}) const;

    PdfResult<std::string> write(
            const Document &document) const;

    PdfStatus save(
            const Document &document,
            std::string_view path) const;

    PdfStatus make_text(
            std::string_view path,
            std::string_view content,
            std::string_view title = "") const;

    std::string version() const;

    int version_major() const noexcept;

    int version_minor() const noexcept;

    int version_patch() const noexcept;

    int version_number() const noexcept;
};
```

High-level PDF facade exposed through rix.pdf.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L169).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto pdf = rix::pdf::module();
auto document = pdf.document();
auto result = pdf.write(document);
if (result.failed())
{
    // Inspect result.error().
}
```

## Members {#members}

### `error` {#error}

```cpp
PdfErrorModule error{};
```

Error helpers.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L175).

### `image` {#image}

```cpp
PdfImageModule image{};
```

Image helpers.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L180).

### `writer` {#writer}

```cpp
PdfWriterModule writer{};
```

Writer helpers.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L185).

### `document` {#document}

```cpp
Document document() const;
```

Create an empty PDF document.

Returns `Document`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L192).

### `document` {#document-2}

```cpp
Document document(
        PageSize page_size,
        Margins margins = Margins{}) const;
```

Create a PDF document with default page settings.

Parameters: `page_size` (`PageSize`), `margins` (`Margins`).

Returns `Document`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L201).

### `write` {#write}

```cpp
PdfResult<std::string> write(
        const Document &document) const;
```

Serialize a document into PDF bytes.

Parameters: `document` (`const Document &`).

Returns `PdfResult<std::string>`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L211).

### `save` {#save}

```cpp
PdfStatus save(
        const Document &document,
        std::string_view path) const;
```

Save a document to a PDF file.

Parameters: `document` (`const Document &`), `path` (`std::string_view`).

Returns `PdfStatus`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L221).

### `make_text` {#make-text}

```cpp
PdfStatus make_text(
        std::string_view path,
        std::string_view content,
        std::string_view title = "") const;
```

Generate and save a simple text PDF.

Parameters: `path` (`std::string_view`), `content` (`std::string_view`), `title` (`std::string_view`).

Returns `PdfStatus`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L233).

### `version` {#version}

```cpp
std::string version() const;
```

Return the package version string.

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L243).

### `version_major` {#version-major}

```cpp
int version_major() const noexcept;
```

Return the package major version.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L250).

### `version_minor` {#version-minor}

```cpp
int version_minor() const noexcept;
```

Return the package minor version.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L257).

### `version_patch` {#version-patch}

```cpp
int version_patch() const noexcept;
```

Return the package patch version.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L264).

### `version_number` {#version-number}

```cpp
int version_number() const noexcept;
```

Return the encoded package version number.

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/PdfModule.hpp#L271).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
