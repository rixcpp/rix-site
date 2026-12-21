---
title: rix::pdf::writer::ObjectWriter
description: Declarations and use of rix::pdf::writer::ObjectWriter in PDF 0.1.0.
route: /libraries/pdf/reference/types/writer-objectwriter/
---
# rix::pdf::writer::ObjectWriter {#api-rix-pdf-writer-objectwriter}

Low-level PDF object writer.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/ObjectWriter.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#objectwriter}

```cpp
class ObjectWriter
{
public:
    ObjectWriter(
            std::string &output,
            std::vector<std::size_t> &offsets);

    void write_header();

    void write_catalog(
            int object_id,
            int pages_object_id);

    void write_pages(
            int object_id,
            int first_page_object_id,
            int page_count);

    void write_page(
            int object_id,
            int pages_object_id,
            int content_object_id,
            const Page &page,
            const FontRegistry &fonts,
            const ImageRegistry &images);

    void write_content_stream(
            int object_id,
            const Page &page);

    void write_font(
            int object_id,
            Font font);

    void write_image(
            int object_id,
            const Image &image);

    void write_info(
            int object_id,
            const Metadata &metadata);
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L38).

## Members {#members}

### `ObjectWriter` {#objectwriter-2}

```cpp
ObjectWriter(
        std::string &output,
        std::vector<std::size_t> &offsets);
```

Construct an object writer.

Parameters: `output` (`std::string &`), `offsets` (`std::vector<std::size_t> &`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L47).

### `write_header` {#write-header}

```cpp
void write_header();
```

Write the PDF header.

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L54).

### `write_catalog` {#write-catalog}

```cpp
void write_catalog(
        int object_id,
        int pages_object_id);
```

Write the catalog object.

Parameters: `object_id` (`int`), `pages_object_id` (`int`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L62).

### `write_pages` {#write-pages}

```cpp
void write_pages(
        int object_id,
        int first_page_object_id,
        int page_count);
```

Write the pages tree object.

Parameters: `object_id` (`int`), `first_page_object_id` (`int`), `page_count` (`int`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L73).

### `write_page` {#write-page}

```cpp
void write_page(
        int object_id,
        int pages_object_id,
        int content_object_id,
        const Page &page,
        const FontRegistry &fonts,
        const ImageRegistry &images);
```

Write a page object.

Parameters: `object_id` (`int`), `pages_object_id` (`int`), `content_object_id` (`int`), `page` (`const Page &`), `fonts` (`const FontRegistry &`), `images` (`const ImageRegistry &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L88).

### `write_content_stream` {#write-content-stream}

```cpp
void write_content_stream(
        int object_id,
        const Page &page);
```

Write a page content stream object.

Parameters: `object_id` (`int`), `page` (`const Page &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L102).

### `write_font` {#write-font}

```cpp
void write_font(
        int object_id,
        Font font);
```

Write a standard Type 1 font object.

Parameters: `object_id` (`int`), `font` (`Font`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L112).

### `write_image` {#write-image}

```cpp
void write_image(
        int object_id,
        const Image &image);
```

Write a JPEG image XObject.

Parameters: `object_id` (`int`), `image` (`const Image &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L122).

### `write_info` {#write-info}

```cpp
void write_info(
        int object_id,
        const Metadata &metadata);
```

Write the PDF info dictionary.

Parameters: `object_id` (`int`), `metadata` (`const Metadata &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ObjectWriter.hpp#L132).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
