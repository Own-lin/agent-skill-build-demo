# DDD Expert Skill Consolidation Plan

This plan consolidates the four previously created independent skills into a single, unified "DDD Expert" skill. The individual capabilities will be migrated into the `references/` directory as specialized modules, complying with the user's request for a unified system.

## 1. Directory Structure
We will create a new skill directory `skills/ddd-expert` with the following structure:
```
skills/ddd-expert/
├── SKILL.md                          # Main entry point and dispatcher
├── references/                       # Specialized knowledge modules
│   ├── coding-guide.md               # Formerly ddd-coding-guide
│   ├── code-reviewer.md              # Formerly ddd-code-reviewer
│   ├── strategic-analyzer.md         # Formerly ddd-strategic-analyzer
│   ├── product-advisor.md            # Formerly ddd-product-advisor
│   └── definitions.md                # Shared DDD definitions
└── scripts/
    └── check_structure.py            # Architecture validation script
```

## 2. Migration Steps

### Step 2.1: Create New Structure
*   Create directories: `skills/ddd-expert/references` and `skills/ddd-expert/scripts`.

### Step 2.2: Migrate Content
*   **Coding Guide**: Move content from `skills/ddd-coding-guide/SKILL.md` to `skills/ddd-expert/references/coding-guide.md`.
*   **Code Reviewer**: Move content from `skills/ddd-code-reviewer/SKILL.md` to `skills/ddd-expert/references/code-reviewer.md`.
*   **Strategic Analyzer**: Move content from `skills/ddd-strategic-analyzer/SKILL.md` to `skills/ddd-expert/references/strategic-analyzer.md`.
*   **Product Advisor**: Move content from `skills/ddd-product-advisor/SKILL.md` to `skills/ddd-expert/references/product-advisor.md`.
*   **Definitions**: Move `skills/ddd-framework/references/ddd-definitions.md` to `skills/ddd-expert/references/definitions.md`.
*   **Scripts**: Move `skills/ddd-code-reviewer/scripts/check_structure.py` to `skills/ddd-expert/scripts/check_structure.py`.

### Step 2.3: Create Unified SKILL.md
*   Develop a master `SKILL.md` that acts as a router. It will instruct the Agent to:
    1.  Analyze the user's request.
    2.  Load the specific reference file relevant to the task (e.g., if the user asks for code review, read `references/code-reviewer.md`).

### Step 2.4: Cleanup
*   Delete the obsolete directories: `skills/ddd-coding-guide`, `skills/ddd-code-reviewer`, `skills/ddd-strategic-analyzer`, `skills/ddd-product-advisor`, and `skills/ddd-framework`.

## 3. Verification
*   Verify that the new `SKILL.md` correctly references the moved files.
