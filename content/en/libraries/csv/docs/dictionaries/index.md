---
title: CSV: Dictionary interfaces
description: Read and write named CSV fields with DictReader and DictWriter.
route: /libraries/csv/docs/dictionaries/
---
# Dictionary interfaces {#dictionary-interfaces}

[`DictReader`](/libraries/csv/reference/types/dictreader/) treats the first row as field names and iterates data rows as `RowView` values. Constructing from `const Table&` borrows the table; constructing from `Table&&` owns the moved table. Borrowed views produced during iteration still have the lifetime restrictions of the reader's table.

[`DictWriter`](/libraries/csv/reference/types/dictwriter/) uses an ordered list of field names. `writerow` accepts its `Dict` sequence of name/value pairs. `writerows` adds multiple records. The writer exposes its internal string through `str()`, can transfer it with `release()`, and can `flush_to` an output stream.

Missing dictionary keys produce empty fields; extra keys are ignored. Duplicate field names are not normalized. Check these conditions for your schema. In this version, do not copy or move an owning `DictReader` after construction: its implicit copy and move operations do not rebind its internal pointer to the new object's table. Keep the reader at a stable location.

`DictWriter::flush_to` writes its buffer and then clears it. If an output stream records failure without throwing, the buffer is still cleared; check stream state and retain data separately if retry is required. These interfaces do not provide typed records or automatic schema validation. See [data model](/libraries/csv/docs/data-model/) and [error handling](/libraries/csv/docs/error-handling/).
