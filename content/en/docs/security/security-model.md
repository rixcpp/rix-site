---
title: Security model
description: Understand the security responsibilities of Rix, Vix, application code and deployment.
route: /docs/security/security-model/
version: 0.1.0
---
# Security model

Remote requests cross an application trust boundary. Rix routes and adapts HTTP requests, applies configured limits and constructs responses. Vix implements the underlying HTTP parser, Network operations and TLS integration. The operating system controls process isolation, sockets and filesystem permissions. Application code decides identities, authorization, data validation, persistence and access to sensitive resources. A reverse proxy or service manager may add its own controls when deployed.

A successfully parsed HTTP request is still untrusted. A successful TLS handshake protects a transport connection according to the configured TLS policy; it does not authenticate a user or authorize an operation. JSON parsing proves syntax, not business validity. A configured size ceiling limits one resource dimension, not every denial-of-service path.

The approved Framework perimeter does not provide a complete authentication or authorization system, secret manager, automatic credential rotation, secure database query layer or security certification. Applications must choose and test those facilities for their threat model. See [HTTPS](/docs/security/https/), [untrusted input](/docs/security/untrusted-input/) and [request limits](/docs/security/request-limits/).

For exact declarations, see [security qualification](/docs/compatibility/qualification/).
