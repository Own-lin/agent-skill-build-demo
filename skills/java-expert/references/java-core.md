# Java Core: Code Review & Refactoring Guide

Use this guide when reviewing Java code or suggesting refactorings. Focus on correctness, performance, and modern practices.

## 1. Concurrency & Thread Safety
**Check for:**
- **Race Conditions**: `check-then-act` operations on non-atomic variables.
  - *Fix*: Use `AtomicReference`, `synchronized`, or `computeIfAbsent`.
- **ThreadLocal Leaks**: `ThreadLocal` usage without `try-finally { remove(); }`.
  - *Fix*: Ensure cleanup or use `TransmittableThreadLocal` for thread pools.
- **Thread Safety of SimpleDateFormat**: It is not thread-safe.
  - *Fix*: Use `DateTimeFormatter` (Java 8+) or `FastDateFormat`.
- **Improper Locking**: Locking on `String` literals or boxed primitives.
  - *Fix*: Lock on `private final Object lock = new Object();`.
- **ExecutorService Cleanup**: Not shutting down thread pools.
  - *Fix*: Use `try-with-resources` or proper shutdown hooks.

## 2. Resource Management
**Check for:**
- **Unclosed Resources**: Streams, Connections, Files.
  - *Fix*: strict use of `try-with-resources`.
- **Memory Leaks**: Static collections (Maps/Lists) growing indefinitely.
  - *Fix*: Use WeakReferences or eviction policies (e.g., Caffeine cache).

## 3. Modern Java Practices (Java 8-21)
**Refactoring Opportunities:**
- **Loops -> Streams**: Replace complex loops with `Stream.filter().map().collect()`.
  - *Note*: Keep loops if performance is critical in hot paths or if stream logic becomes unreadable.
- **Null Checks -> Optional**: Use `Optional.ofNullable().orElse()` chains.
- **Switch -> Switch Expressions**: Use arrow syntax `case ->` (Java 14+).
- **Data Classes -> Records**: Use `record` for DTOs/VOs (Java 16+).
- **Text Blocks**: Use `"""` for JSON/SQL strings (Java 15+).

## 4. Exception Handling
**Anti-patterns to reject:**
- **Swallowing Exceptions**: `catch (Exception e) { e.printStackTrace(); }` or empty catch.
  - *Fix*: Log with error level and context, or rethrow wrapped in unchecked exception.
- **Catching Generic Exception**: `catch (Exception e)`.
  - *Fix*: Catch specific exceptions.
- **Log and Throw**: Doing both creates duplicate logs.
  - *Fix*: Either log and handle, OR throw.

## 5. Common Performance Issues
- **String Concatenation in Loops**: Using `+` in loops.
  - *Fix*: Use `StringBuilder`.
- **Boxing/Unboxing**: Unnecessary conversion between `int` and `Integer`.
- **Stream.parallel()**: Misuse on small collections or IO-bound tasks.
  - *Fix*: Default to sequential streams unless profiled.
