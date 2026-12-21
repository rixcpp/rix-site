---
title: CSV: Files and standard streams
description: Use CSV with std::istream, std::ostream and filesystem paths.
route: /libraries/csv/docs/files-and-streams/
---
# Files and standard streams {#files-and-standard-streams}

`parse(std::istream&)` consumes input from its current position to EOF. `write_to(std::ostream&, table)` emits rows incrementally, though the table is already in memory. `load(path)` and `save(path, table)` use binary-mode standard file streams. Path overloads accept `const char*` or `std::string`.

```cpp
std::ifstream input("data.csv", std::ios::binary);
if (!input)
{
    // Handle the open failure.
}
auto table = rix::csv::parse(input);
```

File open and non-EOF stream errors use `std::ios_base::failure`. Malformed input uses `ParseError`. Application callbacks and allocations may throw other exceptions. `save` creates or truncates the destination, does not promise atomic replacement and can leave partial output on failure. Check permissions and choose paths in application code.

These are standard C++ stream interfaces. Obtaining the header through the Vix Registry does not make Vix Files a runtime dependency.
