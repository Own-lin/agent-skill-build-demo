# Future-Proofing & Change Analysis

This module guides you in evaluating the system's ability to adapt to future changes without over-engineering.

## 1. Identify Potential Change Hotspots
Analyze the project context to identify volatile areas. Look for:
*   **Business Rules**: Logic that depends on regulations, market trends, or user tiering.
*   **External Dependencies**: Third-party APIs, libraries, or hardware drivers that might be replaced.
*   **User Interface**: Screens likely to undergo redesigns or flow changes.
*   **Data Storage**: Potential shifts in database technology (e.g., SQL to NoSQL) or schema evolution.

**Output List**:
*   **ID**: Change identifier (e.g., C-01)
*   **Description**: What might change?
*   **Likelihood**: High/Medium/Low based on domain knowledge.

## 2. Impact Assessment
For each hotspot, evaluate the cost of change if it happened *today* with the *current design*.

*   **Scope**:
    *   **Files**: Estimated count.
    *   **Layers**: Does it pierce through UI, Logic, and DB layers?
*   **Complexity Metrics**:
    *   **LOC Estimate**: Rough lines of code to modify.
    *   **Regression Risk**: High if no tests exist or coupling is tight.

## 3. Improvement Proposals (Refactoring)
For **High Impact + High Likelihood** items, propose design improvements.

*   **Strategies**:
    *   **Abstraction**: Introduce an Interface/Adapter to isolate the dependency (e.g., for 3rd party APIs).
    *   **Strategy Pattern**: For varying business rules.
    *   **Configuration**: Move hardcoded logic to config files or DB.
    *   **Plugins**: For adding features without touching core code.

*   **Feasibility Check**:
    *   Is the solution standard? (e.g., using a known Design Pattern).
    *   Does it introduce "Magic"? (Avoid overly complex reflection/metaprogramming).

## 4. Cost-Benefit & Complexity Analysis (Avoid Over-Engineering)
Compare the **Current Design** vs. **Proposed Design**.

| Metric | Current Design (Status Quo) | Proposed Design (Refactored) |
| :--- | :--- | :--- |
| **Change Cost** | High (Ripple effect) | Low (Localized) |
| **Code Complexity** | Low (Simple, direct calls) | Medium (Indirection, Interfaces) |
| **Maintenance** | Harder over time | Easier over time |
| **Initial Effort** | None | Medium (Implementation cost) |

**Decision Rule**:
*   If Change Likelihood is **Low**, stick with **Current Design** (YAGNI).
*   If Change Likelihood is **High** AND Change Cost is **High**, adopt **Proposed Design**.

## 5. Output Template (JSON/Markdown)

```markdown
## Future-Proofing Analysis Report

### 1. Potential Change Points
| ID | Description | Likelihood | Current Impact |
| :--- | :--- | :--- | :--- |
| C-01 | Switch Payment Provider | High | High (Direct coupling in OrderService) |

### 2. Deep Dive: [C-01] Switch Payment Provider
*   **Current State**: `OrderService` directly instantiates `StripeSDK`.
*   **Impact**: Modifying `OrderService` requires re-testing core order logic.
*   **Proposed Solution**: Introduce `PaymentGateway` interface. Implement `StripeAdapter`.
*   **Complexity Analysis**:
    *   *Added*: 1 Interface, 1 Adapter class.
    *   *Removed*: Hard dependency in Service.
    *   *Verdict*: **Recommended**. High ROI.
```
