---
title: rix::pdf::Metadata
description: Declarations and use of rix::pdf::Metadata in PDF 0.1.0.
route: /libraries/pdf/reference/types/metadata/
---
# rix::pdf::Metadata {#api-rix-pdf-metadata}

Stores title, author, subject, creator and keywords.

Declared in `<rix/pdf/document/Metadata.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#metadata}

```cpp
class Metadata
{
public:
    Metadata();

    const std::string &title() const noexcept;

    void set_title(std::string value);

    const std::string &author() const noexcept;

    void set_author(std::string value);

    const std::string &subject() const noexcept;

    void set_subject(std::string value);

    const std::string &creator() const noexcept;

    void set_creator(std::string value);

    const std::string &keywords() const noexcept;

    void set_keywords(std::string value);

    void clear();

    bool empty() const noexcept;
};
```

PDF document metadata.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L31).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
document.set_title("Report");
document.set_author("Example application");
```

## Members {#members}

### `Metadata` {#metadata-2}

```cpp
Metadata();
```

Construct empty metadata.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L39).

### `title` {#title}

```cpp
const std::string &title() const noexcept;
```

Return the document title.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L46).

### `set_title` {#set-title}

```cpp
void set_title(std::string value);
```

Set the document title.

Parameters: `value` (`std::string`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L53).

### `author` {#author}

```cpp
const std::string &author() const noexcept;
```

Return the document author.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L60).

### `set_author` {#set-author}

```cpp
void set_author(std::string value);
```

Set the document author.

Parameters: `value` (`std::string`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L67).

### `subject` {#subject}

```cpp
const std::string &subject() const noexcept;
```

Return the document subject.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L74).

### `set_subject` {#set-subject}

```cpp
void set_subject(std::string value);
```

Set the document subject.

Parameters: `value` (`std::string`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L81).

### `creator` {#creator}

```cpp
const std::string &creator() const noexcept;
```

Return the document creator.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L88).

### `set_creator` {#set-creator}

```cpp
void set_creator(std::string value);
```

Set the document creator.

Parameters: `value` (`std::string`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L97).

### `keywords` {#keywords}

```cpp
const std::string &keywords() const noexcept;
```

Return the document keywords.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L104).

### `set_keywords` {#set-keywords}

```cpp
void set_keywords(std::string value);
```

Set the document keywords.

Parameters: `value` (`std::string`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L111).

### `clear` {#clear}

```cpp
void clear();
```

Clear all user-provided metadata.

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L118).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Return true when no user-provided metadata is set.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Metadata.hpp#L127).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
