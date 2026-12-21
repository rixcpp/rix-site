---
title: CSV: Encoding and bytes
description: Understand byte-oriented CSV parsing and application encoding responsibilities.
route: /libraries/csv/docs/encoding/
---
# Encoding and bytes {#encoding-and-bytes}

The parser works on `char` bytes. Separator and quote settings select single bytes. It does not decode Unicode code points, validate UTF-8, transcode text or strip a byte-order mark automatically. UTF-8 bytes in ordinary fields may pass through, but that is byte preservation rather than full Unicode support.

An initial UTF-8 BOM can become part of the first field name. Embedded NUL is representable in `std::string` input but may not be accepted or displayed consistently by downstream tools. Prepare input encoding before parsing and choose an output encoding expected by the recipient.

The writer serializes bytes from fields and quotes CSV syntax bytes. It does not make arbitrary byte sequences safe for all spreadsheet programs. See [security and resource use](/libraries/csv/docs/memory-and-security/).
