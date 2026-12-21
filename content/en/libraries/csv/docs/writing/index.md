---
title: CSV: Writing
description: Serialize rows and tables to strings, streams and files.
route: /libraries/csv/docs/writing/
---
# Writing {#writing}

`write_row(row, options)` returns a single serialized row **without** a line ending. `write(table, options)` returns a complete string and appends `line_ending` after each row, including the last. An empty table returns an empty string. `write_to(output, table, options)` writes one serialized row at a time to an output stream.

```cpp
rix::csv::Row row = {"Ada", "C++", "a,b"};
auto line = rix::csv::write_row(row);
// line contains: Ada,C++,"a,b"
```

Fields containing the separator, quote byte, CR or LF are quoted. Quote bytes inside a quoted field are doubled. Set `always_quote` to quote every field. Set `trim_before_write` if removing ASCII edge spaces is intentional. The default line ending is LF; choose CRLF explicitly if the receiving system requires it.

`write_to` avoids a complete output string but still takes a fully materialized table and constructs each row string. `save` opens a file and uses `write_to`. Neither operation provides atomic file replacement. See [files and streams](/libraries/csv/docs/files-and-streams/).
