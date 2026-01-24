I will refactor the `junjian-ddd-helper` skill to consolidate and organize all DDD-related content into a granular, link-referenced structure.

### 1. File Restructuring (Split & Move)
I will split the existing 5 large markdown files into smaller, concept-focused files in `skills/junjian-ddd-helper/references/ddd/`:

**From `tactical-design.md` & `architecture.md` (Tactical & Core):**
- `entity.md`: Entity definition and characteristics.
- `value-object.md`: VO definition and immutability.
- `aggregate-root.md`: Aggregate design rules and consistency.
- `domain-service.md`: When to use Domain Services.
- `factory.md`: Object creation patterns.
- `repository.md`: Repository pattern and persistence.
- `domain-event.md`: Event definitions and distribution patterns (merged from multiple files).
- `application-service.md`: Application layer responsibilities (from Tactical).

**From `strategic-design.md` (Strategic):**
- `bounded-context.md`: Context boundaries and microservice granularity.
- `ubiquitous-language.md`: Building a shared language.
- `context-mapping.md`: Relationships between contexts (ACL, Shared Kernel).

**From `architecture.md` (Architecture):**
- `layered-architecture.md`: Classic 4-layer architecture.
- `clean-architecture.md`: DDD with Clean Architecture.
- `cqrs.md`: Command Query Responsibility Segregation.
- `microservices-integration.md`: Microservices adaptation and distributed communication.

**From `boundary-judgment.md` & `engineering.md` (Practices):**
- `boundary-analysis.md`: (Renamed) How to judge boundaries for Aggregates, Services, and Contexts.
- `engineering-practices.md`: (Renamed) CI/CD, Testing, and Performance tuning.

### 2. Update `SKILL.md`
I will rewrite `SKILL.md` to feature a unified **"Domain-Driven Design (DDD)"** section with clear categories:
- **Core Concepts**: Linking to Entity, VO, Aggregate, etc.
- **Strategic Design**: Linking to Bounded Context, Ubiquitous Language, etc.
- **Architecture Patterns**: Linking to Layered Arch, Clean Arch, CQRS, etc.
- **Practical Guide**: Linking to Boundary Analysis and Engineering Practices.

This ensures every DDD concept has a specific, direct reference link as requested (e.g., `references/ddd/aggregate-root.md`).