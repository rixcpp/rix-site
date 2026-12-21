---
title: rix::pdf::writer::FontRegistry
description: Declarations and use of rix::pdf::writer::FontRegistry in PDF 0.1.0.
route: /libraries/pdf/reference/types/writer-fontregistry/
---
# rix::pdf::writer::FontRegistry {#api-rix-pdf-writer-fontregistry}

Registry for fonts used by a PDF document.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/FontRegistry.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#fontregistry}

```cpp
class FontRegistry
{
public:
    FontRegistry() = default;

    void add(Font font);

    void add_all(const std::vector<Font> &fonts);

    bool contains(Font font) const noexcept;

    std::size_t size() const noexcept;

    bool empty() const noexcept;

    int assign_object_ids(int first_object_id);

    int object_id(Font font) const noexcept;

    static int page_font_index(
            const std::vector<Font> &page_fonts,
            Font font) noexcept;

    const std::vector<Font> &fonts() const noexcept;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L34).

## Members {#members}

### `FontRegistry` {#fontregistry-2}

```cpp
FontRegistry() = default;
```

Construct an empty font registry.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L40).

### `add` {#add}

```cpp
void add(Font font);
```

Register a font if it is not already registered.

Parameters: `font` (`Font`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L47).

### `add_all` {#add-all}

```cpp
void add_all(const std::vector<Font> &fonts);
```

Register all fonts from a range.

Parameters: `fonts` (`const std::vector<Font> &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L54).

### `contains` {#contains}

```cpp
bool contains(Font font) const noexcept;
```

Return true when the font is already registered.

Parameters: `font` (`Font`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L62).

### `size` {#size}

```cpp
std::size_t size() const noexcept;
```

Return the number of registered fonts.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L69).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Return true when no fonts are registered.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L76).

### `assign_object_ids` {#assign-object-ids}

```cpp
int assign_object_ids(int first_object_id);
```

Assign PDF object ids to registered fonts.

Parameters: `first_object_id` (`int`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L86).

### `object_id` {#object-id}

```cpp
int object_id(Font font) const noexcept;
```

Return the PDF object id for a font.

Parameters: `font` (`Font`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L94).

### `page_font_index` {#page-font-index}

```cpp
static int page_font_index(
        const std::vector<Font> &page_fonts,
        Font font) noexcept;
```

Return the page-local font resource index.

Parameters: `page_fonts` (`const std::vector<Font> &`), `font` (`Font`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L105).

### `fonts` {#fonts}

```cpp
const std::vector<Font> &fonts() const noexcept;
```

Return all registered fonts in stable order.

Returns `const std::vector<Font> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/FontRegistry.hpp#L114).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
