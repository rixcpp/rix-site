---
title: Authentication and authorization
description: Define application identity and permission checks around Rix request handling.
route: /docs/security/authentication/
version: 0.1.0
---
# Authentication and authorization

The approved Rix interface supplies request headers, routes and middleware, but no complete authentication or authorization system. Authentication determines who a caller is. Authorization determines whether that caller may perform a specific operation on a specific resource. Application code must select, implement or integrate both policies.

Middleware can perform a shared check and return a response without calling `next()`, but it does not by itself define a secure identity system. Verify token or session inputs with an appropriate maintained component, handle expiry and revocation policy, and protect secrets. Check authorization at the point where resource identity and ownership are known; a global authenticated flag does not prove permission for every route. Protect state-changing operations according to the chosen credential transport and browser threat model.

Do not trust forwarded identity headers unless a controlled intermediary removes client-supplied copies and establishes the identity. Use HTTPS where credentials cross a network, and avoid placing secrets in logs or URLs. See [middleware](/docs/framework/middleware/), [HTTPS](/docs/security/https/) and [security model](/docs/security/security-model/).

For exact declarations, see [security model](/docs/security/security-model/) and [limitations](/docs/compatibility/limitations/).
