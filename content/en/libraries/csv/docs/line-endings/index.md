---
title: CSV: Line endings
description: Handle LF, CRLF, bare CR and embedded line endings.
route: /libraries/csv/docs/line-endings/
---
# Line endings {#line-endings}

The parser recognizes LF, CRLF and bare CR as record separators outside quoted fields. Inside quotes, CR and LF are retained in field data. A final record does not need a trailing line ending. These input forms are recognized by the state machine; they do not imply full conformance with every CSV dialect.

The default writer appends LF after every table row, including the last. `write_row` appends no line ending. Set [`WriteOptions::line_ending`](/libraries/csv/reference/types/writeoptions/#line-ending) to `"\r\n"` for CRLF output.

```cpp
rix::csv::WriteOptions options;
options.line_ending = "\r\n";
auto bytes = rix::csv::write({{"a", "b"}}, options);
// bytes contains the characters a,b followed by CRLF.
```

For byte-exact interoperability, test the receiving application with the chosen separator, quoting and line-ending policy. [Writing](/libraries/csv/docs/writing/) describes final-row behavior.
