---
title: CSV: Parser and writer configuration
description: Choose CSV separators, quote bytes, limits and callbacks.
route: /libraries/csv/docs/configuration/
---
# Parser and writer configuration {#parser-and-writer-configuration}

[`Options`](/libraries/csv/reference/types/options/) controls parsing. [`WriteOptions`](/libraries/csv/reference/types/writeoptions/) controls serialization.

| Parser field | Default and effect |
| --- | --- |
| `separator` | `','`. One byte separating fields. |
| `quote_char` | `'"'`. One byte enclosing quoted fields. |
| `trim_whitespace` | `false`. Remove ASCII space and tab at the edges of unquoted fields. |
| `skip_empty_lines` | `false`. Drop rows whose fields remain empty after transformation. |
| `skip_comments` / `comment_char` | `false` / `'#'`. Drop comment rows when enabled. |
| `max_field_size` | `0`. Maximum bytes in one parsed field after optional trimming but before `field_transformer`; zero disables this limit. |
| `max_fields_per_row` | `0`. Maximum number of fields in one row; zero disables this limit. |
| `field_transformer` | Empty. Mutates a committed field after parsing and trimming. |
| `row_filter` | Empty. Returns false to drop a committed row. |

```cpp
rix::csv::Options options;
options.separator = ';';
options.max_field_size = 4096;
options.max_fields_per_row = 16;
auto table = rix::csv::parse(input, options);
```

Processing order matters. The parser trims unquoted fields, checks the field-size limit, then calls `field_transformer`. It subsequently tests comment and empty-row options, checks row width, then calls `row_filter`. A transformer can therefore make a previously empty line nonempty or enlarge a field beyond the checked limit. Keep transformer output within application limits.

The limits do not cover total table bytes, total rows or process memory. Callback code can allocate or throw. The writer options choose separator, quote byte, line ending, unconditional quoting and trimming before output. Choose settings that match the format you actually exchange; the library does not identify a universal CSV dialect.
