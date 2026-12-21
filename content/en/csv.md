---
title: CSV library
description: Parse and write CSV data in C++20 with configurable formats, streams and callback-based parsing.
route: /libraries/csv/
---
# CSV

`rixcpp/csv` is a header-only C++20 library for parsing and writing CSV data. It can read strings, streams and files, write rows or tables, and process committed rows with a callback. It is independent of Rix Framework.

[CSV documentation](/libraries/csv/docs/) · [API reference](/libraries/csv/reference/) · [Source](https://github.com/rixcpp/csv) · [Registry package](https://registry.vixcpp.com/rixcpp/csv)

## Parse a table

Install the published package:

```terminal
$ vix new csv-example
$ cd csv-example
$ vix add rixcpp/csv
```

Replace `src/main.cpp` with:

```cpp
#include <rix/csv.hpp>
#include <iostream>
#include <string>

int main()
{
    const std::string input = "name,language\nAda,C++\n";
    const auto table = rix::csv::parse(input);
    if (table.size() != 2 || table[1].size() != 2)
    {
        std::cerr << "Unexpected CSV input\n";
        return 1;
    }
    std::cout << table[1][0] << " uses " << table[1][1] << '\n';
    return 0;
}
```

```terminal
$ vix run csv-example
Ada uses C++
```

## Working with CSV

`Row` owns a vector of strings; `Table` owns a vector of rows. Parsing options control separators, quoting, whitespace handling, comments and size limits. The writer can use a chosen line ending. Stream interfaces and `StreamingParser` support input that arrives in chunks. Named-column and transformation helpers build on the table model.

The library treats input as bytes; it does not validate text encoding. Normal malformed-input errors use `ParseError`, while file operations can throw stream errors. Default parsing accumulates the complete table unless the callback parser is used. No blanket CSV specification conformance is claimed.

The Registry package is labeled **0.1.0** and exports `csv`. Its installed header currently reports `2.0.0` through `version()`. The package and header version labels disagree, so use the package version and lockfile to identify an installation. The library is MIT licensed and requires C++20.
