"""Add useful cross-references to the reviewed functional guides."""
from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]/'content/en'
links={
'/docs/':'[API reference](/docs/reference/) and [release behavior](/docs/specifications/)',
'/docs/first-application/':'[`rix::App`](/docs/reference/router/app/)',
'/docs/getting-started/installation/':'[compatibility](/docs/compatibility/)',
'/docs/getting-started/project-structure/':'[compatibility](/docs/compatibility/)',
'/docs/framework/application/':'[`rix::App`](/docs/reference/router/app/)',
'/docs/framework/routing/':'[`rix::App` route methods](/docs/reference/router/app/) and [`rix::Request::param`](/docs/reference/request/request/)',
'/docs/framework/request/':'[`rix::Request`](/docs/reference/request/request/)',
'/docs/framework/request-body/':'[`rix::Request`](/docs/reference/request/request/)',
'/docs/framework/response/':'[`rix::Response`](/docs/reference/response/response/)',
'/docs/framework/json/':'[`rix::Json`](/docs/reference/json/json/) and [`rix::json`](/docs/reference/json/functions/)',
'/docs/framework/middleware/':'[`rix::Middleware`](/docs/reference/router/middleware/) and [`rix::Next`](/docs/reference/router/next/)',
'/docs/framework/validation/':'[`rix::Validation`](/docs/reference/validation/validation/)',
'/docs/framework/streaming/':'[`rix::Request`](/docs/reference/request/request/) and [`rix::StreamExchange`](/docs/reference/stream/streamexchange/)',
'/docs/framework/file-responses/':'[`rix::Response::file`](/docs/reference/response/response/) and [`rix::Response::FileBody`](/docs/reference/response/filebody/)',
'/docs/framework/error-handling/':'[Rix server error identities](/docs/reference/server/errors/)',
'/docs/framework/server-lifecycle/':'[`rix::App`](/docs/reference/router/app/) and [`rix::ServerLifecycle`](/docs/reference/server/serverlifecycle/)',
'/docs/architecture/overview/':'[API reference](/docs/reference/) and [release behavior](/docs/specifications/)',
'/docs/architecture/execution-model/':'[`rix::HttpServer`](/docs/reference/server/httpserver/) and [`rix::HttpConcurrentServer`](/docs/reference/server/httpconcurrentserver/)',
'/docs/architecture/concurrency/':'[`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/) and [`rix::ConcurrentHandler`](/docs/reference/server/concurrenthandler/)',
'/docs/architecture/connection-lifecycle/':'[`rix::ServerStats`](/docs/reference/server/serverstats/)',
'/docs/architecture/request-lifecycle/':'[`rix::Request`](/docs/reference/request/request/) and [`rix::Response`](/docs/reference/response/response/)',
'/docs/architecture/resource-ownership/':'[`rix::Request`](/docs/reference/request/request/) and [`rix::Response`](/docs/reference/response/response/)',
'/docs/production/configuration/':'[`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/)',
'/docs/production/resource-limits/':'[`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/) and [`rix::ServerStats`](/docs/reference/server/serverstats/)',
'/docs/production/timeouts/':'[`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/)',
'/docs/production/graceful-shutdown/':'[`rix::App::stop`](/docs/reference/router/app/) and [`rix::ServerLifecycle`](/docs/reference/server/serverlifecycle/)',
'/docs/production/observability/':'[`rix::ServerStats`](/docs/reference/server/serverstats/)',
'/docs/production/deployment/':'[compatibility](/docs/compatibility/) and [qualification](/docs/compatibility/qualification/)',
'/docs/security/security-model/':'[security qualification](/docs/compatibility/qualification/)',
'/docs/security/https/':'[`rix::App::run_https`](/docs/reference/router/app/) and [`rix::HttpsServer`](/docs/reference/httpsserver/httpsserver/)',
'/docs/security/untrusted-input/':'[`rix::Request`](/docs/reference/request/request/) and [`rix::Validation`](/docs/reference/validation/validation/)',
'/docs/security/request-limits/':'[`rix::ServerConfig`](/docs/reference/server/serverconfig/) and [`rix::ConcurrentServerConfig`](/docs/reference/server/concurrentserverconfig/)',
'/docs/security/authentication/':'[security model](/docs/security/security-model/) and [limitations](/docs/compatibility/limitations/)',
'/docs/security/file-responses/':'[`rix::Response::file`](/docs/reference/response/response/) and [limitations](/docs/compatibility/limitations/)',
}
seen=set()
for path in root.rglob('*.md'):
 s=path.read_text()
 m=re.search(r'^route: (\S+)$',s,re.M)
 if not m or m.group(1) not in links: continue
 route=m.group(1);seen.add(route)
 marker='\n\nFor exact declarations, see '
 if marker in s:s=s.split(marker)[0]
 path.write_text(s.rstrip()+marker+links[route]+'.\n')
assert len(seen)==34,(len(seen),set(links)-seen)
print('Linked',len(seen),'guides')
