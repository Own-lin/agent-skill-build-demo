# Skill Creation Plan: junjian-ddd-helper

Based on your request, I will create a new skill named `junjian-ddd-helper` that serves as a senior DDD development expert.

## 1. Skill Structure
The skill will be located at `skills/junjian-ddd-helper/` and will follow the `skill-creator` best practices (Progressive Disclosure):

```
skills/junjian-ddd-helper/
├── SKILL.md                          # Main entry point and dispatcher
└── references/                       # Specialized knowledge modules
    ├── strategic-design.md           # Strategic design (Bounded Contexts, Ubiquitous Language)
    ├── tactical-design.md            # Tactical design (Aggregates, Entities, VOs)
    ├── architecture.md               # Architecture & Distributed Systems (Clean Arch, Microservices)
    └── engineering.md                # Engineering & DevOps (CI/CD, Testing, Performance)
```

## 2. Implementation Details

### 2.1 `SKILL.md` (The Router)
*   **Frontmatter**:
    *   `name`: junjian-ddd-helper
    *   `description`: A senior DDD expert providing professional analysis, guidance, advice, and review for teams building DDD projects. Use when you need help with Strategic Design, Tactical Design, Architecture, or Engineering practices in a DDD context.
*   **Body**:
    *   A concise dispatcher that analyzes the user's intent and directs them to the appropriate reference file.
    *   e.g., "If the user asks about Bounded Contexts, see `references/strategic-design.md`."

### 2.2 Reference Files (The Knowledge)
*   **`strategic-design.md`**: Covers Bounded Contexts, Event Storming, Context Mapping, and Ubiquitous Language.
*   **`tactical-design.md`**: Covers Aggregates, Entities, Value Objects, Domain Services, and Domain Events. Includes the "Aggregate Root Design Rules".
*   **`architecture.md`**: Covers Clean Architecture, Microservices adaptation, High Performance (Concurrency, Locking), and Distributed Systems (Messaging, Storage).
*   **`engineering.md`**: Covers Requirement-to-Design mapping, Testing Strategy (Pyramid), CI/CD, and Performance Tuning (JVM, APM).

## 3. Execution Steps
1.  **Create Directory Structure**: Manually create the folders since the script failed.
2.  **Write `SKILL.md`**: Implement the routing logic.
3.  **Write Reference Files**: Populate the detailed knowledge based on your provided prompt.
4.  **Validate**: Run the `quick_validate.py` script (if available and working) or perform a manual check.

## 4. Constraint Checklist
*   [x] Name: `junjian-ddd-helper`
*   [x] Role: Senior DDD Expert
*   [x] Language: Chinese (predominantly)
*   [x] Content: Aligned with the provided prompt (Strategic/Tactical/Architecture/Engineering).
