---
title: Platform and technical qualification
description: Local validation scope and production and security evidence for Rix Framework 0.1.0.
route: /docs/compatibility/qualification/
version: 0.1.0
---
# Platform and technical qualification

The checked environment for the current documentation is Linux x86-64, GCC 13.3.0, C++20 and Vix Toolchain 3.0.2. An isolated consumer acquired the published Rix 0.1.0 package, built and ran HTTP and HTTPS examples, and exercised selected request, response, streaming, file and failure paths. Release source tests and a separate Registry-pinned source test passed. This evidence establishes selected local behavior, not comprehensive qualification of every interface or platform.

| Environment | Framework evidence | Qualification boundary |
| --- | --- | --- |
| Linux x86-64, GCC 13.3.0, Vix 3.0.2 | Package consumption, compilation, local HTTP and HTTPS, selected functional tests | Locally validated cases only |
| Other Linux architectures or compiler combinations | No equivalent Rix consumer validation recorded | Unverified |
| macOS, Windows, Android and other operating systems | No equivalent Rix consumer validation recorded | Unverified |

A platform supported by Vix is not automatically qualified for Rix. [Vix platform documentation](https://www.vixcpp.com/docs/) addresses its own components; applications must validate their complete dependency and deployment combination.

## Production evidence

The [public Vix Registry server source](https://github.com/vixcpp/registry-server) uses Rix. The [case study](/engineering/vix-registry/) describes the application interfaces visible in that source. A currently deployed server artifact and its exact Rix revision have not been independently established. The source relationship does not prove that every Framework interface has been exercised in production.

## Security evidence

Local HTTPS setup and selected invalid-input and limit paths have been exercised. No independent Rix security audit, certification or regulatory compliance claim is established. TLS protocol and cryptographic behavior belong to Vix and its provider; authentication, authorization, file selection and business validation remain application responsibilities. See [security model](/docs/security/security-model/) and [limitations](/docs/compatibility/limitations/).

## Applying this evidence

For a production application, pin the package and Vix dependency revisions, rebuild with the intended compiler and SDK, and test the application's real load, failure paths, shutdown behavior and security controls in its deployment environment. The recorded local checks are a starting point for that work, not a substitute for it.
