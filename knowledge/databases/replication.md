# 3. Database Replication

## Problem
A single database instance represents a single point of failure (SPOF) and cannot scale horizontally to support massive global read traffic.

## When To Use
Use when high availability is non-negotiable and the system requires disaster recovery capabilities across multiple availability zones or regions.

## Benefits
* **High Availability:** Automated failover to a replica ensures business continuity if the primary database crashes.
* **Read Scalability:** Distributes read queries across multiple read replicas, freeing up the primary instance for writes.

## Risks
* **Replication Lag:** Asynchronous replication can lead to data inconsistency where a client reads stale data from a replica.
* **Operational Complexity:** Managing split-brain scenarios, consensus protocols, and failover automation introduces system fragility.

## Related Components
* Relational Databases
* Load Balancers
* DNS Routing