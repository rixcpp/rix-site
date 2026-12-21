---
title: pdf::Page
description: Declarations and use of pdf::Page in PDF 0.1.0.
route: /libraries/pdf/reference/types/pdf-page/
---
# pdf::Page {#api-pdf-page}

**Compatibility interface.** This belongs to the separate `<rix/pdf/pdf.hpp>` header and global `pdf` namespace. Prefer `<rix/pdf.hpp>` for new code. No cross-version compatibility promise is established.

Declared in `<rix/pdf/pdf.hpp>`. Available in `rixcpp/pdf@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#page}

```cpp
class Page
{
public:
    explicit Page(PageSize size, Margins margins = {});

    float width() const noexcept;

    float height() const noexcept;

    float content_width() const noexcept;

    float content_height() const noexcept;

    float x_left() const noexcept;

    float x_right() const noexcept;

    float y_top() const noexcept;

    float y_bottom() const noexcept;

    Page &text(float x, float y, std::string_view str,
                   Font font = Font::Helvetica, float size = 12.f,
                   Color color = Color::black());

    Page &text_aligned(float x, float y, float width, std::string_view str,
                           Font font, float size, Color color, Align align);

    float paragraph(float x, float y, float max_width, std::string_view str,
                        Font font = Font::Helvetica, float size = 12.f,
                        Color color = Color::black(), Align align = Align::Left,
                        float line_spacing = 1.4f);

    float heading(float x, float y, std::string_view str,
                      int level = 1, Color color = Color::black());

    Page &line(float x1, float y1, float x2, float y2,
                   float width = 1.f, Color color = Color::black(),
                   LineStyle style = LineStyle::Solid);

    Page &rect(float x, float y, float w, float h,
                   float line_width = 1.f, Color color = Color::black());

    Page &fill_rect(float x, float y, float w, float h, Color fill_color);

    Page &fill_stroke_rect(float x, float y, float w, float h,
                               Color fill_color, Color stroke_color,
                               float line_width = 1.f);

    Page &circle(float cx, float cy, float r,
                     float line_width = 1.f, Color color = Color::black(),
                     bool filled = false);

    Page &hrule(float y, float x_start = -1, float x_end = -1,
                    float width = 0.5f, Color color = Color::gray());

    Page &image(const Image &img, float x, float y, float w, float h);

    Page &image_fit(const Image &img, float x, float y, float max_w, float max_h);

    float draw_table(float x, float y,
                         const std::vector<float> &col_widths,
                         const std::vector<TableRow> &rows,
                         const TableStyle &style = {});

    Page &page_number(int num, int total = -1,
                          float y = -1,
                          Font font = Font::Helvetica, float size = 9.f,
                          Color color = Color::gray());

    const std::string &stream() const noexcept;

    const std::vector<Font> &fonts() const noexcept;

    const std::vector<const Image *> &images() const noexcept;

    int image_count() const noexcept;

    int font_index(Font f) const noexcept;
};
```

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L465).

## Members {#members}

### `Page` {#page-2}

```cpp
explicit Page(PageSize size, Margins margins = {});
```

Parameters: `size` (`PageSize`), `margins` (`Margins`).

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L468).

### `width` {#width}

```cpp
float width() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L471).

### `height` {#height}

```cpp
float height() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L472).

### `content_width` {#content-width}

```cpp
float content_width() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L474).

### `content_height` {#content-height}

```cpp
float content_height() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L478).

### `x_left` {#x-left}

```cpp
float x_left() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L482).

### `x_right` {#x-right}

```cpp
float x_right() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L483).

### `y_top` {#y-top}

```cpp
float y_top() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L484).

### `y_bottom` {#y-bottom}

```cpp
float y_bottom() const noexcept;
```

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L485).

### `text` {#text}

```cpp
Page &text(float x, float y, std::string_view str,
               Font font = Font::Helvetica, float size = 12.f,
               Color color = Color::black());
```

Draw a single line of text at (x, y): y is baseline from bottom

Parameters: `x` (`float`), `y` (`float`), `str` (`std::string_view`), `font` (`Font`), `size` (`float`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L488).

### `text_aligned` {#text-aligned}

```cpp
Page &text_aligned(float x, float y, float width, std::string_view str,
                       Font font, float size, Color color, Align align);
```

Draw text with alignment within a given width

Parameters: `x` (`float`), `y` (`float`), `width` (`float`), `str` (`std::string_view`), `font` (`Font`), `size` (`float`), `color` (`Color`), `align` (`Align`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L504).

### `paragraph` {#paragraph}

```cpp
float paragraph(float x, float y, float max_width, std::string_view str,
                    Font font = Font::Helvetica, float size = 12.f,
                    Color color = Color::black(), Align align = Align::Left,
                    float line_spacing = 1.4f);
```

Draw a paragraph with automatic word-wrap and alignment Returns the Y position after the last line

Parameters: `x` (`float`), `y` (`float`), `max_width` (`float`), `str` (`std::string_view`), `font` (`Font`), `size` (`float`), `color` (`Color`), `align` (`Align`), `line_spacing` (`float`).

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L526).

### `heading` {#heading}

```cpp
float heading(float x, float y, std::string_view str,
                  int level = 1, Color color = Color::black());
```

Heading shortcut (bold, larger font)

Parameters: `x` (`float`), `y` (`float`), `str` (`std::string_view`), `level` (`int`), `color` (`Color`).

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L584).

### `line` {#line}

```cpp
Page &line(float x1, float y1, float x2, float y2,
               float width = 1.f, Color color = Color::black(),
               LineStyle style = LineStyle::Solid);
```

Draw a straight line

Parameters: `x1` (`float`), `y1` (`float`), `x2` (`float`), `y2` (`float`), `width` (`float`), `color` (`Color`), `style` (`LineStyle`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L595).

### `rect` {#rect}

```cpp
Page &rect(float x, float y, float w, float h,
               float line_width = 1.f, Color color = Color::black());
```

Draw a rectangle (stroke only)

Parameters: `x` (`float`), `y` (`float`), `w` (`float`), `h` (`float`), `line_width` (`float`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L609).

### `fill_rect` {#fill-rect}

```cpp
Page &fill_rect(float x, float y, float w, float h, Color fill_color);
```

Draw a filled rectangle

Parameters: `x` (`float`), `y` (`float`), `w` (`float`), `h` (`float`), `fill_color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L621).

### `fill_stroke_rect` {#fill-stroke-rect}

```cpp
Page &fill_stroke_rect(float x, float y, float w, float h,
                           Color fill_color, Color stroke_color,
                           float line_width = 1.f);
```

Draw a filled + stroked rectangle

Parameters: `x` (`float`), `y` (`float`), `w` (`float`), `h` (`float`), `fill_color` (`Color`), `stroke_color` (`Color`), `line_width` (`float`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L631).

### `circle` {#circle}

```cpp
Page &circle(float cx, float cy, float r,
                 float line_width = 1.f, Color color = Color::black(),
                 bool filled = false);
```

Draw a circle (approximated with Bézier curves)

Parameters: `cx` (`float`), `cy` (`float`), `r` (`float`), `line_width` (`float`), `color` (`Color`), `filled` (`bool`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L645).

### `hrule` {#hrule}

```cpp
Page &hrule(float y, float x_start = -1, float x_end = -1,
                float width = 0.5f, Color color = Color::gray());
```

Draw a horizontal rule (full-width line)

Parameters: `y` (`float`), `x_start` (`float`), `x_end` (`float`), `width` (`float`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L673).

### `image` {#image}

```cpp
Page &image(const Image &img, float x, float y, float w, float h);
```

Place a JPEG image at (x, y) with given display width/height in points

Parameters: `img` (`const Image &`), `x` (`float`), `y` (`float`), `w` (`float`), `h` (`float`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L683).

### `image_fit` {#image-fit}

```cpp
Page &image_fit(const Image &img, float x, float y, float max_w, float max_h);
```

Place image maintaining aspect ratio within a bounding box

Parameters: `img` (`const Image &`), `x` (`float`), `y` (`float`), `max_w` (`float`), `max_h` (`float`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L695).

### `draw_table` {#draw-table}

```cpp
float draw_table(float x, float y,
                     const std::vector<float> &col_widths,
                     const std::vector<TableRow> &rows,
                     const TableStyle &style = {});
```

Draw a table. columns = list of column widths in points. Returns Y position below the table.

Parameters: `x` (`float`), `y` (`float`), `col_widths` (`const std::vector<float> &`), `rows` (`const std::vector<TableRow> &`), `style` (`const TableStyle &`).

Returns `float`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L709).

### `page_number` {#page-number}

```cpp
Page &page_number(int num, int total = -1,
                      float y = -1,
                      Font font = Font::Helvetica, float size = 9.f,
                      Color color = Color::gray());
```

Parameters: `num` (`int`), `total` (`int`), `y` (`float`), `font` (`Font`), `size` (`float`), `color` (`Color`).

Returns `Page &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L780).

### `stream` {#stream}

```cpp
const std::string &stream() const noexcept;
```

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L794).

### `fonts` {#fonts}

```cpp
const std::vector<Font> &fonts() const noexcept;
```

Returns `const std::vector<Font> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L795).

### `images` {#images}

```cpp
const std::vector<const Image *> &images() const noexcept;
```

Returns `const std::vector<const Image *> &`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L796).

### `image_count` {#image-count}

```cpp
int image_count() const noexcept;
```

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L797).

### `font_index` {#font-index}

```cpp
int font_index(Font f) const noexcept;
```

Parameters: `f` (`Font`).

Returns `int`.

[Published-source declaration](https://github.com/rixcpp/pdf/blob/8b90e68e600043e31fc71b5257dca37b5e02a635/include/rix/pdf/pdf.hpp#L798).

[PDF guides](/libraries/pdf/docs/) · [PDF reference](/libraries/pdf/reference/)
