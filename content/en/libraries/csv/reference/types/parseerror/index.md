---
title: rix::csv::ParseError
description: Declarations and use of rix::csv::ParseError in CSV 0.1.0.
route: /libraries/csv/reference/types/parseerror/
---
# rix::csv::ParseError {#api-rix-csv-parseerror}

Malformed-input exception derived from std::invalid_argument. Positions are one-based; zero means unknown.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

The declarations below are a public-interface synopsis; private representation and function bodies are omitted. No general concurrent mutation contract is published.

## Public interface {#parseerror}

```cpp
class ParseError
{
public:
    explicit ParseError(std::string msg,
                            std::size_t line = 0,
                            std::size_t col = 0);

    const std::string &message() const noexcept;

    std::size_t line() const noexcept;

    std::size_t col() const noexcept;
};
```

Exception thrown for any malformed CSV input.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L56).

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
try
{
    auto table = rix::csv::parse(input);
}
catch (const rix::csv::ParseError &error)
{
    std::cerr << error.line() << ":" << error.col() << ": " << error.message() << '\n';
}
```

## Members {#members}

### `ParseError` {#parseerror-2}

```cpp
class ParseError : public std::invalid_argument
{
public:
    explicit ParseError(std::string msg,
                            std::size_t line = 0,
                            std::size_t col = 0);

    const std::string &message() const noexcept;

    std::size_t line() const noexcept;

    std::size_t col() const noexcept;
};
```

Exception thrown for any malformed CSV input.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L90).

### `ParseError` {#parseerror-3}

```cpp
explicit ParseError(std::string msg,
                        std::size_t line = 0,
                        std::size_t col = 0);
```

Parameters: `msg` (`std::string`), `line` (`std::size_t`), `col` (`std::size_t`).

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L98).

### `message` {#message}

```cpp
const std::string &message() const noexcept;
```

Raw message without position prefix.

Returns `const std::string &`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L106).

### `line` {#line}

```cpp
std::size_t line() const noexcept;
```

1-based line number (0 = unknown).

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L108).

### `col` {#col}

```cpp
std::size_t col() const noexcept;
```

1-based column (0 = unknown).

Returns `std::size_t`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L110).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
