---
title: CSV: First CSV program
description: Parse and write a small CSV table with the published header.
route: /libraries/csv/docs/getting-started/
---
# First CSV program {#first-csv-program}

Create a project and [install CSV](/libraries/csv/docs/installation/). Replace `src/main.cpp` with:

```cpp
#include <rix/csv.hpp>
#include <iostream>
#include <string>

int main()
{
    const std::string input = "name,language\nAda,C++\n";
    try
    {
        const auto table = rix::csv::parse(input);
        if (table.size() != 2 || table[1].size() != 2)
        {
            std::cerr << "Unexpected input shape\n";
            return 1;
        }
        std::cout << table[1][0] << " uses " << table[1][1] << '\n';
        std::cout << rix::csv::write_row(table[1]) << '\n';
    }
    catch (const rix::csv::ParseError &error)
    {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
```

Run `vix run` from the project directory. The program prints:

```terminal
Ada uses C++
Ada,C++
```

`parse` returns a [`Table`](/libraries/csv/reference/types/table/), an owning vector of [`Row`](/libraries/csv/reference/types/row/) values. Rows own strings. `write_row` serializes one row without a final line ending; `write` serializes a table and appends the configured line ending after each row.

This small program handles malformed CSV. File and stream operations may also throw `std::ios_base::failure`. See [error handling](/libraries/csv/docs/error-handling/).
