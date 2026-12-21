---
title: PDF: PDF compatibility and limitations
description: Version-scoped capabilities and boundaries of PDF 0.1.0.
route: /libraries/pdf/docs/guarantees-and-limitations/
---
# PDF compatibility and limitations {#pdf-compatibility-and-limitations}

The published Registry package is `rixcpp/pdf` 0.1.0, exports target `pdf` and requires C++20. It is an MIT-licensed static library with no Rix Framework or Vix Standard dependency. The package's public source is available from the [PDF repository](https://github.com/rixcpp/pdf). No formal source or binary compatibility policy has been established for later versions.

The current version generates PDF 1.4 with pages, built-in-font text, basic drawing, tables, JPEG images and metadata. It provides complete in-memory serialization and file saving. Current documentation describes this version; it is not a permanent guarantee that internal representation or every behavior will remain unchanged.

PDF reading and editing, PDF/A, PDF/UA, forms, encryption, signing, arbitrary embedded fonts, full Unicode typography, general image decoding and incremental output are outside the described API. Automatic table pagination and a hard memory cap are not established. Compatibility with every PDF viewer is not guaranteed.

Applications must choose input limits, output destinations and filesystem policy. They must keep placed images alive and stable through serialization. This documentation covers Linux x86-64 with Clang 17; other platform combinations need their own validation.
