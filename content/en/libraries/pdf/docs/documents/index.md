---
title: PDF: Documents and metadata
description: Understand PDF document ownership, pages, defaults and metadata.
route: /libraries/pdf/docs/documents/
---
# Documents and metadata {#documents-and-metadata}

[`rix::pdf::Document`](/libraries/pdf/reference/types/document/) owns a vector of [pages](/libraries/pdf/docs/pages/) and a [`Metadata`](/libraries/pdf/reference/types/metadata/) value. A default-constructed document uses A4 and default margins for pages added without explicit settings. `set_default_page_size` and `set_default_margins` affect later pages; they do not resize existing pages.

`add_page()`, `add_page(PageSize)` and `add_page(PageSize, Margins)` return a reference to the new page. `page(index)` accesses an existing page by zero-based index; check `page_count()` before using an untrusted index. `pages()` exposes the vector. Adding or removing pages can invalidate page references and pointers. Avoid retaining them across mutations to the document's page collection.

```cpp
rix::pdf::Document document;
document.set_title("Report");
document.set_author("Example application");
document.add_page();
```

Metadata is optional and stored with the document. Set it through the document convenience setters or `metadata()`. Check the [metadata guide](/libraries/pdf/docs/metadata/) before inserting externally supplied values.

An empty document is accepted by the writer, which serializes a copy with one blank page. The original `Document` remains empty. Code that requires a deliberate page count should create pages explicitly. Serialization does not mutate the original document.
