---
title: HTTPS configuration
description: Configure a Rix HTTPS listener with Vix TLS certificate and private key options.
route: /docs/security/https/
version: 0.1.0
---
# HTTPS configuration

`App::run_https(port, vix::tls::TlsServerOptions)` starts a Vix TLS-backed HTTPS listener and blocks until serving ends. Supply a server certificate chain file and matching private key file. The initial TLS version range in `TlsServerOptions` is TLS 1.2 through TLS 1.3; review the [Vix TLS options reference](https://www.vixcpp.com/docs/reference/tls/types/tlsserveroptions/) for the underlying configuration contract.

```cpp
vix::tls::TlsServerOptions tls;
tls.certificate_chain_file = "/etc/example/tls/fullchain.pem";
tls.private_key_file = "/etc/example/tls/private-key.pem";

auto result = app.run_https(8443, tls);
if (!result)
{
    (void)vix::print("HTTPS server failed:", result.error().message());
    return 1;
}
```

This is a configuration fragment inside an application with `<rix/rix.hpp>` and `<vix/Print.hpp>` included. The paths are illustrative; the files must exist and be readable by the service identity. A local disposable certificate can test setup, but production certificate issuance, storage, renewal and permissions belong to deployment. Do not store a private key in source control.

Invalid TLS material or binding can make `run_https` return a failed Vix result. A client handshake failure can close a connection without an HTTP response. TLS protocol behavior and cryptography are provided by Vix and its TLS provider, not by Rix. This interface does not establish mutual TLS, automatic certificate renewal or hot-reload. Application authentication and authorization remain separate. See [security model](/docs/security/security-model/) and [deployment](/docs/production/deployment/).

For exact declarations, see [`rix::App::run_https`](/docs/reference/router/app/#run-https-7c0be3d8) and [`rix::HttpsServer`](/docs/reference/httpsserver/httpsserver/).
