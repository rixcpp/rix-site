---
title: rix::csv::Options
description: Declarations and use of rix::csv::Options in CSV 0.1.0.
route: /libraries/csv/reference/types/options/
---
# rix::csv::Options {#api-rix-csv-options}

Parsing options. Zero size limits mean unlimited at the library level.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#options}

```cpp
struct Options
{
public:
    char separator = ',';

    char quote_char = '"';

    bool trim_whitespace = false;

    bool skip_empty_lines = false;

    bool skip_comments = false;

    char comment_char = '#';

    std::size_t max_field_size = 0;

    std::size_t max_fields_per_row = 0;

    std::function<void(std::string &)> field_transformer;

    std::function<bool(const Row &)> row_filter;
};
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L146).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::Options options;
options.separator = ';';
options.max_field_size = 4096;
auto table = rix::csv::parse(input, options);
```

## Members {#members}

### `separator` {#separator}

```cpp
char separator = ',';
```

Field separator byte.  Default: ','

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L149).

### `quote_char` {#quote-char}

```cpp
char quote_char = '"';
```

Quoting byte.  Default: '"'

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L152).

### `trim_whitespace` {#trim-whitespace}

```cpp
bool trim_whitespace = false;
```

Strip leading/trailing ASCII space and tab from *unquoted* fields. Quoted fields are never trimmed.  Default: false

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L156).

### `skip_empty_lines` {#skip-empty-lines}

```cpp
bool skip_empty_lines = false;
```

Drops a row only if its fields are empty after field_transformer runs. A transformer can make a blank line nonempty.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L160).

### `skip_comments` {#skip-comments}

```cpp
bool skip_comments = false;
```

Comment filtering occurs after field_transformer. A transformer may change whether the row begins with the configured comment byte.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L163).

### `comment_char` {#comment-char}

```cpp
char comment_char = '#';
```

The comment-line marker byte.  Only used when skip_comments is true.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L166).

### `max_field_size` {#max-field-size}

```cpp
std::size_t max_field_size = 0;
```

Maximum parsed field bytes after optional trimming and before field_transformer. Zero disables the limit. A transformer can enlarge the field after this check.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L169).

### `max_fields_per_row` {#max-fields-per-row}

```cpp
std::size_t max_fields_per_row = 0;
```

Maximum fields per row.  0 = unlimited.  Default: 0

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L172).

### `field_transformer` {#field-transformer}

```cpp
std::function<void(std::string &)> field_transformer;
```

Per-field post-processing hook (called after all other transforms).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L186).

### `row_filter` {#row-filter}

```cpp
std::function<bool(const Row &)> row_filter;
```

Row-level filter predicate.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L198).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
