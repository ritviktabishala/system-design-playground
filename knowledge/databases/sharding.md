# 4. Database Sharding

## Problem
A single database cluster eventually hits physical hardware limits (storage, memory, I/O bandwidth) that vertical scaling cannot resolve.

## When To Use
Use when data size exceeds terabytes, or write throughput surpasses the limits of a single primary database instance.

## Benefits
* **Horizontal Scaling:** Scales data storage and write capacity linearly by adding independent database nodes.
* **Fault Isolation:** A failure or corruption in one shard does not take down the entire system's dataset.

## Risks
* **Complex Queries:** Cross-shard joins or aggregations become highly inefficient and must be managed at the application layer.
* **Hot Shards:** Uneven distribution of data or traffic based on a poorly chosen shard key can overload a single node.

## Related Components
* Distributed Databases
* Routing Tier / Proxies