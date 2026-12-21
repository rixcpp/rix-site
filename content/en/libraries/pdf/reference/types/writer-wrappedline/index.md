---
title: rix::pdf::writer::WrappedLine
description: Declarations and use of rix::pdf::writer::WrappedLine in PDF 0.1.0.
route: /libraries/pdf/reference/types/writer-wrappedline/
---
# rix::pdf::writer::WrappedLine {#api-rix-pdf-writer-wrappedline}

A wrapped text line.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/FontMetrics.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#wrappedline}

```cpp
struct WrappedLine
{
public:
    std::string text;

    bool last_line = false;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontMetrics.hpp#L35).

## Members {#members}

### `text` {#text}

```cpp
std::string text;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontMetrics.hpp#L37).

### `last_line` {#last-line}

```cpp
bool last_line = false;
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontMetrics.hpp#L38).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
