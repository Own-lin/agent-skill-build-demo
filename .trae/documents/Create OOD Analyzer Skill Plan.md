# Object-Oriented Design Analyzer Skill Creation Plan

I will create a skill named `ood-analyzer` designed to perform in-depth Object-Oriented Design (OOD) analysis on software projects.

## 1. Skill Structure
The skill will be located at `skills/ood-analyzer/` and will follow the `skill-creator` best practices (Progressive Disclosure):

```
skills/ood-analyzer/
├── SKILL.md                          # Main entry point and dispatcher
└── references/                       # Specialized knowledge modules
    ├── solid-principles.md           # SOLID principles analysis guide
    ├── design-patterns.md            # Design patterns identification and evaluation
    ├── maintainability.md            # Extensibility and maintainability assessment
    └── core-process.md               # Core business process extraction and visualization
```

## 2. Implementation Details

### 2.1 `SKILL.md` (The Router)
*   **Frontmatter**:
    *   `name`: ood-analyzer
    *   `description`: An expert Object-Oriented Design analyzer that evaluates projects for SOLID compliance, design patterns usage, maintainability, and core process logic. Use when you need to assess code quality, identify architectural bottlenecks, or visualize core workflows.
*   **Body**:
    *   A concise dispatcher that analyzes the user's intent and directs them to the appropriate reference file.
    *   e.g., "If the user asks about SOLID principles, see `references/solid-principles.md`."

### 2.2 Reference Files (The Knowledge)
*   **`solid-principles.md`**: Detailed guide on analyzing SRP, OCP, LSP, ISP, and DIP compliance. Includes instructions for identifying violations and suggesting fixes.
*   **`design-patterns.md`**: Guide for detecting common patterns (Factory, Strategy, Observer, etc.) and evaluating their effectiveness.
*   **`maintainability.md`**: Instructions for assessing modularity, coupling, interface design, test coverage, and readability.
*   **`core-process.md`**: Methodology for extracting business logic and generating Mermaid/PlantUML diagrams.

## 3. Execution Steps
1.  **Create Directory Structure**: Manually create the folders since the initialization script failed.
2.  **Write `SKILL.md`**: Implement the routing logic.
3.  **Write Reference Files**: Populate the detailed knowledge based on the user's requirements.
4.  **Validate**: Verify the skill structure and content.

## 4. Constraint Checklist
*   [x] Name: `ood-analyzer`
*   [x] Role: OOD Analyst
*   [x] Output: Neutral, objective, fact-based analysis.
*   [x] Format: Markdown reports with Mermaid diagrams.
*   [x] Content: SOLID, Design Patterns, Maintainability, Core Processes.
