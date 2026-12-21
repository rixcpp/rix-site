---
title: Framework limitations
description: Practical boundaries of Rix Framework 0.1.0 for integration and operation.
route: /docs/compatibility/limitations/
version: 0.1.0
---
# Framework limitations

These boundaries apply to the initial documented Rix 0.1.0 application interfaces. Published additions listed in the [availability record](/docs/reference/availability/) do not change their qualification status here.

| Boundary | Practical consequence |
| --- | --- |
| Handler concurrency | Requests can invoke shared handler captures concurrently. Synchronize mutable application state. |
| Blocking user code | A blocked handler occupies a worker. A deadline or stop request cannot forcibly unwind arbitrary code. |
| Request views | Header, query, parameter and buffered-body views borrow exchange storage. Copy values retained beyond the handler. |
| Missing values | Convenience accessors can return an empty view for both absent and present-empty values. Use application-level checks where the distinction matters. |
| Memory accounting | `max_reserved_message_bytes` is a logical admission budget. It does not bound process RSS, application allocations, TLS buffers or provider allocations. |
| Admission and overload | Connection, worker, pending-handler and HTTP message limits are enforced at different stages. A rejected or interrupted exchange may close without an HTTP response. |
| Streaming | Chunk and total-body limits apply, but application storage and parsing have separate resource costs. Check partial reads, cancellation and disconnects. |
| File responses | A path is opened during transfer. The application must authorize and constrain file selection and account for file changes before opening. |
| Completion callbacks | Successful transfer is not remote application acknowledgment. Failure or interruption can skip the callback. |
| Shutdown | `App::stop` requests cancellation; it does not promise completion of every active request. A timed-out stop can leave blocked work unfinished. |
| HTTPS | Rix composes Vix TLS; it does not provide automatic certificate rotation, user authentication or a complete TLS operations policy. |
| Platform and compatibility | Local validation is limited to the stated Linux toolchain. No cross-version source or binary compatibility policy has been approved. |
| Application security | Input validation, authentication, authorization, secret management and data access policy remain application responsibilities. |

The [production guides](/docs/production/resource-limits/) explain configuration and overload behavior. The [security guides](/docs/security/security-model/) describe trust boundaries. None of these limits should be read as a claim that an untested failure path is a proven defect.
