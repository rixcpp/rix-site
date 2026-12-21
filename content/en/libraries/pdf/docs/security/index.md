---
title: PDF: PDF security
description: Handle untrusted text, JPEG bytes and output paths in PDF generation.
route: /libraries/pdf/docs/security/
---
# PDF security {#pdf-security}

Treat text, metadata, image bytes and file paths supplied by users as untrusted. The writer escapes PDF syntax for its supported text encoding, but it does not validate application meaning, enforce a document-size budget or make every byte sequence safe for every viewer.

Validate text encoding before generation. Limit JPEG byte size and dimensions before accepting untrusted images. A successful JPEG parse does not certify an image as harmless in every downstream renderer. Keep images alive through serialization.

Choose output destinations in application code. Restrict writable directories, apply appropriate filesystem permissions and avoid deriving a path directly from user input. `save` may overwrite an existing file and can leave partial output after a failure. Use an application-controlled temporary-file and rename workflow when atomic replacement is required by your environment.

This library does not provide PDF encryption, digital signatures, access control or a security certification.
