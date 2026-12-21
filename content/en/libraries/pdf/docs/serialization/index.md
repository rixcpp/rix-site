---
title: PDF: Serialization and file output
description: Understand PDF byte generation, saving and failure boundaries.
route: /libraries/pdf/docs/serialization/
---
# Serialization and file output {#serialization-and-file-output}

`PdfModule::write(document)` returns `PdfResult<std::string>` containing complete PDF bytes on success. `PdfModule::save(document, path)` returns `PdfStatus` and writes those bytes to a file. The [writer facade](/libraries/pdf/reference/types/pdfwritermodule/) exposes the same operations. The writer emits PDF 1.4 objects and a cross-reference table.

Serialization copies the document and constructs the complete output in memory. Saving then opens the destination and writes the materialized bytes. It is not a streaming PDF writer. Peak memory can substantially exceed final file size because the document, its copy, encoded images and output string coexist.

```cpp
auto result = rix::pdf::module().write(document);
if (result.failed())
{
    // Handle result.error().
}
// On success, result.value() contains the complete PDF byte string.
```

`save` can replace an existing file. It does not promise atomic replacement, synchronization to durable storage or cleanup of partial output after a write failure. Choose output paths and file permissions in application code. A successful serialization is distinct from a successful file operation. See [errors](/libraries/pdf/docs/error-handling/) and [memory](/libraries/pdf/docs/memory/).
