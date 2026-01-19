# 架构与分布式系统 (Architecture & Distributed Systems)

## 1. 经典分层架构 (Layered Architecture)

DDD 的核心在于隔离业务逻辑与技术实现。经典分层架构将系统划分为以下四层：

### 1.1 领域层 (Domain Layer) - 业务核心
*   **职责**：系统的核心，包含所有业务逻辑、业务规则和业务状态。它是“业务的软件表达”。
*   **原则**：
    *   **纯净性**：不依赖任何外部框架、UI、数据库或第三方服务（POJO/POCO）。
    *   **无知性**：不知道自己被谁调用，也不知道数据如何存储。
*   **典型组件**：
    *   实体 (Entity)、值对象 (Value Object)、聚合 (Aggregate)。
    *   领域服务 (Domain Service)。
    *   领域事件 (Domain Event)。
    *   仓储接口 (Repository Interface) - **注意：接口在领域层，实现在基础设施层**。
*   **反模式**：在领域对象中调用数据库API；在领域层引用Spring/Web上下文。

### 1.2 应用层 (Application Layer) - 任务编排
*   **职责**：定义软件要完成的工作（Use Cases）。它不包含业务规则，而是协调领域对象来完成任务。
*   **原则**：
    *   **薄层**：尽量保持轻量，不包含核心业务逻辑。
    *   **编排**：从仓储获取聚合 -> 调用聚合方法执行业务 -> 保存聚合 -> 发布事件。
*   **典型组件**：
    *   应用服务 (Application Service)。
    *   数据传输对象 (DTO)。
    *   事务管理 (@Transactional)。
    *   权限校验 (Security Check)。
*   **协作方式**：接收接口层传入的DTO，转化为领域对象能理解的参数，调用领域层，最后将结果转化为DTO返回。

### 1.3 基础设施层 (Infrastructure Layer) - 技术支撑
*   **职责**：为上层提供通用的技术能力。
*   **原则**：**依赖倒置 (DIP)**。基础设施层依赖领域层（实现领域层定义的接口），而不是领域层依赖基础设施层。
*   **典型组件**：
    *   仓储实现 (Repository Implementation)：基于JPA/MyBatis/JDBC实现。
    *   消息队列适配器：Kafka/RabbitMQ 生产者。
    *   第三方网关：支付SDK、短信SDK。
    *   数据库配置、Redis缓存。

### 1.4 用户接口层 (User Interface / Presentation Layer)
*   **职责**：向用户展示信息并解释用户指令。
*   **典型组件**：Controller (Rest API), GraphQL Resolver, WebSocket Handler.

---

## 2. 架构模式融合

### 2.1 DDD + Clean Architecture (整洁架构)
*   **核心思想**：同心圆结构，依赖只能由外向内。
*   **映射关系**：
    *   Entities (最内层) = 领域层实体/值对象。
    *   Use Cases = 应用层。
    *   Interface Adapters = 基础设施层的适配器/Controller。
    *   Frameworks & Drivers (最外层) = 数据库/Web框架。

### 2.2 微服务适配
*   **粒度原则**：**微服务粒度 ≈ 限界上下文 (Bounded Context)**。
*   **避免陷阱**：
    *   **服务过细**：每个聚合一个服务 -> 导致分布式事务灾难。
    *   **服务过大**：多个上下文混杂 -> 导致“分布式单体”。
*   **交互原则**：
    *   上下文之间通过**ACL (防腐层)** 或 **OHS (开放主机服务)** 交互。
    *   优先使用**领域事件**进行异步解耦，实现最终一致性。

---

## 3. 高性能与分布式设计

### 3.1 高性能并发编程
*   **无锁编程**：在领域层设计时，尽量利用CAS (Compare-And-Swap) 或 乐观锁 (Optimistic Locking, `@Version`) 解决并发冲突，减少数据库悲观锁的使用。
*   **幂等性设计**：领域事件处理和API接口必须支持幂等，以应对分布式环境下的重试。

### 3.2 分布式通信
*   **同步 vs 异步**：
    *   **查询 (Query)**：优先使用 REST/GraphQL 同步调用。
    *   **命令 (Command)**：涉及跨服务变更时，优先使用消息队列 (MQ) 异步通信。
*   **三级事件流架构**：
    1.  **领域事件 (Domain Event)**：聚合内部或上下文内部的业务事实（如 `OrderCreated`）。
    2.  **消息事件 (Integration Event)**：跨上下文传输的精简事件，通过MQ发送。
    3.  **业务事件 (Business Event)**：用于BI分析或审计的完整快照。

### 3.3 存储策略
*   **读写分离 (CQRS)**：
    *   **写模型 (Command)**：完全符合DDD规范的聚合根，保证强一致性。
    *   **读模型 (Query)**：基于视图的扁平化表 (DTO Table) 或 Elasticsearch，优化查询性能，不包含业务逻辑。
