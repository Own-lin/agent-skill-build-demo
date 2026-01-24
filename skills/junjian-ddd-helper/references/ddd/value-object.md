# 值对象 (Value Object)

## 1. 能力概述
值对象是用于描述领域中某种特征或属性的对象，它没有唯一标识，仅由其属性值定义。值对象通常是不可变的（Immutable），任何修改都会产生一个新的值对象实例。

*   **所属限界上下文**：通用或特定业务上下文（如 `Money`, `Color`, `Address`）。
*   **DDD构建块类型**：Value Object。

## 2. 职责与行为
*   **描述特征**：作为实体属性的类型，提供更丰富的语义（如使用 `Email` 对象而非 `String`）。
*   **不可变性**：一旦创建，其内部状态不可更改。
*   **无副作用计算**：提供计算方法（如 `money.add(anotherMoney)`），返回新实例而不修改自身。
*   **自验证**：在构造时验证数据的格式和有效性（如 `Email` 必须包含 `@`）。

## 3. 设计考量 (Design Principles)
*   **不可变性 (Immutability)**：确保线程安全，且可以被安全地共享和缓存。
*   **相等性 (Equality)**：必须重写 `equals()` 和 `hashCode()`，基于所有属性值判断相等。
*   **高内聚 (Cohesion)**：将相关属性（如 `Currency` 和 `Amount`）和逻辑封装在一起，避免散落在各处。

## 4. 协作与依赖
*   **组合**：通常被实体或其他值对象引用。
*   **依赖**：不依赖任何外部服务或基础设施。

## 5. 代码示例 (Java)

```java
@Embeddable // JPA 嵌入标记
public class Money {
    private final BigDecimal amount;
    private final String currency;

    // 构造函数私有化或受保护，通过静态工厂方法创建
    protected Money() { this.amount = BigDecimal.ZERO; this.currency = "USD"; } // For JPA

    public Money(BigDecimal amount, String currency) {
        if (amount == null || amount.compareTo(BigDecimal.ZERO) < 0) {
            throw new IllegalArgumentException("Amount must be non-negative");
        }
        this.amount = amount;
        this.currency = currency;
    }

    public static Money of(double amount, String currency) {
        return new Money(BigDecimal.valueOf(amount), currency);
    }

    // 无副作用行为：相加
    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch");
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    // 基于属性实现 equals
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Money money = (Money) o;
        return Objects.equals(amount, money.amount) &&
               Objects.equals(currency, money.currency);
    }

    @Override
    public int hashCode() {
        return Objects.hash(amount, currency);
    }
}
```
