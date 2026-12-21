---
title: rix::csv::WriteOptions
description: Declarations and use of rix::csv::WriteOptions in CSV 0.1.0.
route: /libraries/csv/reference/types/writeoptions/
---
# rix::csv::WriteOptions {#api-rix-csv-writeoptions}

Writing options. The default line ending is LF.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#writeoptions}

```cpp
struct WriteOptions
{
public:
    char separator = ',';

    char quote_char = '"';

    std::string line_ending = "\n";

    bool always_quote = false;

    bool trim_before_write = false;
};
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L211).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::WriteOptions options;
options.line_ending = "\r\n";
auto bytes = rix::csv::write(table, options);
```

## Members {#members}

### `separator` {#separator}

```cpp
char separator = ',';
```

Field separator byte.  Default: ','

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L214).

### `quote_char` {#quote-char}

```cpp
char quote_char = '"';
```

Quoting byte.  Default: '"'

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L217).

### `line_ending` {#line-ending}

```cpp
std::string line_ending = "\n";
```

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L221).

### `always_quote` {#always-quote}

```cpp
bool always_quote = false;
```

Quote every field regardless of content.  Default: false

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L224).

### `trim_before_write` {#trim-before-write}

```cpp
bool trim_before_write = false;
```

Trim leading/trailing ASCII space/tab before deciding whether to quote, and write the trimmed value.  Default: false

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L228).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
