---
title: CSV: Quoting and delimiters
description: Understand byte separators, quote escaping and empty fields.
route: /libraries/csv/docs/quoting-and-delimiters/
---
# Quoting and delimiters {#quoting-and-delimiters}

Parser and writer separators and quote characters are single `char` values. Quoted fields may contain separators and line endings. Two adjacent quote bytes inside a quoted field decode as one quote byte. After a closing quote, the parser expects a separator or record ending; other bytes cause `ParseError`.

```cpp
rix::csv::Options options;
options.separator = ';';
auto table = rix::csv::parse("a;"b;c";d\n", options);
// First row has three fields: "a", "b;c", "d".
```

A pair of consecutive separators creates an empty field. A final separator creates a final empty field. A quoted empty field also produces an empty string; the resulting data model does not preserve whether a field was originally quoted. If an application needs to distinguish those spellings, it must retain the original bytes separately.

Do not assume one dialect works for every producer. Validate configuration and exchange representative samples with other systems. See [encoding](/libraries/csv/docs/encoding/) for the byte-oriented boundary.
