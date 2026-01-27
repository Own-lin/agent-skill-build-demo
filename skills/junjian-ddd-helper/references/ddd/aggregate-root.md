# 聚合与聚合根 (Aggregate & Aggregate Root)

## 1. 能力概述
聚合是一组相关对象的集合（包含实体和值对象），它们被视为一个修改数据的单元。聚合根是聚合中唯一的入口点，负责维护聚合内部的一致性。

*   **所属限界上下文**：特定业务上下文。
*   **DDD构建块类型**：Aggregate。

## 2. 职责与行为
*   **一致性边界**：确保在任何时刻，聚合内部的业务规则都得到满足。
*   **访问控制**：外部对象只能引用聚合根，不能直接访问聚合内部的实体。
*   **生命周期管理**：聚合根的删除通常意味着聚合内部所有对象的级联删除。

## 3. 不变性规则 (Invariants)
*   **事务一致性**：对聚合的修改必须在一个事务中完成。
*   **引用规则**：聚合之间只能通过 **ID** 进行引用，严禁对象直接引用。

## 4. 设计考量 (Design Principles)
*   **小聚合原则**：为了性能和并发，聚合应尽可能小。
*   **最终一致性**：跨聚合的操作应通过**领域事件**实现最终一致性，而非强事务。
*   **封装 (Encapsulation)**：聚合根充当 Facade，隐藏内部复杂的对象图结构。

## 5. 协作与依赖
*   **协作**：通过发布领域事件与其他聚合协作。
*   **依赖**：不直接依赖仓储接口，但工厂方法可能需要调用仓储检查唯一性。

## 6. 代码示例 (Java)

```java
public class OrderAggregate implements Entity<OrderId> {
    private final OrderId id;
    private List<OrderItem> items; // 内部实体，外部不可直接访问
    private Money totalAmount;

    // 业务行为：添加商品
    // 维护不变量：总金额必须等于所有商品项之和
    public void addItem(Product product, int quantity) {
        OrderItem item = new OrderItem(product.getId(), product.getPrice(), quantity);
        this.items.add(item);
        recalculateTotal(); // 立即维护一致性
    }

    private void recalculateTotal() {
        this.totalAmount = items.stream()
            .map(OrderItem::subtotal)
            .reduce(Money.zero("USD"), Money::add);
    }
    
    // 只能通过 ID 引用其他聚合 (Customer)
    private CustomerId customerId; 
}
```
