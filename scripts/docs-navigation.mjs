// Framework documentation routes are ordered for section navigation.
// Keep library documentation in its own hierarchy.
export const frameworkGroups = [
  { title: 'Start', entries: [
    ['Overview', '/docs/'],
    ['Installation', '/docs/getting-started/installation/'],
    ['First application', '/docs/first-application/'],
    ['Project structure', '/docs/getting-started/project-structure/']
  ] },
  { title: 'Framework', entries: [
    ['Application', '/docs/framework/application/'],
    ['Routing', '/docs/framework/routing/'],
    ['Request', '/docs/framework/request/'],
    ['Request body', '/docs/framework/request-body/'],
    ['Response', '/docs/framework/response/'],
    ['JSON', '/docs/framework/json/'],
    ['Middleware', '/docs/framework/middleware/'],
    ['Validation', '/docs/framework/validation/'],
    ['Streaming', '/docs/framework/streaming/'],
    ['File responses', '/docs/framework/file-responses/'],
    ['Error handling', '/docs/framework/error-handling/'],
    ['Server lifecycle', '/docs/framework/server-lifecycle/']
  ] },
  { title: 'Architecture', entries: [
    ['Overview', '/docs/architecture/overview/'],
    ['Execution model', '/docs/architecture/execution-model/'],
    ['Concurrency', '/docs/architecture/concurrency/'],
    ['Connection lifecycle', '/docs/architecture/connection-lifecycle/'],
    ['Request lifecycle', '/docs/architecture/request-lifecycle/'],
    ['Resource ownership', '/docs/architecture/resource-ownership/']
  ] },
  { title: 'Production', entries: [
    ['Configuration', '/docs/production/configuration/'],
    ['Resource limits', '/docs/production/resource-limits/'],
    ['Timeouts', '/docs/production/timeouts/'],
    ['Shutdown', '/docs/production/graceful-shutdown/'],
    ['Observability', '/docs/production/observability/'],
    ['Deployment and proxies', '/docs/production/deployment/']
  ] },
  { title: 'Security', entries: [
    ['Security model', '/docs/security/security-model/'],
    ['HTTPS', '/docs/security/https/'],
    ['Untrusted input', '/docs/security/untrusted-input/'],
    ['Request limits', '/docs/security/request-limits/'],
    ['Authentication', '/docs/security/authentication/'],
    ['File access', '/docs/security/file-responses/']
  ] },
  { title: 'Reference', entries: [
    ['API overview', '/docs/reference/'],
    ['Application', '/docs/reference/router/app/'],
    ['Request', '/docs/reference/request/request/'],
    ['Response', '/docs/reference/response/response/'],
    ['FileBody', '/docs/reference/response/filebody/'],
    ['Middleware', '/docs/reference/router/middleware/'],
    ['Next', '/docs/reference/router/next/'],
    ['Validation', '/docs/reference/validation/validation/'],
    ['Json alias', '/docs/reference/json/json/'],
    ['json functions', '/docs/reference/json/functions/'],
    ['Server configuration', '/docs/reference/server/serverconfig/'],
    ['Concurrent configuration', '/docs/reference/server/concurrentserverconfig/'],
    ['Server state', '/docs/reference/server/serverstats/'],
    ['Server lifecycle', '/docs/reference/server/serverlifecycle/'],
    ['Server errors', '/docs/reference/server/errors/'],
    ['Other published interfaces', '/docs/reference/availability/']
  ] },
  { title: 'Server reference', entries: [
    ['HTTP server', '/docs/reference/server/httpserver/'],
    ['HTTPS server', '/docs/reference/httpsserver/httpsserver/'],
    ['Concurrent HTTP server', '/docs/reference/server/httpconcurrentserver/'],
    ['Concurrent HTTPS server', '/docs/reference/httpsserver/httpsconcurrentserver/'],
    ['Handler', '/docs/reference/server/handler/'],
    ['Concurrent handler', '/docs/reference/server/concurrenthandler/'],
    ['Stream exchange', '/docs/reference/stream/streamexchange/'],
    ['Streaming handler', '/docs/reference/stream/streaminghandler/']
  ] },
  { title: 'Specifications', entries: [
    ['Status and release behavior', '/docs/specifications/']
  ] },
  { title: 'Compatibility', entries: [
    ['Versions and compatibility', '/docs/compatibility/'],
    ['Qualification', '/docs/compatibility/qualification/'],
    ['Limitations', '/docs/compatibility/limitations/'],
    ['Version 0.1.0', '/docs/versions/0.1.0/']
  ] }
];

export const frameworkPages = frameworkGroups.flatMap(group =>
  group.entries.map(([label, route]) => ({ label, route, section: group.title }))
);
