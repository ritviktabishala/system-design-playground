# 5. Message Queues

## Problem
Tightly coupled synchronous communication (HTTP/gRPC) blocks application threads, leading to cascading failures if downstream services slow down or crash.

## When To Use
Use for heavy processing tasks, asynchronous workflows, or when smoothing out traffic spikes between decoupled services.

## Benefits
* **Asynchronous Decoupling:** Producers can send tasks and immediately resume work without waiting for consumer processing.
* **Load Leveling (Buffering):** Protects downstream systems by absorbing traffic bursts and allowing consumers to process messages at their own pace.

## Risks
* **Message Delivery Constraints:** Handling duplicate messages (idempotency) and ordering guarantees increases application complexity.
* **Lag Monitoring:** If consumers fall behind, queue sizes swell, increasing overall system processing latency.

## Related Components
* Microservices
* Event Driven Architectures
* Worker Pools