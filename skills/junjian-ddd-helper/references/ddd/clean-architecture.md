# 整洁架构 (Clean Architecture)

## 核心思想
同心圆结构，依赖只能由外向内。业务核心位于圆心，不依赖任何外部细节。

## DDD 与 Clean Architecture 的映射
1.  **Entities (最内层)** = 领域层 (Domain Layer)
    *   包含实体、值对象、聚合根、领域服务接口。
2.  **Use Cases (次内层)** = 应用层 (Application Layer)
    *   包含应用服务、DTO、Command/Query处理。
3.  **Interface Adapters (适配器层)**
    *   包含 Controller、Presenter、Repository实现、Gateway实现。
4.  **Frameworks & Drivers (最外层)**
    *   包含 DB、Web框架、外部设备。

## 优势
*   **框架无关**：架构不依赖于功能丰富的软件库的存在。
*   **可测试**：业务规则可以在没有 UI、数据库、Web 服务器的情况下进行测试。
*   **UI 无关**：UI 可以轻松更改，而无需更改系统的其余部分。
*   **数据库无关**：您可以将 Oracle 或 SQL Server 换成 Mongo、BigTable、CouchDB 或其他任何东西。
