---
title: pdf::Metadata
description: Declarations and use of pdf::Metadata in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-metadata/
---
# pdf::Metadata {#api-pdf-metadata}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#metadata}

```cpp
struct Metadata
{
public:
    std::string title;

    std::string author;

    std::string subject;

    std::string creator = "pdf/1.0";

    std::string keywords;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L871).

## Members {#members}

### `title` {#title}

```cpp
std::string title;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L873).

### `author` {#author}

```cpp
std::string author;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L874).

### `subject` {#subject}

```cpp
std::string subject;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L875).

### `creator` {#creator}

```cpp
std::string creator = "pdf/1.0";
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L876).

### `keywords` {#keywords}

```cpp
std::string keywords;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L877).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
