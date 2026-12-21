"""Maintain the authored English CSV guides."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1] / "content/en/libraries/csv/docs"
pages = {
"installation": ("Install CSV", "Install the independent header-only CSV 0.1.0 package in a C++20 project.", """
# Install CSV

`rixcpp/csv` is a header-only C++20 library distributed through the [Vix Registry](https://registry.vixcpp.com/rixcpp/csv). It exports target `csv` and is MIT licensed. Package acquisition uses Vix; the header itself does not depend on Vix Standard, Rix Framework, PDF, Network, HTTP or TLS.

```terminal
$ vix new csv-example
$ cd csv-example
$ vix add rixcpp/csv --version exact=0.1.0
$ vix build
```

Include `<rix/csv.hpp>`. A C++20 compiler and standard library are required. This documentation covers Linux x86-64 with Clang 17; other compilers and platforms require separate validation. Keep `vix.lock` in applications that need a reproducible package resolution. See the [Vix project documentation](https://www.vixcpp.com/docs/) for manifest details.

The Registry package is version **0.1.0**, while its installed header's `version()` and macros report **2.0.0**. These labels disagree. Use the package version and lockfile to identify the acquired artifact; do not use the header string as the package identity. See [compatibility](/libraries/csv/docs/guarantees-and-limitations/).
"""),
"getting-started": ("First CSV program", "Parse and write a small CSV table with the published header.", """
# First CSV program

Create a project and [install CSV](/libraries/csv/docs/installation/). Replace `src/main.cpp` with:

```cpp
#include <rix/csv.hpp>
#include <iostream>
#include <string>

int main()
{
    const std::string input = "name,language\\nAda,C++\\n";
    try
    {
        const auto table = rix::csv::parse(input);
        if (table.size() != 2 || table[1].size() != 2)
        {
            std::cerr << "Unexpected input shape\\n";
            return 1;
        }
        std::cout << table[1][0] << " uses " << table[1][1] << '\\n';
        std::cout << rix::csv::write_row(table[1]) << '\\n';
    }
    catch (const rix::csv::ParseError &error)
    {
        std::cerr << error.what() << '\\n';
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
"""),
"data-model": ("Rows and tables", "Understand CSV fields, row widths, ownership and copies.", """
# Rows and tables

`Row` is `std::vector<std::string>`. `Table` is `std::vector<Row>`. A parsed field owns its bytes in a string; a table owns its rows. Ordinary C++ copying and moving rules apply. There is no separate field object, schema or inferred numeric type.

Empty fields are represented by empty strings. An empty input string produces an empty table; an empty logical line can produce a row with one empty field unless `skip_empty_lines` is enabled. Parsing does not require uniform row widths. A two-field header and a short data row are both representable.

```cpp
rix::csv::Table table = {
    {"name", "score"},
    {"Ada", "9"},
    {"Lin"}
};
```

Check field counts before indexed access. [Named-column helpers](/libraries/csv/docs/named-columns/) may fill missing fields with empty strings or throw for a missing header, depending on the operation. [RowView](/libraries/csv/docs/row-views/) borrows data instead of copying it.
"""),
"parsing": ("Parsing", "Parse strings and streams with the CSV state machine.", """
# Parsing

`parse(const std::string&, const Options&)` reads a string and returns an owning table. `parse(std::istream&, const Options&)` reads from the stream's current position to EOF in chunks, then returns an owning table. The stream overload still accumulates the complete table in memory.

The parser recognizes separators, quoted fields, doubled quote bytes, LF, CRLF and bare CR record endings. A line ending inside a quoted field remains field data. A final newline is optional. Consecutive separators and a trailing separator create empty fields. Quoted empty text also becomes an empty string.

```cpp
auto table = rix::csv::parse("name,value\\n\"A,B\",\"x\"\"y\"\\n");
// Second row: {"A,B", "x\"y"}
```

Unclosed quoted fields and unexpected characters after a closing quote throw [`ParseError`](/libraries/csv/reference/types/parseerror/) with a position. Bad input does not return a partial table. Apply [parser limits](/libraries/csv/docs/configuration/) before accepting large or untrusted input. For callbacks instead of a complete table, use [StreamingParser](/libraries/csv/docs/streaming/).
"""),
"configuration": ("Parser and writer configuration", "Choose CSV separators, quote bytes, limits and callbacks.", """
# Parser and writer configuration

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
"""),
"writing": ("Writing", "Serialize rows and tables to strings, streams and files.", """
# Writing

`write_row(row, options)` returns a single serialized row **without** a line ending. `write(table, options)` returns a complete string and appends `line_ending` after each row, including the last. An empty table returns an empty string. `write_to(output, table, options)` writes one serialized row at a time to an output stream.

```cpp
rix::csv::Row row = {"Ada", "C++", "a,b"};
auto line = rix::csv::write_row(row);
// line contains: Ada,C++,"a,b"
```

Fields containing the separator, quote byte, CR or LF are quoted. Quote bytes inside a quoted field are doubled. Set `always_quote` to quote every field. Set `trim_before_write` if removing ASCII edge spaces is intentional. The default line ending is LF; choose CRLF explicitly if the receiving system requires it.

`write_to` avoids a complete output string but still takes a fully materialized table and constructs each row string. `save` opens a file and uses `write_to`. Neither operation provides atomic file replacement. See [files and streams](/libraries/csv/docs/files-and-streams/).
"""),
"quoting-and-delimiters": ("Quoting and delimiters", "Understand byte separators, quote escaping and empty fields.", """
# Quoting and delimiters

Parser and writer separators and quote characters are single `char` values. Quoted fields may contain separators and line endings. Two adjacent quote bytes inside a quoted field decode as one quote byte. After a closing quote, the parser expects a separator or record ending; other bytes cause `ParseError`.

```cpp
rix::csv::Options options;
options.separator = ';';
auto table = rix::csv::parse("a;\"b;c\";d\\n", options);
// First row has three fields: "a", "b;c", "d".
```

A pair of consecutive separators creates an empty field. A final separator creates a final empty field. A quoted empty field also produces an empty string; the resulting data model does not preserve whether a field was originally quoted. If an application needs to distinguish those spellings, it must retain the original bytes separately.

Do not assume one dialect works for every producer. Validate configuration and exchange representative samples with other systems. See [encoding](/libraries/csv/docs/encoding/) for the byte-oriented boundary.
"""),
"line-endings": ("Line endings", "Handle LF, CRLF, bare CR and embedded line endings.", """
# Line endings

The parser recognizes LF, CRLF and bare CR as record separators outside quoted fields. Inside quotes, CR and LF are retained in field data. A final record does not need a trailing line ending. These input forms are recognized by the state machine; they do not imply full conformance with every CSV dialect.

The default writer appends LF after every table row, including the last. `write_row` appends no line ending. Set [`WriteOptions::line_ending`](/libraries/csv/reference/types/writeoptions/#line-ending) to `"\\r\\n"` for CRLF output.

```cpp
rix::csv::WriteOptions options;
options.line_ending = "\\r\\n";
auto bytes = rix::csv::write({{"a", "b"}}, options);
// bytes contains the characters a,b followed by CRLF.
```

For byte-exact interoperability, test the receiving application with the chosen separator, quoting and line-ending policy. [Writing](/libraries/csv/docs/writing/) describes final-row behavior.
"""),
"files-and-streams": ("Files and standard streams", "Use CSV with std::istream, std::ostream and filesystem paths.", """
# Files and standard streams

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
"""),
"streaming": ("Incremental parsing", "Process CSV rows with a callback without retaining a complete table.", """
# Incremental parsing

[`StreamingParser`](/libraries/csv/reference/types/streamingparser/) accepts one byte, a byte span, a string view or an input stream and invokes a callback when each row commits. `finish()` signals end-of-input for manually pushed chunks. `parse(text)` and `parse(stream)` feed input and then finish. `reset()` starts a new document.

```cpp
std::size_t count = 0;
rix::csv::StreamingParser parser([&](const rix::csv::Row &row)
{
    ++count;
    // Copy any fields that must survive this callback.
});
parser.parse(input);
```

The callback receives a const reference to the current row. Do not retain that reference or views into its strings after the callback returns. The parser preserves configured transforms and row filters before invoking the callback. Callback exceptions propagate to the caller.

This mode avoids retaining a complete result table, but the current field and row still grow with input unless `max_field_size` and `max_fields_per_row` are set. There is no total-input or total-row-count cap. See [memory and security](/libraries/csv/docs/memory-and-security/).
"""),
"named-columns": ("Named columns", "Find and select CSV columns using a header row.", """
# Named columns

Named-column operations treat the first table row as a header. `column_index(header, name)` returns a zero-based index in `std::optional`; it returns empty if the name is absent. It chooses the first matching name when duplicates exist.

`column(table, name)` copies one field per data row. A short row contributes an empty string. A missing header name throws `std::out_of_range`. `select_columns(table, names)` copies selected columns in the requested order and allows duplicate selections; missing fields in short rows become empty strings.

```cpp
rix::csv::Table table = {{"name", "city"}, {"Ada", "London"}};
auto cities = rix::csv::column(table, "city");
```

These functions do not validate a schema, normalize header names or enforce unique headers. Validate the header if duplicate or missing names matter. See [row views](/libraries/csv/docs/row-views/) for borrowed access.
"""),
"row-views": ("Row views", "Use borrowed named access without copying CSV fields.", """
# Row views

[`RowView`](/libraries/csv/reference/types/rowview/) pairs references to a header row and data row. `rows(table)` provides a forward range over data rows, omitting the first header row. `contains(name)` checks the header; `at(name)` performs checked access; `operator[]` provides the header-based access defined by the type.

```cpp
for (auto row : rix::csv::rows(table))
{
    if (row.contains("name"))
    {
        std::cout << row["name"] << '\\n';
    }
}
```

A view does not own the table or strings. Keep the table alive while using the range or view. Inserting rows or modifying header/data strings may invalidate references or string views. If values must outlive the table, copy them into owned strings. Check short rows before assuming that every header has data.
"""),
"dictionaries": ("Dictionary interfaces", "Read and write named CSV fields with DictReader and DictWriter.", """
# Dictionary interfaces

[`DictReader`](/libraries/csv/reference/types/dictreader/) treats the first row as field names and iterates data rows as `RowView` values. Constructing from `const Table&` borrows the table; constructing from `Table&&` owns the moved table. Borrowed views produced during iteration still have the lifetime restrictions of the reader's table.

[`DictWriter`](/libraries/csv/reference/types/dictwriter/) uses an ordered list of field names. `writerow` accepts its `Dict` sequence of name/value pairs. `writerows` adds multiple records. The writer exposes its internal string through `str()`, can transfer it with `release()`, and can `flush_to` an output stream.

Missing dictionary keys produce empty fields; extra keys are ignored. Duplicate field names are not normalized. Check these conditions for your schema. In this version, do not copy or move an owning `DictReader` after construction: its implicit copy and move operations do not rebind its internal pointer to the new object's table. Keep the reader at a stable location.

`DictWriter::flush_to` writes its buffer and then clears it. If an output stream records failure without throwing, the buffer is still cleared; check stream state and retain data separately if retry is required. These interfaces do not provide typed records or automatic schema validation. See [data model](/libraries/csv/docs/data-model/) and [error handling](/libraries/csv/docs/error-handling/).
"""),
"transformations": ("Table transformations", "Select, filter, transform, transpose and concatenate CSV tables.", """
# Table transformations

`select_columns` copies chosen named columns. `filter_rows` returns a new table that preserves the first row as a header and retains data rows accepted by the predicate. `transform_fields` takes a table by value, transforms every field including the header, then returns the table. Passing an lvalue copies; passing a movable table can avoid that initial copy.

`transpose` swaps rows and columns and pads missing cells with empty strings. `vstack` appends all rows from another table, including its header. `vstack_skip_header` omits the second table's first row. `tables_equal` compares the owning table values.

```cpp
auto selected = rix::csv::select_columns(table, {"name", "city"});
auto transposed = rix::csv::transpose(selected);
```

These operations do not infer numeric types or validate that two tables share a schema. Copying can be substantial for large tables. Predicates and transformers are application callables and may throw. See [memory and security](/libraries/csv/docs/memory-and-security/).
"""),
"dialect-detection": ("Dialect detection", "Use sniff() as a heuristic starting point for CSV parsing.", """
# Dialect detection

`sniff(sample)` inspects a sample and returns a [`Dialect`](/libraries/csv/reference/types/dialect/) guess containing separator, quote character, possible header presence and line ending. `describe(table)` gives a human-readable table summary.

The detector is heuristic. A small or unusual sample can be ambiguous, and the detected settings may not describe the rest of a file. Review the result against your expected format before using it to configure parsing. It does not validate encoding or guarantee CSV specification conformance.

For a controlled data exchange, prefer an explicit [`Options`](/libraries/csv/reference/types/options/) configuration. See [quoting and delimiters](/libraries/csv/docs/quoting-and-delimiters/).
"""),
"error-handling": ("CSV errors", "Handle malformed input, stream failures and callback exceptions.", """
# CSV errors

Malformed input and configured field or width limit violations throw [`ParseError`](/libraries/csv/reference/types/parseerror/), which derives from `std::invalid_argument`. `line()` and `col()` are one-based for known positions; zero means unknown. `message()` returns the raw message, while `what()` includes its CSV prefix and available position.

```cpp
try
{
    auto table = rix::csv::parse(input);
}
catch (const rix::csv::ParseError &error)
{
    std::cerr << error.line() << ':' << error.col()
              << ": " << error.message() << '\\n';
}
```

File open, read and write failures can throw `std::ios_base::failure`. Named-column operations may throw `std::out_of_range`. User callbacks propagate their own exceptions. Standard allocation exceptions remain possible. The library does not use `vix::Result` or Vix error identities.

For untrusted input, set size limits, catch errors at an application boundary and avoid presenting raw filesystem paths or sensitive data in user-facing diagnostics.
"""),
"encoding": ("Encoding and bytes", "Understand byte-oriented CSV parsing and application encoding responsibilities.", """
# Encoding and bytes

The parser works on `char` bytes. Separator and quote settings select single bytes. It does not decode Unicode code points, validate UTF-8, transcode text or strip a byte-order mark automatically. UTF-8 bytes in ordinary fields may pass through, but that is byte preservation rather than full Unicode support.

An initial UTF-8 BOM can become part of the first field name. Embedded NUL is representable in `std::string` input but may not be accepted or displayed consistently by downstream tools. Prepare input encoding before parsing and choose an output encoding expected by the recipient.

The writer serializes bytes from fields and quotes CSV syntax bytes. It does not make arbitrary byte sequences safe for all spreadsheet programs. See [security and resource use](/libraries/csv/docs/memory-and-security/).
"""),
"memory-and-security": ("Memory and security", "Control CSV resource use and handle untrusted data and exports.", """
# Memory and security

`parse(string)` and `parse(istream)` build a complete `Table`. The latter reads in chunks but still retains every committed row. `write(table)` builds a complete output string. `write_to` and `save` emit one row at a time but take an existing table. `StreamingParser` avoids table accumulation, while its current field and row buffers still grow unless configured limits apply.

By default, `max_field_size` and `max_fields_per_row` are zero, meaning no library-imposed limit. The field-size check occurs before `field_transformer`, so a transformer can enlarge a field after that check. There is no total byte, row-count or process-memory limit. Choose application limits for untrusted input and control how much callback code retains.

CSV syntax validity does not make cell content safe for a spreadsheet. Some spreadsheet programs interpret cells beginning with formula characters as formulas; ordinary CSV quoting does not necessarily prevent this. Apply an export policy appropriate to the receiving spreadsheet and preserve data semantics deliberately.

Restrict input and output paths, handle partial file output and stream failures, and validate encoding where it matters. The library does not provide authentication, filesystem sandboxing or a security certification.
"""),
"guarantees-and-limitations": ("CSV compatibility and limitations", "Version-scoped capabilities and boundaries of CSV 0.1.0.", """
# CSV compatibility and limitations

The published Registry package is `rixcpp/csv` 0.1.0, exports `csv`, requires C++20 and is MIT licensed. It is header-only and independent of Rix Framework and Vix Standard. The installed header reports `2.0.0` through its version macros and `version()`, while the Registry package is labeled 0.1.0. Use the package version and lockfile as acquisition identifiers. This discrepancy requires a future library release decision; this documentation does not alter the package.

The current version parses and writes byte-oriented CSV with configurable separator and quote bytes, LF/CRLF/CR input handling, standard streams, files, callback parsing, named access and table transformations. It does not validate encoding, enforce rectangular tables, infer field types or guarantee dialect detection for arbitrary input.

No formal source or binary compatibility promise for future releases has been established. Header-only distribution does not qualify all compilers or platforms. This documentation covers Linux x86-64 with Clang 17. Test representative files and compiler combinations before deploying on another environment.

Default parser size limits are unbounded. Complete-table parsing and string writing require memory proportional to retained data and output. The owning `DictReader` must not be copied or moved in this version; `DictWriter::flush_to` can clear buffered data when an output stream records a non-throwing failure. CSV quoting is not a spreadsheet formula safety mechanism. See [configuration](/libraries/csv/docs/configuration/) and [memory and security](/libraries/csv/docs/memory-and-security/).
"""),
}

for slug, (title, description, body) in pages.items():
    route = "/libraries/csv/docs/" + slug + "/"
    path = root / slug / "index.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    content=body.strip()
    content=re.sub(r"(?m)^(#+) (.+)$",lambda m:m.group(0)+" {#"+re.sub(r"[^a-z0-9]+","-",m.group(2).lower()).strip("-")+"}",content)
    path.write_text("---\ntitle: CSV: " + title + "\ndescription: " + description + "\nroute: " + route + "\n---\n" + content + "\n")

links = "\n".join("- [" + title + "](/libraries/csv/docs/" + slug + "/)" for slug,(title,_,_) in pages.items())
(root.parent.parent.parent / "csv-docs.md").write_text(
    "---\ntitle: CSV documentation\ndescription: Parse and write CSV with the independent C++20 header-only library.\nroute: /libraries/csv/docs/\n---\n"
    "# CSV documentation {#csv-documentation}\n\n`rixcpp/csv` parses and writes CSV data in C++20. It is independent of Rix Framework. Start with [installation](/libraries/csv/docs/installation/) and the [first program](/libraries/csv/docs/getting-started/).\n\n"
    "## Guides {#guides}\n\n" + links + "\n\n[Complete API reference](/libraries/csv/reference/) · [Package page](https://registry.vixcpp.com/rixcpp/csv)\n")
