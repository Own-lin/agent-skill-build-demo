# 架构设计与领域建模

本文件涵盖分布式架构、DDD 战略设计及数据存储策略。

## 1. 主流架构模式 (Architecture Patterns)
*   **分层架构 (Layered)**: 严格遵循 依赖倒置原则 (DIP)，Domain 层不依赖 Infrastructure。
*   **微服务 (Microservices)**: 基于 Bounded Context 拆分服务。关注服务自治与数据所有权。
*   **CQRS**: 读写分离。Command 端处理业务逻辑（强一致），Query 端处理查询（最终一致）。
*   **事件驱动 (EDA)**: 利用 Domain Events 解耦。
*   **Server Mesh**: 基础设施下沉，业务逻辑与通信解耦。

## 2. 领域驱动设计 (DDD) 核心
*   **战略设计**:
    *   **限界上下文 (Bounded Context)**: 语言与模型的边界。
    *   **上下文映射 (Context Mapping)**: ACL (防腐层), OHS (开放主机服务), Partnership (合作关系)。
*   **战术设计**:
    *   **实体 (Entity) & 值对象 (VO)**: 区分身份标识与属性集合。
    *   **聚合 (Aggregate)**: 事务一致性边界。
    *   **领域服务 (Domain Service)**: 跨实体的业务操作。

## 3. 分布式系统理论
*   **CAP 定理**: 在 Partition Tolerance (分区容错) 前提下，权衡 Consistency (一致性) 与 Availability (可用性)。
*   **BASE 理论**: Basically Available (基本可用), Soft state (软状态), Eventually consistent (最终一致性)。
*   **共识算法**:
    *   **Raft/ZAB**: 强一致性场景 (如 Etcd, ZooKeeper)。
    *   **Gossip**: 最终一致性场景 (如 Cassandra 节点发现)。

## 4. 数据库技术 (DB)
*   **OLTP (联机事务处理)**: MySQL, PostgreSQL. 关注 ACID，高并发写入，范式化设计。
*   **OLAP (联机分析处理)**: ClickHouse, Doris. 关注海量数据聚合查询，列式存储。
*   **选型原则**: 业务操作主库用 OLTP；报表分析走 OLAP；非结构化数据用 MongoDB/ES。

## 5. 项目全链路分析
从**需求** (User Story/Event Storming) -> **建模** (Context Map) -> **设计** (API/DB) -> **部署** (K8s/CI/CD) -> **运维** (Observability)。
