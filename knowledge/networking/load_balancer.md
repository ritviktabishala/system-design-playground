# 6. Load Balancers

## Problem
Incoming network traffic routed to a single server causes resource exhaustion, high latency, and represents a single point of failure.

## When To Use
Place at any architectural boundary where traffic needs to be distributed across a redundant pool of compute nodes (e.g., public traffic to web servers).

## Benefits
* **High Availability:** Automatically routes traffic away from unhealthy instances via continuous health checks.
* **Horizontal Scalability:** Allows seamless scaling of the application tier by adding or removing servers without client configuration changes.

## Risks
* **Single Point of Failure:** If the load balancer itself goes down without a redundant peer configuration, the entire application becomes inaccessible.
* **Session Persistence:** Requires stateless application design or complex sticky-session management to route users consistently.

## Related Components
* Reverse Proxies
* API Gateways
* Auto Scaling Groups