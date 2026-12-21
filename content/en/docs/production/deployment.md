---
title: Deployment and reverse proxies
description: Plan native Rix process deployment, TLS placement and trusted proxy boundaries.
route: /docs/production/deployment/
version: 0.1.0
---
# Deployment and reverse proxies

Build the application for the intended target with the Vix Toolchain, then run it under a process supervisor suited to the host. Choose a listening address and port, supply environment-specific configuration, manage operational logs and set OS resource limits for measured demand. Keep TLS private keys outside source control and restrict filesystem access. A release build does not by itself establish throughput, memory or security properties.

Rix can serve HTTP directly or HTTPS through Vix TLS. An external reverse proxy can terminate TLS and forward HTTP to a Rix listener. In that topology, configure both proxy and application limits; a proxy body ceiling does not replace application limits, and application timeouts do not govern the proxy's client connection. Protect the backend listener according to the trust boundary. If Rix serves HTTPS directly, manage certificate deployment and renewal outside the Framework.

Forwarded headers are client-provided HTTP data unless a trusted proxy overwrites and controls them. The documented baseline does not establish automatic trusted-proxy parsing. Do not use `X-Forwarded-For`, `Forwarded` or similar fields for authorization without an explicit, controlled proxy policy. Health checks, rollout, restart, backups and incident response belong to the deployed service. See [security model](/docs/security/security-model/) and [server configuration](/docs/production/configuration/).

For exact declarations, see [compatibility](/docs/compatibility/) and [qualification](/docs/compatibility/qualification/).
