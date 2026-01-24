# 领域事件 (Domain Event)

## 1. 能力概述
领域事件是领域中发生的、具有业务意义的事情的记录。它不仅是一种解耦机制，更是业务流程的显式表达。

*   **所属限界上下文**：特定业务上下文（发布方）。
*   **DDD构建块类型**：Domain Event。

## 2. 职责与行为
*   **记录事实**：不可变地记录“发生了什么”（Past Tense）。
*   **传递消息**：在聚合之间、上下文之间传递业务数据。
*   **触发副作用**：驱动后续的业务流程（如：订单已支付 -> 触发发货）。

## 3. 设计考量 (Design Principles)
*   **不可变性 (Immutability)**：事件一旦发布，不可修改。
*   **命名规范**：使用动词过去式（如 `OrderCreated`, `PaymentFailed`）。
*   **解耦 (Decoupling)**：发布者不需要知道谁在订阅事件（Observer Pattern）。
*   **最终一致性**：通过事件驱动实现跨聚合、跨服务的最终一致性（BASE理论）。

## 4. 数据结构
*   **唯一标识**：事件ID。
*   **发生时间**：Timestamp。
*   **事件源**：Aggregate ID。
*   **负载数据**：相关的业务数据快照。

## 5. 代码示例 (Java)

```java
// 基础事件接口
public interface DomainEvent {
    Instant occurredOn();
}

// 具体事件：订单已创建
public class OrderCreated implements DomainEvent {
    private final OrderId orderId;
    private final CustomerId customerId;
    private final Money totalAmount;
    private final Instant occurredOn;

    public OrderCreated(OrderId orderId, CustomerId customerId, Money totalAmount) {
        this.orderId = orderId;
        this.customerId = customerId;
        this.totalAmount = totalAmount;
        this.occurredOn = Instant.now();
    }

    // Getters...
    // No Setters!
}

// 聚合根发布事件
public class Order extends AggregateRoot {
    public void submit() {
        this.status = OrderStatus.SUBMITTED;
        // 注册事件，稍后由应用服务统一发布
        this.registerEvent(new OrderCreated(this.id, this.customerId, this.totalAmount));
    }
}
```
