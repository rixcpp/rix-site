---
title: rix::pdf::writer::ImageRegistry
description: Declarations and use of rix::pdf::writer::ImageRegistry in PDF 0.1.0.
route: /libraries/pdf/reference/types/writer-imageregistry/
---
# rix::pdf::writer::ImageRegistry {#api-rix-pdf-writer-imageregistry}

Registry for images used by a PDF document.

**Low-level or implementation-reachable interface.** This declaration is present in an installed header but lies outside the primary facade. No independent compatibility promise is established.

Declared in `<rix/pdf/writer/ImageRegistry.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#imageregistry}

```cpp
class ImageRegistry
{
public:
    ImageRegistry() = default;

    void add(const Image *image);

    void add_all(const std::vector<const Image *> &images);

    bool contains(const Image *image) const noexcept;

    std::size_t size() const noexcept;

    bool empty() const noexcept;

    int assign_object_ids(int first_object_id);

    int object_id(const Image *image) const noexcept;

    static int page_image_index(
            const std::vector<const Image *> &page_images,
            const Image *image) noexcept;

    const std::vector<const Image *> &images() const noexcept;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L34).

## Members {#members}

### `ImageRegistry` {#imageregistry-2}

```cpp
ImageRegistry() = default;
```

Construct an empty image registry.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L40).

### `add` {#add}

```cpp
void add(const Image *image);
```

Register an image if it is not already registered.

Parameters: `image` (`const Image *`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L49).

### `add_all` {#add-all}

```cpp
void add_all(const std::vector<const Image *> &images);
```

Register all images from a range.

Parameters: `images` (`const std::vector<const Image *> &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L56).

### `contains` {#contains}

```cpp
bool contains(const Image *image) const noexcept;
```

Return true when the image is already registered.

Parameters: `image` (`const Image *`).

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L64).

### `size` {#size}

```cpp
std::size_t size() const noexcept;
```

Return the number of registered images.

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L71).

### `empty` {#empty}

```cpp
bool empty() const noexcept;
```

Return true when no images are registered.

Returns `bool`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L78).

### `assign_object_ids` {#assign-object-ids}

```cpp
int assign_object_ids(int first_object_id);
```

Assign PDF object ids to registered images.

Parameters: `first_object_id` (`int`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L88).

### `object_id` {#object-id}

```cpp
int object_id(const Image *image) const noexcept;
```

Return the PDF object id for an image.

Parameters: `image` (`const Image *`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L96).

### `page_image_index` {#page-image-index}

```cpp
static int page_image_index(
        const std::vector<const Image *> &page_images,
        const Image *image) noexcept;
```

Return the page-local image resource index.

Parameters: `page_images` (`const std::vector<const Image *> &`), `image` (`const Image *`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L107).

### `images` {#images}

```cpp
const std::vector<const Image *> &images() const noexcept;
```

Return all registered images in stable order.

Returns `const std::vector<const Image *> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/writer/ImageRegistry.hpp#L116).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
