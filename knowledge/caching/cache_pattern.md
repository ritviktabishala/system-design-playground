# 2. Cache Patterns

## Problem
Choosing how data moves between the application, the cache layer, and the permanent database determines data consistency and write latency.

## When To Use
* **Cache-Aside:** General-purpose reads where the application manages data fetching logic.
* **Write-Through:** Systems requiring strict consistency between cache and database for write operations.
* **Write-Behind:** High-throughput write workloads where eventual consistency is acceptable.

## Benefits
* **Cache-Aside:** High resilience; a cache failure does not crash the application.
* **Write-Through:** Eliminates stale data completely for subsequent reads.
* **Write-Behind:** Dramatically reduces write latency by batching database writes asynchronously.

## Risks
* **Cache-Aside:** Higher risk of stale data if updates bypass the cache management logic.
* **Write-Through:** High write latency as every update must complete two network hops sequentially.
* **Write-Behind:** Potential data loss if the cache instance crashes before flushing modifications to the database.

## Related Components
* Cache Layer
* Relational Databases