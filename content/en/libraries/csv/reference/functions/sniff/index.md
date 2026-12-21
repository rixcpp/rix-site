---
title: rix::csv::sniff
description: Declarations and use of rix::csv::sniff in CSV 0.1.0.
route: /libraries/csv/reference/functions/sniff/
---
# rix::csv::sniff {#api-rix-csv-sniff}

Guesses delimiter, quote byte and line ending from a sample. The result is heuristic.

Declared in `<rix/csv.hpp>`. Available in `rixcpp/csv@0.1.0`.

## Example {#example}

This fragment assumes the library header and the named surrounding values are in scope.

```cpp
auto guess = rix::csv::sniff(sample);
options.separator = guess.separator;
```

## Declarations {#declarations}

### `sniff` {#sniff}

```cpp
inline Dialect sniff(std::string_view sample);
```

Heuristically infer the CSV dialect from a representative text sample.

Parameters: `sample` (`std::string_view`).

Returns `Dialect`.

[Published-source declaration](https://github.com/rixcpp/csv/blob/254ffe3a102b99fd6edb49baab01f982147a16ad/include/rix/csv.hpp#L1723).

[CSV guides](/libraries/csv/docs/) · [CSV reference](/libraries/csv/reference/)
