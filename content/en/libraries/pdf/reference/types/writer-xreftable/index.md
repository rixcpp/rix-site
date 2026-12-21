---
title: rix::pdf::writer::XrefTable
description: Declarations and use of rix::pdf::writer::XrefTable in PDF 0.1.0.
route: /libraries/pdf/reference/types/writer-xreftable/
---
# rix::pdf::writer::XrefTable {#api-rix-pdf-writer-xreftable}

PDF cross-reference table writer.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/XrefTable.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#xreftable}

```cpp
class XrefTable
{
public:
    explicit XrefTable(const std::vector<std::size_t> &offsets);

    void write(
            std::string &output,
            int root_object_id,
            int info_object_id) const;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/XrefTable.hpp#L32).

## Members {#members}

### `XrefTable` {#xreftable-2}

```cpp
explicit XrefTable(const std::vector<std::size_t> &offsets);
```

Construct a cross-reference table writer.

Parameters: `offsets` (`const std::vector<std::size_t> &`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/XrefTable.hpp#L40).

### `write` {#write}

```cpp
void write(
        std::string &output,
        int root_object_id,
        int info_object_id) const;
```

Write the xref table, trailer, startxref, and EOF marker.

Parameters: `output` (`std::string &`), `root_object_id` (`int`), `info_object_id` (`int`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/XrefTable.hpp#L49).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
