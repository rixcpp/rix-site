---
title: rix::csv::Dialect
description: Declarations and use of rix::csv::Dialect in CSV 0.1.0.
route: /libraries/csv/reference/types/dialect/
---
# rix::csv::Dialect {#api-rix-csv-dialect}

A heuristic guess returned by sniff(), not a verified format declaration.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#dialect}

```cpp
struct Dialect
{
public:
    char separator = ',';

    char quote_char = '"';

    bool has_header = false;

    std::string line_ending = "\n";
};
```

Result of dialect sniffing: best-guess format parameters.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1693).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto guess = rix::csv::sniff(sample);
options.separator = guess.separator;
```

## Members {#members}

### `separator` {#separator}

```cpp
char separator = ',';
```

< Detected field separator.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1695).

### `quote_char` {#quote-char}

```cpp
char quote_char = '"';
```

< Detected quote character.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1696).

### `has_header` {#has-header}

```cpp
bool has_header = false;
```

< True when the first row looks like a header.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1697).

### `line_ending` {#line-ending}

```cpp
std::string line_ending = "\n";
```

< Detected line ending ("\n" or "\r\n").

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1698).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
