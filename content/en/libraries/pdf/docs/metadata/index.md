---
title: PDF: Document metadata
description: Set PDF title, author, subject, creator and keywords.
route: /libraries/pdf/docs/metadata/
---
# Document metadata {#document-metadata}

[`Metadata`](/libraries/pdf/reference/types/metadata/) stores title, author, subject, creator and keywords as strings. A [`Document`](/libraries/pdf/reference/types/document/) owns its metadata and exposes setters for common fields.

```cpp
document.set_title("Quarterly report");
document.set_author("Example application");
document.set_subject("Summary");
```

The writer emits metadata in the generated PDF. The library does not verify authorship, authenticate the creator or sign the file. Treat metadata from remote users as untrusted text and check the resulting document in the viewers important to your application. [Serialization](/libraries/pdf/docs/serialization/) explains when metadata is written.
