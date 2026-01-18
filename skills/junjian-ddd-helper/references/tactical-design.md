# 战术设计 (Tactical Design)

战术设计是 DDD 落地代码层面的关键，它提供了一套构建领域模型的标准组件和模式。

## 1. 核心构建块

### 1.1 实体 (Entity)
*   **定义**：拥有唯一标识符（ID）且具有生命周期的对象。
*   **特征**：
    *   **可变性**：状态可以随时间变化。
    *   **标识一致性**：只要 ID 相同，就是同一个对象，即使属性全变了。
*   **最佳实践**：
    *   ID 生成策略（UUID, 雪花算法, 数据库自增）应在基础设施层实现，但接口定义在领域层。
    *   避免“贫血模型”，实体应包含业务行为（如 `order.confirm()` 而非 `order.setStatus(CONFIRMED)`）。

### 1.2 值对象 (Value Object)
*   **定义**：没有唯一标识，仅由属性值定义的对象。
*   **特征**：
    *   **不可变性 (Immutable)**：一旦创建，属性不可修改。修改意味着创建一个新的值对象。
    *   **属性相等性**：所有属性相同，则视为相等。
*   **使用场景**：金额 (Money)、地址 (Address)、颜色 (Color)、坐标 (Location)。
*   **优势**：线程安全，逻辑自洽，无副作用。

### 1.3 聚合 (Aggregate) & 聚合根 (Aggregate Root)
*   **定义**：一组相关对象的集合，作为数据修改的**一致性边界**。
*   **聚合根**：
    *   聚合中唯一的入口点。外部对象只能引用聚合根，不能直接引用聚合内部的实体。
    *   **职责**：维护聚合内部的业务规则（不变量 Invariant）。
*   **设计原则**：
    *   **小聚合**：保持聚合尽可能小，提高并发能力。
    *   **ID 引用**：聚合之间通过 ID 关联，而非对象引用（避免深层嵌套加载）。
    *   **最终一致性**：跨聚合的业务规则通过**领域事件**实现最终一致性，而非强事务。

### 1.4 领域服务 (Domain Service)
*   **定义**：封装不属于任何单一实体或值对象的领域逻辑。
*   **使用场景**：
    *   涉及多个聚合的业务逻辑（如“转账”涉及两个账户）。
    *   需要调用外部服务但属于核心业务的逻辑（如“计算汇率”）。
*   **特征**：无状态 (Stateless)。

### 1.5 仓储 (Repository)
*   **定义**：模拟一个对象集合，负责聚合的持久化和检索。
*   **原则**：
    *   **只为聚合根设计仓储**：非聚合根实体不应有独立的仓储。
    *   **接口与实现分离**：接口定义在领域层（面向集合），实现定义在基础设施层（面向数据库）。

### 1.6 工厂 (Factory)
*   **定义**：负责创建复杂的领域对象或聚合。
*   **作用**：封装复杂的创建逻辑，保证创建出的对象处于有效状态（满足不变量）。

---

## 2. 应用服务 (Application Services)

应用服务是应用层（Application Layer）的核心组件，它是外界（API、UI）与领域层之间的桥梁。

### 2.1 职责与定位
*   **协调者 (Orchestrator)**：它不包含任何业务规则逻辑，只负责**编排**领域对象来完成用例。
*   **外观 (Facade)**：为外部世界提供统一的接口。

### 2.2 核心功能
1.  **DTO 转换**：将输入的 DTO 转换为领域对象所需的参数。
2.  **事务管理**：控制数据库事务的边界（开启、提交、回滚）。通常一个用例对应一个事务。
3.  **权限控制**：检查当前用户是否有权执行该操作。
4.  **调用领域层**：
    *   从仓储加载聚合。
    *   调用聚合根的业务方法。
    *   调用领域服务。
5.  **发布事件**：虽然聚合内部也可以发布，但应用服务层也可以负责发布某些应用级别的事件。

### 2.3 代码模式示例 (Java)

```java
@Service
public class OrderApplicationService {

    private final OrderRepository orderRepo;
    private final PaymentService paymentService; // 领域服务

    @Transactional // 事务边界
    public void createOrder(CreateOrderCommand cmd) {
        // 1. 准备数据 (DTO -> VO)
        Address shippingAddress = new Address(cmd.getStreet(), cmd.getCity());
        
        // 2. 调用领域层 (Factory / Aggregate)
        Order order = OrderFactory.create(cmd.getUserId(), shippingAddress);
        
        // 3. 执行业务逻辑
        order.addItem(cmd.getProductId(), cmd.getQuantity());
        
        // 4. 持久化
        orderRepo.save(order);
        
        // 5. (可选) 编排其他领域服务
        // paymentService.initiatePayment(order);
    }
}
```

### 2.4 应用服务 vs 领域服务
*   **应用服务**：关注“做什么” (What)，处理事务、安全、输入输出。**无业务逻辑**。
*   **领域服务**：关注“怎么做” (How)，处理核心业务规则、计算。**纯粹的业务逻辑**。
