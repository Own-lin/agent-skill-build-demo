# DDD Agent Skill System Design & Implementation Plan

This plan outlines the design and implementation of a modular Agent Skill system to support Domain-Driven Design (DDD) in enterprise projects. The system consists of four specialized skills, each addressing a specific phase of the software development lifecycle.

## 1. System Architecture Design
We will build a modular system where each capability is encapsulated as an independent Agent Skill.
*   **Architecture Pattern**: Hub-and-Spoke (Centralized Knowledge Base with Specialized Skills).
*   **Technology**: Markdown-based `SKILL.md` definition files (compatible with Trae/Claude), Python scripts for automation tasks, and shared reference documents.

### Proposed Modules (Skills)
1.  **`ddd-coding-guide`** (Newcomer Guidance): Focuses on real-time education and code generation.
2.  **`ddd-code-reviewer`** (Automated Review): Focuses on compliance, consistency, and anti-pattern detection.
3.  **`ddd-strategic-analyzer`** (Strategic Design): Focuses on architecture, Bounded Contexts, and Context Maps.
4.  **`ddd-product-advisor`** (Business Alignment): Focuses on Ubiquitous Language and Requirement-to-Model translation.

## 2. Implementation Steps

### Phase 1: Infrastructure & Shared Knowledge
*   **Task 1.1**: Create a shared `references/ddd-knowledge` directory containing standard DDD definitions (Entities, Aggregates, Repositories, etc.) to ensure consistency across all skills.
*   **Task 1.2**: Create the System Architecture Document (`DDD_SYSTEM_ARCH.md`) describing how these skills interact.

### Phase 2: Skill Development
We will implement each skill using the `skill-creator` standard.

#### 2.1 Newcomer Coding Guidance Skill (`ddd-coding-guide`)
*   **Goal**: Assist developers in writing DDD-compliant code.
*   **Implementation**:
    *   `SKILL.md`: Prompts for explaining concepts and generating boilerplate (e.g., "Create an Aggregate Root for User").
    *   `references/best-practices.md`: Concrete examples of "Good vs. Bad" code.

#### 2.2 Code Commit Automated Review Skill (`ddd-code-reviewer`)
*   **Goal**: Audit code before submission.
*   **Implementation**:
    *   `SKILL.md`: Checklist-based review logic (Layer isolation, Repository interface separation, etc.).
    *   `scripts/check_structure.py`: A Python script to validate package structure (e.g., ensuring `domain` layer doesn't depend on `infrastructure`).
    *   **Output**: Structured Review Report (Markdown/JSON).

#### 2.3 Project Strategic Design Analysis Skill (`ddd-strategic-analyzer`)
*   **Goal**: Analyze architecture and context boundaries.
*   **Implementation**:
    *   `SKILL.md`: Instructions to parse project structure and documentation.
    *   **Feature**: Capability to generate Mermaid.js code for Context Maps.

#### 2.4 Project Product & Business Design Opinion Skill (`ddd-product-advisor`)
*   **Goal**: Bridge the gap between business requirements and domain models.
*   **Implementation**:
    *   `SKILL.md`: Workflows for "Event Storming" simulation and User Story analysis.
    *   **Output**: Business Design Opinion Document.

### Phase 3: Testing & Documentation
*   **Task 3.1**: Create Test Cases (`tests/`) for each skill (e.g., a sample "bad" code snippet to test the Reviewer).
*   **Task 3.2**: Generate User Manual & Integration Guide (how to use in IDE/CI).

## 3. Deliverables
1.  **Source Code**: `skills/` directory containing the 4 new skills.
2.  **Documentation**: Architecture Doc, API/Usage Specs, Integration Guide.
3.  **Verification**: Test reports demonstrating the skills in action.
