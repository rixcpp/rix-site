---
title: CSV: Dialect detection
description: Use sniff() as a heuristic starting point for CSV parsing.
route: /libraries/csv/docs/dialect-detection/
---
# Dialect detection {#dialect-detection}

`sniff(sample)` inspects a sample and returns a [`Dialect`](/libraries/csv/reference/types/dialect/) guess containing separator, quote character, possible header presence and line ending. `describe(table)` gives a human-readable table summary.

The detector is heuristic. A small or unusual sample can be ambiguous, and the detected settings may not describe the rest of a file. Review the result against your expected format before using it to configure parsing. It does not validate encoding or guarantee CSV specification conformance.

For a controlled data exchange, prefer an explicit [`Options`](/libraries/csv/reference/types/options/) configuration. See [quoting and delimiters](/libraries/csv/docs/quoting-and-delimiters/).
