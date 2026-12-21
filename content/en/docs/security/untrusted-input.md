---
title: Untrusted input
description: Validate remote paths, queries, headers, bodies and JSON before using them.
route: /docs/security/untrusted-input/
version: 0.1.0
---
# Untrusted input

Treat route parameters, query values, headers and bodies as remote-controlled bytes. Rix accessors expose them; they do not establish application meaning. `Request::param`, `query`, `header` and `body` return borrowed views, so copy values before asynchronous or retained use. Missing and empty query or header values can both appear as an empty view.

Validate an input according to its destination. For numbers, require a complete conversion and a range appropriate to the operation. For identifiers, define permitted characters and length. For JSON, first check parse success, then object shape, field types, lengths and semantic constraints. `Validation` provides selected baseline checks; it does not authorize a request or enforce all domain rules. Define duplicate query parameter and percent-decoding policy when they affect behavior.

Do not use a route parameter directly as a file path, SQL expression, shell argument or trusted proxy address. Keep filesystem selection inside an allowed area and authorize it independently. Encode or escape data for its output context. Bound expensive parsing and downstream operations as well as incoming message size. See [request data](/docs/framework/request/), [validation](/docs/framework/validation/) and [file access](/docs/security/file-responses/).

For exact declarations, see [`rix::Request`](/docs/reference/request/request/) and [`rix::Validation`](/docs/reference/validation/validation/).
