# 实体 (Entity)

## 1. 能力概述
实体是领域模型的核心构建块，代表了具有唯一标识且生命周期延续的业务对象。与值对象不同，实体的状态可以随时间改变，但其标识（Identity）始终保持不变。

*   **所属限界上下文**：特定业务上下文（如订单上下文中的 `Order`，用户上下文中的 `User`）。
*   **DDD构建块类型**：Entity。

## 2. 职责与行为
*   **标识管理**：必须拥有全局唯一的标识符（ID），用于区分不同的实体实例。
*   **状态维护**：维护内部属性的一致性，防止非法状态的产生。
*   **行为封装**：封装与自身状态紧密相关的业务逻辑（充血模型），而非仅仅作为数据的容器（贫血模型）。

## 3. 不变性规则 (Invariants)
*   **唯一性**：ID 一旦分配，在整个生命周期内不可变更。
*   **自洽性**：实体的内部状态变更必须满足业务规则（例如：`Order` 状态为 `PAID` 时，必须包含至少一个 `OrderItem`）。

## 4. 设计考量 (Design Principles)
*   **面向对象 (Encapsulation)**：属性应设为 `private`，通过具有业务语义的方法（如 `changeAddress()` 而非 `setAddress()`）暴露行为。
*   **单一职责 (SRP)**：实体只负责维护自身的业务规则，不应包含跨聚合的逻辑或基础设施代码（如数据库访问）。
*   **标识生成**：
    *   **UUID/Snowflake**：应用层生成，支持高并发，持久化前即可获知 ID。
    *   **DB 自增**：依赖数据库，持久化后才获知 ID，不推荐用于核心领域对象。

## 5. 协作与依赖
*   **协作**：实体可以包含值对象，也可以通过 ID 引用其他聚合根。
*   **依赖**：实体应尽量不依赖外部服务或仓储接口，保持纯净（POJO）。

## 6. 代码示例 (Java)

```java
// 标识接口
public interface Entity<ID> {
    ID getId();
}

public class Order implements Entity<OrderId> {
    private final OrderId id; // 唯一标识，不可变
    private OrderStatus status;
    private Address shippingAddress; // 值对象组合
    private List<OrderItem> items;

    // 构造函数：确保创建时即满足不变量
    public Order(OrderId id, Address address) {
        if (id == null) throw new IllegalArgumentException("Order ID cannot be null");
        this.id = id;
        this.shippingAddress = address;
        this.status = OrderStatus.CREATED;
        this.items = new ArrayList<>();
    }

    // 业务行为：发货
    public void ship() {
        if (this.status != OrderStatus.PAID) {
            throw new IllegalStateException("Only paid orders can be shipped");
        }
        this.status = OrderStatus.SHIPPED;
    }

    // 业务行为：修改地址
    public void changeAddress(Address newAddress) {
        if (this.status == OrderStatus.SHIPPED) {
            throw new IllegalStateException("Cannot change address after shipping");
        }
        this.shippingAddress = newAddress;
    }

    @Override
    public OrderId getId() {
        return id;
    }

    // 基于 ID 实现 equals 和 hashCode
    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        Order order = (Order) o;
        return Objects.equals(id, order.id);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }
}
```
