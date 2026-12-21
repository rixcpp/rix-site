---
title: CSV: Memory and security
description: Control CSV resource use and handle untrusted data and exports.
route: /libraries/csv/docs/memory-and-security/
---
# Memory and security {#memory-and-security}

`parse(string)` and `parse(istream)` build a complete `Table`. The latter reads in chunks but still retains every committed row. `write(table)` builds a complete output string. `write_to` and `save` emit one row at a time but take an existing table. `StreamingParser` avoids table accumulation, while its current field and row buffers still grow unless configured limits apply.

By default, `max_field_size` and `max_fields_per_row` are zero, meaning no library-imposed limit. The field-size check occurs before `field_transformer`, so a transformer can enlarge a field after that check. There is no total byte, row-count or process-memory limit. Choose application limits for untrusted input and control how much callback code retains.

CSV syntax validity does not make cell content safe for a spreadsheet. Some spreadsheet programs interpret cells beginning with formula characters as formulas; ordinary CSV quoting does not necessarily prevent this. Apply an export policy appropriate to the receiving spreadsheet and preserve data semantics deliberately.

Restrict input and output paths, handle partial file output and stream failures, and validate encoding where it matters. The library does not provide authentication, filesystem sandboxing or a security certification.
