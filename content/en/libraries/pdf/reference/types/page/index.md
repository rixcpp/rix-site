---
title: rix::pdf::Page
description: Declarations and use of rix::pdf::Page in PDF 0.1.0.
route: /libraries/pdf/reference/types/page/
---
# rix::pdf::Page {#api-rix-pdf-page}

Records page drawing commands. Image placements borrow Image objects, which must stay alive at stable addresses through serialization.

Declared in `<rix/pdf/document/Page.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#page}

```cpp
class Page
{
public:
    explicit Page(
            PageSize size = PageSize::A4(),
            Margins margins = Margins{});

    const PageSize &size() const noexcept;

    const Margins &margins() const noexcept;

    Point width() const noexcept;

    Point height() const noexcept;

    Point content_width() const noexcept;

    Point content_height() const noexcept;

    Point x_left() const noexcept;

    Point x_right() const noexcept;

    Point y_top() const noexcept;

    Point y_bottom() const noexcept;

    Page &text(
            Point x,
            Point y,
            std::string_view value,
            TextStyle style = TextStyle{});

    Page &text_aligned(
            Point x,
            Point y,
            Point width,
            std::string_view value,
            Align align = Align::Left,
            TextStyle style = TextStyle{});

    Point paragraph(
            Point x,
            Point y,
            Point width,
            std::string_view value,
            Align align = Align::Left,
            TextStyle style = TextStyle{});

    Point heading(
            Point x,
            Point y,
            std::string_view value,
            int level = 1,
            Color color = Color::black());

    Page &line(
            Point x1,
            Point y1,
            Point x2,
            Point y2,
            Point width = 1.0F,
            Color color = Color::black(),
            LineStyle style = LineStyle::Solid);

    Page &rect(
            Point x,
            Point y,
            Point width,
            Point height,
            Point line_width = 1.0F,
            Color color = Color::black());

    Page &fill_rect(
            Point x,
            Point y,
            Point width,
            Point height,
            Color color);

    Page &fill_stroke_rect(
            Point x,
            Point y,
            Point width,
            Point height,
            Color fill_color,
            Color stroke_color,
            Point line_width = 1.0F);

    Page &circle(
            Point cx,
            Point cy,
            Point radius,
            Point line_width = 1.0F,
            Color color = Color::black(),
            bool filled = false);

    Page &hrule(
            Point y,
            Point x_start = -1.0F,
            Point x_end = -1.0F,
            Point width = 0.5F,
            Color color = Color::gray());

    Page &image(
            const Image &image,
            Point x,
            Point y,
            Point width,
            Point height);

    Page &image_fit(
            const Image &image,
            Point x,
            Point y,
            Point max_width,
            Point max_height);

    Point table(
            Point x,
            Point y,
            const Table &table);

    Page &page_number(
            int number,
            int total = -1,
            Point y = -1.0F,
            TextStyle style = TextStyle::small());

    const std::string &content_stream() const noexcept;

    const std::vector<Font> &fonts() const noexcept;

    const std::vector<const Image *> &images() const noexcept;

    int font_index(Font font) const noexcept;
};
```

A single PDF page.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L44).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto &page = document.add_page();
page.text(page.x_left(), page.y_top(), "Hello");
```

## Members {#members}

### `Page` {#page-2}

```cpp
explicit Page(
        PageSize size = PageSize::A4(),
        Margins margins = Margins{});
```

Construct a page.

Parameters: `size` (`PageSize`), `margins` (`Margins`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L53).

### `size` {#size}

```cpp
const PageSize &size() const noexcept;
```

Return the page size.

Returns `const PageSize &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L62).

### `margins` {#margins}

```cpp
const Margins &margins() const noexcept;
```

Return the page margins.

Returns `const Margins &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L69).

### `width` {#width}

```cpp
Point width() const noexcept;
```

Return the page width.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L76).

### `height` {#height}

```cpp
Point height() const noexcept;
```

Return the page height.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L83).

### `content_width` {#content-width}

```cpp
Point content_width() const noexcept;
```

Return the content width inside margins.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L90).

### `content_height` {#content-height}

```cpp
Point content_height() const noexcept;
```

Return the content height inside margins.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L97).

### `x_left` {#x-left}

```cpp
Point x_left() const noexcept;
```

Return the left content X position.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L104).

### `x_right` {#x-right}

```cpp
Point x_right() const noexcept;
```

Return the right content X position.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L111).

### `y_top` {#y-top}

```cpp
Point y_top() const noexcept;
```

Return the top content Y position.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L118).

### `y_bottom` {#y-bottom}

```cpp
Point y_bottom() const noexcept;
```

Return the bottom content Y position.

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L125).

### `text` {#text}

```cpp
Page &text(
        Point x,
        Point y,
        std::string_view value,
        TextStyle style = TextStyle{});
```

Draw one line of text.

Parameters: `x` (`Point`), `y` (`Point`), `value` (`std::string_view`), `style` (`TextStyle`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L136).

### `text_aligned` {#text-aligned}

```cpp
Page &text_aligned(
        Point x,
        Point y,
        Point width,
        std::string_view value,
        Align align = Align::Left,
        TextStyle style = TextStyle{});
```

Draw one line of aligned text inside a width.

Parameters: `x` (`Point`), `y` (`Point`), `width` (`Point`), `value` (`std::string_view`), `align` (`Align`), `style` (`TextStyle`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L153).

### `paragraph` {#paragraph}

```cpp
Point paragraph(
        Point x,
        Point y,
        Point width,
        std::string_view value,
        Align align = Align::Left,
        TextStyle style = TextStyle{});
```

Draw a wrapped paragraph.

Parameters: `x` (`Point`), `y` (`Point`), `width` (`Point`), `value` (`std::string_view`), `align` (`Align`), `style` (`TextStyle`).

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L172).

### `heading` {#heading}

```cpp
Point heading(
        Point x,
        Point y,
        std::string_view value,
        int level = 1,
        Color color = Color::black());
```

Draw a heading.

Parameters: `x` (`Point`), `y` (`Point`), `value` (`std::string_view`), `level` (`int`), `color` (`Color`).

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L190).

### `line` {#line}

```cpp
Page &line(
        Point x1,
        Point y1,
        Point x2,
        Point y2,
        Point width = 1.0F,
        Color color = Color::black(),
        LineStyle style = LineStyle::Solid);
```

Draw a straight line.

Parameters: `x1` (`Point`), `y1` (`Point`), `x2` (`Point`), `y2` (`Point`), `width` (`Point`), `color` (`Color`), `style` (`LineStyle`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L202).

### `rect` {#rect}

```cpp
Page &rect(
        Point x,
        Point y,
        Point width,
        Point height,
        Point line_width = 1.0F,
        Color color = Color::black());
```

Draw a stroked rectangle.

Parameters: `x` (`Point`), `y` (`Point`), `width` (`Point`), `height` (`Point`), `line_width` (`Point`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L216).

### `fill_rect` {#fill-rect}

```cpp
Page &fill_rect(
        Point x,
        Point y,
        Point width,
        Point height,
        Color color);
```

Draw a filled rectangle.

Parameters: `x` (`Point`), `y` (`Point`), `width` (`Point`), `height` (`Point`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L229).

### `fill_stroke_rect` {#fill-stroke-rect}

```cpp
Page &fill_stroke_rect(
        Point x,
        Point y,
        Point width,
        Point height,
        Color fill_color,
        Color stroke_color,
        Point line_width = 1.0F);
```

Draw a filled and stroked rectangle.

Parameters: `x` (`Point`), `y` (`Point`), `width` (`Point`), `height` (`Point`), `fill_color` (`Color`), `stroke_color` (`Color`), `line_width` (`Point`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L241).

### `circle` {#circle}

```cpp
Page &circle(
        Point cx,
        Point cy,
        Point radius,
        Point line_width = 1.0F,
        Color color = Color::black(),
        bool filled = false);
```

Draw a circle.

Parameters: `cx` (`Point`), `cy` (`Point`), `radius` (`Point`), `line_width` (`Point`), `color` (`Color`), `filled` (`bool`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L255).

### `hrule` {#hrule}

```cpp
Page &hrule(
        Point y,
        Point x_start = -1.0F,
        Point x_end = -1.0F,
        Point width = 0.5F,
        Color color = Color::gray());
```

Draw a horizontal rule.

Parameters: `y` (`Point`), `x_start` (`Point`), `x_end` (`Point`), `width` (`Point`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L268).

### `image` {#image}

```cpp
Page &image(
        const Image &image,
        Point x,
        Point y,
        Point width,
        Point height);
```

Place an image.

Parameters: `image` (`const Image &`), `x` (`Point`), `y` (`Point`), `width` (`Point`), `height` (`Point`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L280).

### `image_fit` {#image-fit}

```cpp
Page &image_fit(
        const Image &image,
        Point x,
        Point y,
        Point max_width,
        Point max_height);
```

Place an image while preserving aspect ratio.

Parameters: `image` (`const Image &`), `x` (`Point`), `y` (`Point`), `max_width` (`Point`), `max_height` (`Point`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L292).

### `table` {#table}

```cpp
Point table(
        Point x,
        Point y,
        const Table &table);
```

Draw a table.

Parameters: `x` (`Point`), `y` (`Point`), `table` (`const Table &`).

Returns `Point`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L307).

### `page_number` {#page-number}

```cpp
Page &page_number(
        int number,
        int total = -1,
        Point y = -1.0F,
        TextStyle style = TextStyle::small());
```

Draw a page number.

Parameters: `number` (`int`), `total` (`int`), `y` (`Point`), `style` (`TextStyle`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L317).

### `content_stream` {#content-stream}

```cpp
const std::string &content_stream() const noexcept;
```

Return the internal PDF content stream.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L328).

### `fonts` {#fonts}

```cpp
const std::vector<Font> &fonts() const noexcept;
```

Return fonts used by this page.

Returns `const std::vector<Font> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L335).

### `images` {#images}

```cpp
const std::vector<const Image *> &images() const noexcept;
```

Return images used by this page.

Returns `const std::vector<const Image *> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L342).

### `font_index` {#font-index}

```cpp
int font_index(Font font) const noexcept;
```

Return the local font resource index.

Parameters: `font` (`Font`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/document/Page.hpp#L350).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
