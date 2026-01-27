# Architecture & Design Patterns

Use this guide for system design, service decomposition, and pattern selection.

## 1. Architectural Decision Framework

### Monolith vs Microservices
- **Choose Monolith when**:
  - Team size < 10 developers.
  - Domain is not well understood (Startup phase).
  - Performance latency is critical (in-process calls are faster).
- **Choose Microservices when**:
  - Independent scaling of components is required.
  - Teams need to release independently.
  - Fault isolation is critical.
  - **Warning**: Distributed transactions and data consistency are hard problems. Don't underestimate the complexity.

### Synchronous (REST/RPC) vs Asynchronous (Messaging)
- **Sync**: User expects immediate response (UI reads).
- **Async**: Fire-and-forget, eventual consistency, decoupling subsystems (e.g., Billing, Notifications).

## 2. Design Patterns in Modern Java

### Strategy Pattern
- **Old Way**: Interface + multiple implementation classes + Factory.
- **Spring Way**: Inject `Map<String, Strategy> strategies` or `List<Strategy>`.
- **Use Case**: Payment processors, multiple export formats.

### Chain of Responsibility
- **Spring Way**: Ordered List of Beans (`@Order`).
- **Use Case**: Filter chains, Validation logic pipeline.

### Singleton
- **Java Way**: Enum Singleton or Spring default Scope.
- **Warning**: Ensure statelessness in Spring Singletons.

## 3. Distributed System Patterns

- **Circuit Breaker**: Protect downstream services from cascading failures.
  - *Tool*: Resilience4j / Sentinel.
- **Retry**: For transient failures (Network blips).
  - *Constraint*: Only retry **idempotent** operations.
- **Saga Pattern**: Handling distributed transactions.
  - *Prefer*: Choreography (Events) for simple flows; Orchestration for complex flows.

## 4. Common Anti-Patterns

- **Distributed Monolith**: Microservices sharing a single database.
  - *Fix*: Database-per-service.
- **Chatty Services**: Too many fine-grained calls.
  - *Fix*: Aggregate APIs or BFF (Backend for Frontend).
- **Anemic Domain Model**: Entities are just data holders (Getters/Setters).
  - *Fix*: Move business logic into Entities (DDD).
