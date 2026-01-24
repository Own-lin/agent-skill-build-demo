# 领域服务 (Domain Service)

## 1. 能力概述
当某个业务逻辑不属于任何单一的实体或值对象时，或者涉及多个聚合的协调时，应该将其封装为领域服务。领域服务是无状态的。

*   **所属限界上下文**：特定业务上下文。
*   **DDD构建块类型**：Domain Service。

## 2. 职责与行为
*   **跨聚合逻辑**：处理涉及多个聚合的业务规则（如：从账户A转账到账户B，涉及两个聚合的余额扣减与增加）。
*   **封装外部依赖**：将第三方服务的调用封装为领域概念（如：`ExchangeRateService` 封装外部汇率API）。

## 3. 设计考量 (Design Principles)
*   **无状态 (Stateless)**：领域服务本身不持有状态，只处理逻辑。
*   **接口隔离 (ISP)**：如果服务依赖外部系统，应在领域层定义接口，在基础设施层实现（DIP），以保持领域层的纯净。
*   **避免贫血**：不要把本该属于实体的逻辑剥离到领域服务中，这会导致实体变成贫血模型。仅在逻辑确实无法归属单一实体时使用。

## 4. 协作与依赖
*   **协作**：被应用服务调用，或被其他领域服务调用。
*   **依赖**：可以依赖仓储接口或其他领域服务接口。

## 5. 代码示例 (Java)

```java
// 领域层接口
public interface PaymentService {
    void transfer(Account from, Account to, Money amount);
}

// 领域层实现（如果是纯逻辑）
public class PaymentServiceImpl implements PaymentService {
    @Override
    public void transfer(Account from, Account to, Money amount) {
        // 业务规则检查
        if (!from.getCurrency().equals(to.getCurrency())) {
            throw new BusinessException("Currency mismatch");
        }
        
        // 执行逻辑
        from.debit(amount);
        to.credit(amount);
        
        // 注意：事务控制通常在应用层，不在领域服务层
    }
}
```
