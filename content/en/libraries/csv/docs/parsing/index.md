---
title: CSV: Parsing
description: Parse strings and streams with the CSV state machine.
route: /libraries/csv/docs/parsing/
---
# Parsing {#parsing}

`parse(const std::string&, const Options&)` reads a string and returns an owning table. `parse(std::istream&, const Options&)` reads from the stream's current position to EOF in chunks, then returns an owning table. The stream overload still accumulates the complete table in memory.

The parser recognizes separators, quoted fields, doubled quote bytes, LF, CRLF and bare CR record endings. A line ending inside a quoted field remains field data. A final newline is optional. Consecutive separators and a trailing separator create empty fields. Quoted empty text also becomes an empty string.

```cpp
auto table = rix::csv::parse("name,value\n"A,B","x""y"\n");
// Second row: {"A,B", "x"y"}
```

Unclosed quoted fields and unexpected characters after a closing quote throw [`ParseError`](/libraries/csv/reference/types/parseerror/) with a position. Bad input does not return a partial table. Apply [parser limits](/libraries/csv/docs/configuration/) before accepting large or untrusted input. For callbacks instead of a complete table, use [StreamingParser](/libraries/csv/docs/streaming/).
