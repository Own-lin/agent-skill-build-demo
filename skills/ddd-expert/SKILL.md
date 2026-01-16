---
name: ddd-expert
description: Comprehensive Domain-Driven Design (DDD) expert system for coding guidance, code review, strategic architecture analysis, and product requirement modeling. Use when you need help with: (1) DDD coding patterns and templates, (2) Auditing code for DDD compliance, (3) Designing Bounded Contexts and Context Maps, or (4) Translating business requirements into domain models.
---

# DDD Expert System

## Overview

This skill provides a comprehensive expert system for Domain-Driven Design (DDD). It is modularized into four specialized capabilities:

1.  **Coding Guide**: Real-time help and scaffolding for newcomers.
2.  **Code Reviewer**: Auditing code against DDD patterns.
3.  **Strategic Analyzer**: High-level architecture and Bounded Contexts.
4.  **Product Advisor**: Bridging business requirements to domain models.

## Usage

Analyze the user's intent and refer to the appropriate module below.

### 1. Newcomer Coding Guidance

**When to use**: User asks "How do I write X?", "Explain Entity", or "Give me a template".

**Action**: See [coding-guide.md](references/coding-guide.md) and [definitions.md](references/definitions.md).

### 2. Code Review & Auditing

**When to use**: User provides a code snippet/diff and asks for review, or asks to check for violations.

**Action**: See [code-reviewer.md](references/code-reviewer.md).

**Tools**: Use `scripts/check_structure.py` for directory analysis.

### 3. Strategic Design & Architecture

**When to use**: User asks about "Bounded Contexts", "Context Maps", "Microservices splitting", or "Legacy refactoring".

**Action**: See [strategic-analyzer.md](references/strategic-analyzer.md).

### 4. Product & Business Alignment

**When to use**: User provides "User Stories", "Requirements", or mentions "Event Storming".

**Action**: See [product-advisor.md](references/product-advisor.md).

## Shared Knowledge

-   **Definitions**: See [definitions.md](references/definitions.md) for standard DDD terminology.
