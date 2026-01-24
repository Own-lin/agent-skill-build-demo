# 工厂 (Factory)

## 1. 能力概述
工厂负责封装复杂对象或聚合的创建逻辑。当创建一个对象不仅仅是简单的 `new` 操作，而是涉及复杂的依赖注入、不变量检查或多态实例化时，使用工厂模式。

*   **所属限界上下文**：特定业务上下文。
*   **DDD构建块类型**：Factory。

## 2. 职责与行为
*   **封装复杂性**：隐藏创建细节，如默认值的生成、子实体的初始化。
*   **保证一致性**：确保创建出的对象在返回给调用者之前，已经满足了所有的不变量（Invariants）。

## 3. 设计考量 (Design Principles)
*   **开闭原则 (OCP)**：通过工厂方法或抽象工厂，可以在不修改客户端代码的情况下引入新的实体类型。
*   **分离关注点**：将“构建”与“使用”分离。

## 4. 实现模式
*   **工厂方法**：在聚合根中提供静态方法（如 `Order.create(...)`）。
*   **工厂类**：独立的类（如 `OrderFactory`），适用于创建逻辑需依赖外部服务（如ID生成器）的场景。
*   **Builder模式**：适用于构造参数极多且可选的复杂对象。

## 5. 代码示例 (Java)

```java
public class OrderFactory {
    private final IdentityGenerator idGenerator;

    public OrderFactory(IdentityGenerator idGenerator) {
        this.idGenerator = idGenerator;
    }

    public Order createOrder(CustomerId customerId, List<Product> products) {
        OrderId id = idGenerator.generate();
        Order order = new Order(id, customerId);
        
        // 复杂的初始化逻辑
        for (Product p : products) {
            order.addItem(p, 1);
        }
        
        // 最终检查
        if (!order.isValid()) {
            throw new DomainException("Order creation failed");
        }
        
        return order;
    }
}
```
