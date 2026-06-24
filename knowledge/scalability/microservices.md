# 8. Microservices

## Problem
Monolithic codebases struggle with long deployment cycles, complex merge conflicts, and the inability to scale independent domains differently.

## When To Use
Use when a system grows in domain complexity and is managed by multiple engineering teams requiring autonomous deployment velocity.

## Benefits
* **Independent Deployability:** Code changes in one domain can be deployed to production without building or testing unrelated services.
* **Targeted Scaling:** Resource-heavy domains (e.g., video processing) can be scaled independently of low-overhead services (e.g., user profiles).

## Risks
* **Distributed Complexity:** Debugging requests requires distributed tracing; network latency and network partition risks increase across service boundaries.
* **Data Management:** Maintaining transactional data consistency across multiple databases requires complex patterns like Saga or 2PC.

## Related Components
* API Gateways
* Message Queues
* Service Mesh