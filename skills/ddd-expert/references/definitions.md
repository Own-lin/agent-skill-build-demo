# DDD Definitions & Standards

## Core Building Blocks

### Entity

An object that is not defined by its attributes, but rather by a thread of continuity and its identity.

*   **Must have**: A unique identifier (ID).
*   **Equality**: Based on ID, not attributes.
*   **Mutable**: State can change over time.

### Value Object (VO)

An object that contains attributes but has no conceptual identity. They should be treated as immutable.

*   **No ID**.
*   **Equality**: Based on all attributes.
*   **Immutable**: Once created, cannot be changed. To "change" a value, create a new instance.

### Aggregate

A cluster of associated objects that we treat as a unit for the purpose of data changes.

*   **Aggregate Root**: The only member of the Aggregate that outside objects are allowed to hold references to.
*   **Transaction Boundary**: Changes within an aggregate must be consistent within a single transaction.

### Repository

A mechanism for encapsulating storage, retrieval, and search behavior which emulates a collection of objects.

*   **Interface**: Defined in the Domain Layer.
*   **Implementation**: Defined in the Infrastructure Layer.
*   **Rule**: Repositories should only exist for Aggregate Roots.

### Domain Service

When a significant process or transformation in the domain is not a natural responsibility of an ENTITY or VALUE OBJECT, add an operation to the model as a standalone interface declared as a Service.

*   **Stateless**: Should not hold state.

### Domain Event

Something that happened in the domain that domain experts care about.

*   **Naming**: Past tense (e.g., `OrderPlaced`, `UserRegistered`).
*   **Immutable**.

## Layers (Standard Architecture)

1.  **User Interface / Presentation Layer**: Responsible for showing information to the user and interpreting user commands.
2.  **Application Layer**: Defines the jobs the software is supposed to do and directs the expressive domain objects to work out problems. Thin layer.
3.  **Domain Layer**: Responsible for representing concepts of the business, information about the business situation, and business rules. State is reflected here.
4.  **Infrastructure Layer**: Provides generic technical capabilities that support the higher layers (persistence, messaging, etc.).
