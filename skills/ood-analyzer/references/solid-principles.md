# SOLID Principles Assessment

## Single Responsibility Principle (SRP)
*   **Definition**: A class should have one, and only one, reason to change.
*   **Assessment**: Check if classes are doing too much. For example, a `User` class shouldn't handle both user data and database operations.
*   **Violation Indicators**: Large classes ("God Classes"), methods with side effects, frequent changes to the same class for different reasons.
*   **Analysis Steps**:
    1.  Identify classes with high cyclomatic complexity or high lines of code.
    2.  Review methods to ensure they perform a single task.
    3.  Check for mixed concerns (e.g., business logic mixed with UI or persistence).

## Open/Closed Principle (OCP)
*   **Definition**: Software entities should be open for extension, but closed for modification.
*   **Assessment**: Check if new features can be added without modifying existing code.
*   **Violation Indicators**: Frequent modification of core classes to add new functionality, extensive use of `if/else` or `switch` statements based on types.
*   **Analysis Steps**:
    1.  Look for abstract base classes or interfaces.
    2.  Check if behavior is extended via inheritance or composition rather than modification.
    3.  Identify hard-coded dependencies that prevent extension.

## Liskov Substitution Principle (LSP)
*   **Definition**: Objects of a superclass shall be replaceable with objects of its subclasses without breaking the application.
*   **Assessment**: Check if subclasses behave consistently with their parent classes.
*   **Violation Indicators**: Subclasses throwing `NotImplementedException`, subclasses changing the semantics of the parent methods, "refused bequest".
*   **Analysis Steps**:
    1.  Review inheritance hierarchies.
    2.  Check if overridden methods accept the same input types and return the same output types (or subtypes).
    3.  Ensure invariants of the base class are preserved.

## Interface Segregation Principle (ISP)
*   **Definition**: Clients should not be forced to depend upon interfaces that they do not use.
*   **Assessment**: Check for "fat" interfaces that force implementers to define unused methods.
*   **Violation Indicators**: Classes implementing methods with empty bodies or throwing exceptions, clients depending on large interfaces but using only a fraction of them.
*   **Analysis Steps**:
    1.  Identify large interfaces.
    2.  Check implementation classes for unused methods.
    3.  Suggest splitting large interfaces into smaller, more specific ones.

## Dependency Inversion Principle (DIP)
*   **Definition**: High-level modules should not depend on low-level modules. Both should depend on abstractions.
*   **Assessment**: Check if high-level business logic depends on concrete implementation details (e.g., specific database drivers).
*   **Violation Indicators**: High coupling between layers, difficult unit testing due to hard dependencies, direct instantiation of dependencies (`new ClassName()`) in high-level modules.
*   **Analysis Steps**:
    1.  Check imports/dependencies in high-level modules.
    2.  Verify if dependencies are injected (Dependency Injection) or instantiated directly.
    3.  Ensure abstractions (interfaces/abstract classes) are defined in higher-level layers or separate packages.
