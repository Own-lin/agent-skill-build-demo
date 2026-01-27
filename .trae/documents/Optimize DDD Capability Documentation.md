I will optimize and enrich the DDD capability documentation following the structured template requested. This involves rewriting 7 key reference files to ensure they meet DDD, SOLID, and OOD standards.

### 1. Structure Standardization
I will apply the following template to all files:
- **Capability Name**: Clear definition.
- **Context**: Bounded context and layer.
- **DDD Type**: Entity, VO, Aggregate, etc.
- **Responsibilities**: Detailed behaviors.
- **Invariants**: Business rules (for Entities/Aggregates).
- **Collaboration**: Interactions with other blocks.
- **Dependencies**: Required components.
- **Design Principles**: SOLID/OOD justification.
- **Code Example**: Java/Spring implementation.

### 2. File Updates (Detailed Content)

#### `entity.md`
- **Enrichment**: Add lifecycle management, identity generation strategies, and "rich domain model" behaviors vs. "anemic model".
- **Principles**: Emphasize SRP (business logic inside entity) and Encapsulation.

#### `value-object.md`
- **Enrichment**: Detail immutability implementation (final fields, no setters), equality logic (equals/hashCode), and side-effect-free methods.
- **Principles**: Explain how VOs support thread safety and high cohesion.

#### `aggregate-root.md`
- **Enrichment**: Define transaction boundaries, cascading deletes, and ID-only references to other aggregates.
- **Principles**: Focus on Consistency boundaries and Invariant protection.

#### `domain-service.md`
- **Enrichment**: Clarify distinction from Application Services. Use for cross-aggregate logic or external system wrapping.
- **Principles**: Statelessness and interface abstraction (DIP).

#### `repository.md`
- **Enrichment**: interface in Domain Layer vs. implementation in Infrastructure Layer (DIP). Explain collection-oriented vs. persistence-oriented views.
- **Principles**: ISP (specific queries) and DIP.

#### `factory.md`
- **Enrichment**: When to use Constructor vs. Factory Method vs. Factory Class. Handling complex invariant checks during creation.
- **Principles**: OCP (extensible creation logic) and Encapsulation of complexity.

#### `domain-event.md`
- **Enrichment**: Event naming (Past Tense), immutable properties, and the role in eventual consistency.
- **Principles**: Decoupling (Observer pattern) and OCP.

### 3. Execution Order
1.  Rewrite `entity.md`
2.  Rewrite `value-object.md`
3.  Rewrite `aggregate-root.md`
4.  Rewrite `domain-service.md`
5.  Rewrite `repository.md`
6.  Rewrite `factory.md`
7.  Rewrite `domain-event.md`

All files will be updated in place within `skills/junjian-ddd-helper/references/ddd/`.