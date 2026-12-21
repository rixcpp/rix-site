---
title: CSV: CSV errors
description: Handle malformed input, stream failures and callback exceptions.
route: /libraries/csv/docs/error-handling/
---
# CSV errors {#csv-errors}

Malformed input and configured field or width limit violations throw [`ParseError`](/libraries/csv/reference/types/parseerror/), which derives from `std::invalid_argument`. `line()` and `col()` are one-based for known positions; zero means unknown. `message()` returns the raw message, while `what()` includes its CSV prefix and available position.

```cpp
try
{
    auto table = rix::csv::parse(input);
}
catch (const rix::csv::ParseError &error)
{
    std::cerr << error.line() << ':' << error.col()
              << ": " << error.message() << '\n';
}
```

File open, read and write failures can throw `std::ios_base::failure`. Named-column operations may throw `std::out_of_range`. User callbacks propagate their own exceptions. Standard allocation exceptions remain possible. The library does not use `vix::Result` or Vix error identities.

For untrusted input, set size limits, catch errors at an application boundary and avoid presenting raw filesystem paths or sensitive data in user-facing diagnostics.
