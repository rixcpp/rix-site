---
title: CSV: CSV compatibility and limitations
description: Version-scoped capabilities and boundaries of CSV 0.1.0.
route: /libraries/csv/docs/guarantees-and-limitations/
---
# CSV compatibility and limitations {#csv-compatibility-and-limitations}

The published Registry package is `rixcpp/csv` 0.1.0, exports `csv`, requires C++20 and is MIT licensed. It is header-only and independent of Rix Framework and Vix Standard. The installed header reports `2.0.0` through its version macros and `version()`, while the Registry package is labeled 0.1.0. Use the package version and lockfile as acquisition identifiers. This discrepancy requires a future library release decision; this documentation does not alter the package.

The current version parses and writes byte-oriented CSV with configurable separator and quote bytes, LF/CRLF/CR input handling, standard streams, files, callback parsing, named access and table transformations. It does not validate encoding, enforce rectangular tables, infer field types or guarantee dialect detection for arbitrary input.

No formal source or binary compatibility promise for future releases has been established. Header-only distribution does not qualify all compilers or platforms. This documentation covers Linux x86-64 with Clang 17. Test representative files and compiler combinations before deploying on another environment.

Default parser size limits are unbounded. Complete-table parsing and string writing require memory proportional to retained data and output. The owning `DictReader` must not be copied or moved in this version; `DictWriter::flush_to` can clear buffered data when an output stream records a non-throwing failure. CSV quoting is not a spreadsheet formula safety mechanism. See [configuration](/libraries/csv/docs/configuration/) and [memory and security](/libraries/csv/docs/memory-and-security/).
