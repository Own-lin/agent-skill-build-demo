# 应用服务 (Application Services)

应用服务是应用层（Application Layer）的核心组件，外界（API、UI）与领域层之间的桥梁。

## 职责与定位
*   **协调者 (Orchestrator)**：它不包含任何业务规则逻辑，只负责**编排**领域对象来完成用例。
*   **外观 (Facade)**：为外部世界提供统一的接口。

## 核心功能
1.  **DTO 转换**：将输入的 DTO 转换为领域对象所需的参数。
2.  **事务管理**：控制数据库事务的边界（开启、提交、回滚）。通常一个用例对应一个事务。
3.  **权限控制**：检查当前用户是否有权执行该操作。
4.  **调用领域层**：
    *   从仓储加载聚合。
    *   调用聚合根的业务方法。
    *   调用领域服务。
5.  **发布事件**：虽然聚合内部也可以发布，但应用服务层也可以负责发布某些应用级别的事件。

## 代码模式示例 (Java)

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

## 应用服务 vs 领域服务
*   **应用服务**：关注“做什么” (What)，处理事务、安全、输入输出。**无业务逻辑**。
*   **领域服务**：关注“怎么做” (How)，处理核心业务规则、计算。**纯粹的业务逻辑**。
