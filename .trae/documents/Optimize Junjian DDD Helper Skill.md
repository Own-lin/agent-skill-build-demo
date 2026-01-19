# DDD Skill Optimization Plan

I will optimize the `junjian-ddd-helper` skill to meet the user's detailed requirements for a comprehensive, professional DDD guide. The optimization will focus on the `references` directory, specifically `architecture.md`, `tactical-design.md`, and a new `boundary-judgment.md`.

## 1. Analysis & Structure Strategy

The user wants to enhance the existing `junjian-ddd-helper` skill with deeper DDD knowledge, specifically in:
1.  **Architecture**: Detailed responsibilities, principles, and interactions for Domain, Application, and Infrastructure layers.
2.  **Tactical Design**: Expanded coverage of Entities, VOs, Aggregates, Domain Services, Repositories, Factories, and **newly added Application Services**.
3.  **Boundary Judgment**: A completely new section defining boundaries (Aggregate Root, App Service vs Domain Service, Domain Method vs Domain Service).

## 2. Implementation Steps

### Step 2.1: Optimize `references/architecture.md`
*   **Goal**: Refine layer definitions and interactions.
*   **Content**:
    *   **Domain Layer**: Pure business logic, no infrastructure dependencies. Define Entities, VOs, Aggregates, Repository Interfaces.
    *   **Application Layer**: Use case orchestration, transaction management, security, coordination. *No business rules here*.
    *   **Infrastructure Layer**: Implementation details (DB, MQ, External APIs). Adapters for Repository Interfaces.
    *   **Interaction**: Dependency Inversion Principle (DIP).

### Step 2.2: Optimize `references/tactical-design.md`
*   **Goal**: Expand tactical patterns and add Application Services.
*   **Content**:
    *   **Entities**: ID, Lifecycle, Mutable.
    *   **Value Objects**: Immutable, Attribute-based equality, Side-effect free behavior.
    *   **Aggregates**: Consistency boundary, Root Entity, Invariants.
    *   **Domain Services**: Stateless, Cross-aggregate logic.
    *   **Repositories**: Collection-oriented interface, Aggregate root access only.
    *   **Factories**: Complex object creation.
    *   **NEW: Application Services**:
        *   Role: Facade, Orchestrator.
        *   Responsibilities: DTO mapping, Transaction, Security.
        *   Example: `OrderApplicationService` orchestrating `Order` creation and `Payment` processing.

### Step 2.3: Create `references/boundary-judgment.md`
*   **Goal**: New capability for distinguishing boundaries.
*   **Content**:
    *   **Aggregate Root Boundaries**: Transaction consistency, ID reference rule.
    *   **App Service vs Domain Service**: "What" (App) vs "How" (Domain). Orchestration vs Business Rule.
    *   **Domain Method vs Domain Service**: "My behavior" (Entity) vs "Interaction behavior" (Service).
    *   **Bounded Contexts**: Linguistic boundaries.

### Step 2.4: Update `SKILL.md`
*   **Goal**: Register the new `boundary-judgment` module.
*   **Content**: Add a new section in the Router for "Boundary Judgment (Boundary Analysis)".

### Step 2.5: Verify & Clean
*   Ensure all content aligns with standard DDD literature (Evans, Vernon).
*   Check file links.

## 3. Execution Order
1.  Read existing files to preserve context.
2.  Rewrite `references/architecture.md`.
3.  Rewrite `references/tactical-design.md`.
4.  Create `references/boundary-judgment.md`.
5.  Update `SKILL.md`.
