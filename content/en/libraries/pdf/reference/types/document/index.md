---
title: rix::pdf::Document
description: Declarations and use of rix::pdf::Document in PDF 0.1.0.
route: /libraries/pdf/reference/types/document/
---
# rix::pdf::Document {#api-rix-pdf-document}

Owns pages and metadata. Adding a page can invalidate references to earlier pages because pages are held in a vector.

Declared in `<rix/pdf/document/Document.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#document}

```cpp
class Document
{
public:
    Document();

    explicit Document(
            PageSize default_size,
            Margins default_margins = Margins{});

    const PageSize &default_page_size() const noexcept;

    Document &set_default_page_size(PageSize value) noexcept;

    const Margins &default_margins() const noexcept;

    Document &set_default_margins(Margins value) noexcept;

    Page &add_page();

    Page &add_page(PageSize size);

    Page &add_page(PageSize size, Margins margins);

    Page &page(std::size_t index);

    const Page &page(std::size_t index) const;

    const std::vector<Page> &pages() const noexcept;

    std::vector<Page> &pages() noexcept;

    std::size_t page_count() const noexcept;

    bool empty() const noexcept;

    void clear_pages();

    const Metadata &metadata() const noexcept;

    Metadata &metadata() noexcept;

    Document &set_metadata(Metadata value) noexcept;

    Document &set_title(std::string value);

    Document &set_author(std::string value);

    Document &set_subject(std::string value);

    Document &set_creator(std::string value);

    Document &set_keywords(std::string value);
};
```

PDF document model.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L37).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::pdf::Document document;
auto &page = document.add_page();
page.text(page.x_left(), page.y_top(), "Report");
```

## Members {#members}

### `Document` {#document-2}

```cpp
Document();
```

Construct a document with A4 pages and default margins.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L43).

### `Document` {#document-3}

```cpp
explicit Document(
        PageSize default_size,
        Margins default_margins = Margins{});
```

Construct a document with default page settings.

Parameters: `default_size` (`PageSize`), `default_margins` (`Margins`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L51).

### `default_page_size` {#default-page-size}

```cpp
const PageSize &default_page_size() const noexcept;
```

Return the default page size.

Returns `const PageSize &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L60).

### `set_default_page_size` {#set-default-page-size}

```cpp
Document &set_default_page_size(PageSize value) noexcept;
```

Set the default page size.

Parameters: `value` (`PageSize`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L68).

### `default_margins` {#default-margins}

```cpp
const Margins &default_margins() const noexcept;
```

Return the default page margins.

Returns `const Margins &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L75).

### `set_default_margins` {#set-default-margins}

```cpp
Document &set_default_margins(Margins value) noexcept;
```

Set the default page margins.

Parameters: `value` (`Margins`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L83).

### `add_page` {#add-page}

```cpp
Page &add_page();
```

Add a page using the document defaults.

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L90).

### `add_page` {#add-page-2}

```cpp
Page &add_page(PageSize size);
```

Add a page with a custom size.

Parameters: `size` (`PageSize`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L98).

### `add_page` {#add-page-3}

```cpp
Page &add_page(PageSize size, Margins margins);
```

Add a page with custom size and margins.

Parameters: `size` (`PageSize`), `margins` (`Margins`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L107).

### `page` {#page}

```cpp
Page &page(std::size_t index);
```

Return the page at the given index.

Parameters: `index` (`std::size_t`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L115).

### `page` {#page-2}

```cpp
const Page &page(std::size_t index) const;
```

Return the page at the given index.

Parameters: `index` (`std::size_t`).

Returns `const Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L123).

### `pages` {#pages}

```cpp
const std::vector<Page> &pages() const noexcept;
```

Return all pages.

Returns `const std::vector<Page> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L130).

### `pages` {#pages-2}

```cpp
std::vector<Page> &pages() noexcept;
```

Return all pages.

Returns `std::vector<Page> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L137).

### `page_count` {#page-count}

```cpp
std::size_t page_count() const noexcept;
```

Return the number of pages.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L144).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Return true when the document has no pages.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L151).

### `clear_pages` {#clear-pages}

```cpp
void clear_pages();
```

Remove all pages.

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L156).

### `metadata` {#metadata}

```cpp
const Metadata &metadata() const noexcept;
```

Return document metadata.

Returns `const Metadata &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L163).

### `metadata` {#metadata-2}

```cpp
Metadata &metadata() noexcept;
```

Return document metadata.

Returns `Metadata &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L170).

### `set_metadata` {#set-metadata}

```cpp
Document &set_metadata(Metadata value) noexcept;
```

Set document metadata.

Parameters: `value` (`Metadata`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L178).

### `set_title` {#set-title}

```cpp
Document &set_title(std::string value);
```

Set the document title.

Parameters: `value` (`std::string`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L186).

### `set_author` {#set-author}

```cpp
Document &set_author(std::string value);
```

Set the document author.

Parameters: `value` (`std::string`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L194).

### `set_subject` {#set-subject}

```cpp
Document &set_subject(std::string value);
```

Set the document subject.

Parameters: `value` (`std::string`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L202).

### `set_creator` {#set-creator}

```cpp
Document &set_creator(std::string value);
```

Set the document creator.

Parameters: `value` (`std::string`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L210).

### `set_keywords` {#set-keywords}

```cpp
Document &set_keywords(std::string value);
```

Set the document keywords.

Parameters: `value` (`std::string`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Document.hpp#L218).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
