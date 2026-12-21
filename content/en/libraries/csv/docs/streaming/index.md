---
title: CSV: Incremental parsing
description: Process CSV rows with a callback without retaining a complete table.
route: /libraries/csv/docs/streaming/
---
# Incremental parsing {#incremental-parsing}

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
