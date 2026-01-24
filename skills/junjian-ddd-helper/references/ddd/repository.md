# 仓储 (Repository)

## 1. 能力概述
仓储提供了一种类似集合的接口来访问聚合根。它屏蔽了底层数据持久化技术（如 SQL, NoSQL）的复杂性，让领域层专注于业务逻辑。

*   **所属限界上下文**：与聚合根一一对应。
*   **DDD构建块类型**：Repository。

## 2. 职责与行为
*   **持久化管理**：提供 `save`, `delete`, `findById` 等方法管理聚合的生命周期。
*   **对象重建**：从数据库读取数据并重建为完整的聚合根对象（包括内部实体）。
*   **规格查询**：支持基于业务规则的查询（Specification Pattern）。

## 3. 设计考量 (Design Principles)
*   **依赖倒置 (DIP)**：仓储**接口**定义在领域层，**实现**类位于基础设施层。领域层不依赖数据库驱动。
*   **聚合根专属**：只有聚合根才拥有仓储。非聚合根实体通过聚合根访问。
*   **面向集合**：接口设计应像操作内存集合一样简单，不暴露 SQL 细节。

## 4. 协作与依赖
*   **协作**：被应用服务调用以加载/保存数据；被领域服务调用以查询数据。
*   **依赖**：实现类依赖具体的 ORM 框架（Hibernate, MyBatis）。

## 5. 代码示例 (Java)

```java
// 领域层接口
public interface OrderRepository {
    void save(Order order);
    Optional<Order> findById(OrderId id);
    List<Order> findByCustomer(CustomerId customerId);
    void delete(Order order);
}

// 基础设施层实现
@Repository
public class JpaOrderRepository implements OrderRepository {
    private final JpaOrderDao dao; // Spring Data JPA

    @Override
    public void save(Order order) {
        // 将领域对象转换为数据实体 (Data Entity) 并保存
        OrderData data = OrderMapper.toData(order);
        dao.save(data);
    }
    // ...
}
```
