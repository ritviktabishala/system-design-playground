# 7. Content Delivery Network (CDN)

## Problem
Serving static assets or dynamic content from a centralized data center increases network latency for geographically distant users.

## When To Use
Use for media assets, scripts, stylesheets, and globally uniform API responses targeted at a geographically distributed user base.

## Benefits
* **Edge Latency Reduction:** Reduces round-trip time (RTT) by caching and serving content from edge locations close to the end user.
* **Origin Server Offloading:** Minimizes bandwidth consumption and compute load on core application servers.

## Risks
* **Purge Latency:** Invalidating stale content across hundreds of global edge nodes can take time, causing users to see old assets.
* **Deployment Syncing:** Version mismatch issues can break frontends if dynamic index files and static bundles get out of sync.

## Related Components
* Object Storage
* Load Balancers
* DNS Route Management