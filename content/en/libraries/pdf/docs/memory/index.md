---
title: PDF: Memory behavior
description: Plan for PDF document copies, images and full output materialization.
route: /libraries/pdf/docs/memory/
---
# Memory behavior {#memory-behavior}

Pages retain drawing commands and references to placed images. `Image` owns its encoded JPEG data. Tables own rows and strings. During serialization the writer copies the document, builds PDF objects and returns a complete string. `save` uses that same in-memory serialization before writing to disk.

This design does not provide a fixed memory bound or incremental PDF output. Large documents, large images, long text and multiple concurrent generations can raise peak memory well beyond final file size. Set application-specific limits on input and output size, and measure representative workloads under your deployment conditions.

No universal throughput or memory figure is promised. [Serialization](/libraries/pdf/docs/serialization/) describes the output path; [security](/libraries/pdf/docs/security/) covers untrusted input.
