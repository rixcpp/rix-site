---
title: First application
description: Build and run a complete Rix HTTP application from an exact Vix Registry package version.
route: /docs/first-application/
version: 0.1.0
---
# First application

Create a native Vix project and add the published Framework package. The example uses Rix 0.1.0 and a C++20 compiler. [Install Vix](https://www.vixcpp.com/downloads/) first if `vix --version` is unavailable.

```terminal
$ vix new hello-rix
$ cd hello-rix
$ vix add rixcpp/rix --version exact=0.1.0
Added rixcpp/rix@0.1.0
Exports rix, http, https
```

The package has three export names for one native target. Add this target use to the executable entry in `vix.toml`:

```toml
[[targets.package-uses]]
package = 'rix'
target = 'rix'
visibility = 'private'
```

Replace `src/main.cpp` with the complete program:

```cpp
#include <rix/rix.hpp>
#include <vix/Print.hpp>

int main()
{
    rix::App app;
    app.get("/", []()
    {
        return "Hello from Rix!";
    });

    auto result = app.run(8080);
    if (!result)
    {
        (void)vix::print("Rix server failed:", result.error().message());
        return 1;
    }
    return 0;
}
```

Build, then run the application in one terminal. `run` starts the HTTP server and blocks while it serves requests.

```terminal
$ vix build hello-rix
$ vix run hello-rix
```

In another terminal, request the route:

```terminal
$ curl -sS http://127.0.0.1:8080/
Hello from Rix!
```

Stop this foreground example with Ctrl+C. The terminal sends an interrupt to the process; this example does not install an application shutdown handler. A service should [coordinate stopping and resource cleanup](/docs/production/graceful-shutdown/) explicitly. Port 8080 must be available. The default bind address is `127.0.0.1`, so the server is reachable only from the local host unless configured otherwise.

For the manifest and multi-file projects, see [project structure](/docs/getting-started/project-structure/). For an HTTPS server, see [HTTPS configuration](/docs/security/https/).

For exact declarations, see [`rix::App`](/docs/reference/router/app/).
