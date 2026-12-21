---
title: pdf::Document
description: Declarations and use of pdf::Document in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-document/
---
# pdf::Document {#api-pdf-document}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#document}

```cpp
class Document
{
public:
    explicit Document(PageSize default_size = PageSize::A4(),
                          Margins default_margins = {});

    Page &add_page();

    Page &add_page(PageSize size, Margins margins = {});

    Page &page(std::size_t index);

    std::size_t page_count() const noexcept;

    Document &set_title(std::string_view v);

    Document &set_author(std::string_view v);

    Document &set_subject(std::string_view v);

    Document &set_keywords(std::string_view v);

    Document &set_creator(std::string_view v);

    std::string to_string() const;

    void save(const std::string &path) const;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L880).

## Members {#members}

### `Document` {#document-2}

```cpp
explicit Document(PageSize default_size = PageSize::A4(),
                      Margins default_margins = {});
```

Parameters: `default_size` (`PageSize`), `default_margins` (`Margins`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L883).

### `add_page` {#add-page}

```cpp
Page &add_page();
```

Add a new page with default size/margins, return reference

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L888).

### `add_page` {#add-page-2}

```cpp
Page &add_page(PageSize size, Margins margins = {});
```

Add a page with specific size

Parameters: `size` (`PageSize`), `margins` (`Margins`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L895).

### `page` {#page}

```cpp
Page &page(std::size_t index);
```

Access existing page by index

Parameters: `index` (`std::size_t`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L902).

### `page_count` {#page-count}

```cpp
std::size_t page_count() const noexcept;
```

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L903).

### `set_title` {#set-title}

```cpp
Document &set_title(std::string_view v);
```

Parameters: `v` (`std::string_view`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L905).

### `set_author` {#set-author}

```cpp
Document &set_author(std::string_view v);
```

Parameters: `v` (`std::string_view`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L910).

### `set_subject` {#set-subject}

```cpp
Document &set_subject(std::string_view v);
```

Parameters: `v` (`std::string_view`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L915).

### `set_keywords` {#set-keywords}

```cpp
Document &set_keywords(std::string_view v);
```

Parameters: `v` (`std::string_view`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L920).

### `set_creator` {#set-creator}

```cpp
Document &set_creator(std::string_view v);
```

Parameters: `v` (`std::string_view`).

Returns `Document &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L925).

### `to_string` {#to-string}

```cpp
std::string to_string() const;
```

Serialize the document to a PDF byte string

Returns `std::string`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L932).

### `save` {#save}

```cpp
void save(const std::string &path) const;
```

Save document to a file

Parameters: `path` (`const std::string &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L1138).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
