# Skill-Creator Analysis & Modification Plan

Based on the `skill-creator` principles and the validation check, I will refine the `ddd-expert` skill.

## 1. Validation Analysis
I will first identify why `quick_validate.py` failed (likely dependencies or path issues). I will then manually validate against the core principles:
*   **Conciseness**: Ensure `SKILL.md` is lean and delegates details to references.
*   **Progressive Disclosure**: Verify that the "Router" pattern is correctly implemented.
*   **Structure**: Ensure standard directory layout (`references/`, `scripts/`).

## 2. Proposed Modifications

### 2.1 Refine `SKILL.md`
*   **Action**: Review the frontmatter description to be more comprehensive about *when* to trigger (as per `skill-creator` best practices).
*   **Action**: Ensure the body uses imperative language and clear "When to use X, see Y" patterns.

### 2.2 Standardize Reference Files
*   **Action**: Check `references/*.md` files. Ensure they don't have redundant headers or frontmatter (reference files don't need YAML frontmatter, only `SKILL.md` does).
*   **Action**: Add Table of Contents to longer reference files if they exceed 100 lines (though currently they seem short).

### 2.3 Script Structure
*   **Action**: Verify `scripts/check_structure.py` is executable and properly documented.

## 3. Execution Plan
1.  **Read & Diagnose**: I will read the error output of `quick_validate.py` (if I can capture it) or manually inspect the file structure.
2.  **Edit `SKILL.md`**: Optimize the description and routing instructions.
3.  **Edit References**: Remove any YAML frontmatter from reference files (if I accidentally added it during migration) and clean up formatting.
4.  **Re-validate**: Run `package_skill.py` (dry run) or `quick_validate.py` again to ensure compliance.
