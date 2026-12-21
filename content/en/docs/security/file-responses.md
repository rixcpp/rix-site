---
title: Secure file responses
description: Select authorized files and account for traversal, symlinks and transfer timing.
route: /docs/security/file-responses/
version: 0.1.0
---
# Secure file responses

`Response::file` accepts a path chosen by application code. It stores the path and opens the file later, when the response is transferred. Rix does not establish that a path derived from a client is confined to an allowed directory or authorized for that client.

Prefer an application mapping from a validated identifier to an approved file. Check the caller's permission before constructing the response. Restrict the service process's filesystem permissions, and consider symlinks, path traversal, path normalization and changes between authorization and open. Normalizing a string alone does not prove filesystem containment. A fixed route to a fixed public file is simpler than allowing arbitrary path selection.

The file must remain available through transfer. A missing file may become 404 before transfer; another open failure may become 500. A partial transfer can end without a replacement response or `on_complete` callback. Do not use completion as a durable client acknowledgment. See [file responses](/docs/framework/file-responses/) and [resource ownership](/docs/architecture/resource-ownership/).

For exact declarations, see [`rix::Response::file`](/docs/reference/response/response/#file-0fe26b3d) and [limitations](/docs/compatibility/limitations/).
