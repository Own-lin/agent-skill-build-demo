# 上下文映射 (Context Mapping)

## 定义
上下文映射图（Context Map）展示了不同限界上下文之间的集成关系，是宏观架构治理的关键工具。

## 常见映射模式
1.  **共享内核 (Shared Kernel)**：两个上下文共享一部分代码或数据库表（需谨慎使用，高耦合）。
2.  **客户-供应 (Customer-Supplier)**：上游（Supplier）变更直接影响下游（Customer），需要协商接口。
3.  **防腐层 (Anti-Corruption Layer, ACL)**：下游创建一个隔离层，将上游模型转换为自己的领域模型，防止外部概念污染核心领域。
4.  **开放主机服务 (Open Host Service, OHS)**：上游提供公开、标准的API供下游调用。
5.  **发布语言 (Published Language)**：定义标准的交互协议（如XML, JSON Schema）。

## 作用
解决复杂业务场景下跨域业务依赖的耦合问题，明确团队间的协作模式。
