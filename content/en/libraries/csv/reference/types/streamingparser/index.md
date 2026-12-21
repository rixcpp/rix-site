---
title: rix::csv::StreamingParser
description: Declarations and use of rix::csv::StreamingParser in CSV 0.1.0.
route: /libraries/csv/reference/types/streamingparser/
---
# rix::csv::StreamingParser {#api-rix-csv-streamingparser}

Invokes a callback when a row commits. It retains the current field and row, not a complete table.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#streamingparser}

```cpp
class StreamingParser
{
public:
    using Callback = std::function<void(const Row &)>;

    explicit StreamingParser(Callback callback, Options opt = {});

    void push(char c);

    void push(const char *data, std::size_t n);

    void finish();

    void parse(std::string_view text);

    void parse(std::istream &input);

    void reset();
};
```

Callback-based CSV parser that never builds a Table in memory.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1301).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
rix::csv::StreamingParser parser([](const rix::csv::Row &row)
{
    // Process row before this callback returns.
});
parser.parse(input);
```

## Members {#members}

### `Callback` {#callback}

```cpp
using Callback = std::function<void(const Row &)>;
```

The row callback type.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1305).

### `StreamingParser` {#streamingparser-2}

```cpp
explicit StreamingParser(Callback callback, Options opt = {});
```

Parameters: `callback` (`Callback`), `opt` (`Options`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1313).

### `push` {#push}

```cpp
void push(char c);
```

Push a single byte.

Parameters: `c` (`char`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1321).

### `push` {#push-2}

```cpp
void push(const char *data, std::size_t n);
```

Push n bytes from data.

Parameters: `data` (`const char *`), `n` (`std::size_t`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1324).

### `finish` {#finish}

```cpp
void finish();
```

Signal end-of-input.

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1331).

### `parse` {#parse}

```cpp
void parse(std::string_view text);
```

Parse a complete std::string_view.

Parameters: `text` (`std::string_view`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1334).

### `parse` {#parse-2}

```cpp
void parse(std::istream &input);
```

Parse from an open std::istream.

Parameters: `input` (`std::istream &`).

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1341).

### `reset` {#reset}

```cpp
void reset();
```

Reset the parser so it can be reused for a new document.

Returns `void`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1348).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
