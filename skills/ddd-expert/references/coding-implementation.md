# 代码实现与工程实践

本文件涵盖面向对象设计、算法、框架原理及代码质量标准。

## 1. 面向对象设计 (OOD)
*   **SOLID 原则**:
    *   **SRP**: 单一职责，类只应有一个变化的原因。
    *   **OCP**: 对扩展开放，对修改关闭 (使用策略模式、模板方法)。
    *   **LSP**: 子类必须能替换父类 (不改变行为约定)。
    *   **ISP**: 接口隔离，避免大接口。
    *   **DIP**: 依赖抽象，不依赖具体实现。
*   **重构技巧**: 提取方法 (Extract Method)、以查询取代临时变量 (Replace Temp with Query)、引入参数对象 (Introduce Parameter Object)。

## 2. 数据结构与算法
*   **常用结构**: ArrayList (动态数组), LinkedList (双向链表), HashMap (数组+链表/红黑树), ConcurrentHashMap (分段锁/CAS).
*   **算法思想**:
    *   **贪心**: 局部最优解 (如 Redis 内存淘汰)。
    *   **回溯**: 试错与回退 (如 正则表达式匹配)。
    *   **递归**: 树形结构遍历。

## 3. 开发框架 (Frameworks)
*   **Spring**:
    *   **IOC**: 依赖注入，控制反转。
    *   **AOP**: 动态代理 (JDK Proxy vs CGLIB)。
    *   **Transaction**: 传播机制 (Propagation), 隔离级别 (Isolation)。
*   **MyBatis**: 
    *   Executor 执行器, Plugin 拦截器机制。
    *   一级/二级缓存原理。
*   **SaToken**: 轻量级权限认证，Token 机制。

## 4. DDD 代码规范 (Checklist)
*   [ ] **Domain 纯净性**: Domain 层不引用 Web/DB 依赖。
*   [ ] **贫血模型 (Anemic)**: 拒绝只有 Getter/Setter 的实体，行为应封装在实体内。
*   [ ] **Repository**: 接口在 Domain，实现在 Infrastructure。
*   [ ] **DTO**: Application 层使用 DTO 与外界交互，不暴露 Domain Entity。
